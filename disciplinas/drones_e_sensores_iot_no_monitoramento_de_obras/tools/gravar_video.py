"""Grava o vídeo dos slides de uma videoaula passando sozinhos, no tempo do roteiro,
para o professor narrar por cima (OBS). Gera também um teleprompter sincronizado.

Uso (na pasta da disciplina):
    python tools/gravar_video.py 1                 grava gravacao/aula1_slides.mp4 (leva o tempo da aula)
    python tools/gravar_video.py 1 --ensaio        só executa os cliques, com uma captura por ação (rápido)
    python tools/gravar_video.py 1 --ensaio --slides 6,8   ensaio só desses slides
    python tools/gravar_video.py 1 --ate 90        grava só os primeiros 90 s (teste do encadeamento)
    python tools/gravar_video.py 1 --so-tele       só gera o teleprompter e a tabela de tempos

Como o tempo é calculado: cada fala de unidade_N/roteiros_15min.md dura (palavras / ppm) minutos
(ppm = 140 por padrão, o mesmo de tools/validar.py). O slide muda quando começa a fala do bloco
[TELA] seguinte, e as ações de tools/video_acoes/aulaNN.py (cliques, arrastes, apontamentos) disparam
quando a fala chega ao trecho citado.
--so-tele também lista o instante de cada ação e o intervalo até a seguinte.

Requisitos: playwright (pip install playwright), Google Chrome e ffmpeg no PATH.
"""
from __future__ import annotations

import argparse
import asyncio
import base64
import html
import json
import re
import subprocess
import sys
import threading
import time
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from video_acoes import AULAS, ERROS  # noqa: E402

FPS = 30
LARGURA, ALTURA = 1920, 1080
ENTRADA = 3.0   # segundos de capa antes da primeira fala
SAIDA = 4.0     # segundos no último slide depois da última fala
ANTECIPA = 1.0  # o cursor começa a andar este tempo antes do trecho da fala


# ---------------------------------------------------------------- roteiro -> linha do tempo

def conta(txt: str) -> int:
    return len(re.findall(r"\w+", txt))


def norm(s: str) -> str:
    s = unicodedata.normalize("NFC", s).replace("**", "").lower()
    return re.sub(r"\s+", " ", s).strip()


def le_roteiro(aula: int):
    """Devolve os blocos [TELA] da aula: [{'slides': [n, ...], 'falas': [texto, ...]}]."""
    u = (aula - 1) // 4 + 1
    txt = (RAIZ / f"unidade_{u}" / "roteiros_15min.md").read_text(encoding="utf-8")
    partes = re.split(r"(?m)^## Roteiro da Videoaula ", txt)[1:]
    bloco = next(p for p in partes if re.match(rf"{aula}\b", p))
    titulo = re.search(r'"(.+)"', bloco.splitlines()[0])
    blocos = []
    for linha in bloco.splitlines():
        if linha.startswith("**[TELA]**"):
            blocos.append({"slides": [int(n) for n in re.findall(r"Slide (\d+)", linha)], "falas": []})
        elif linha.startswith('> "') and blocos:
            blocos[-1]["falas"].append(linha[2:].strip().strip('"'))
    return u, (titulo.group(1) if titulo else f"Aula {aula}"), blocos


def acha(texto_norm: str, trecho: str) -> int:
    """Índice (em palavras) do começo de `trecho` dentro de `texto_norm`; -1 se não existe."""
    pos = texto_norm.find(norm(trecho))
    return -1 if pos < 0 else conta(texto_norm[:pos])


def monta_linha_do_tempo(aula: int, ppm: float):
    u, titulo, blocos = le_roteiro(aula)
    if aula in ERROS:
        raise SystemExit(f"tools/video_acoes/aula{aula:02d}.py não carregou: {ERROS[aula]}")
    spec = AULAS.get(aula, {})
    seg = lambda palavras: ENTRADA + palavras / ppm * 60  # noqa: E731

    falas, trocas, acoes = [], [], []
    w = 0  # palavras faladas até aqui
    por_slide = {}  # slide -> (palavra inicial, palavra final, texto normalizado do trecho do slide)
    for b in blocos:
        textos = b["falas"]
        w0 = w
        ini_falas = []
        for t in textos:
            ini_falas.append(w)
            w += conta(t)
        junto = norm(" ".join(textos))
        n = len(b["slides"])
        # onde cada slide do bloco entra
        entradas = []
        for j, s in enumerate(b["slides"]):
            if j == 0:
                entradas.append(w0)
                continue
            marca = spec.get("troca", {}).get(s)
            if marca:
                k = acha(junto, marca)
                if k < 0:
                    raise SystemExit(f"aula {aula}: troca para o slide {s}: trecho não encontrado: {marca!r}")
                entradas.append(w0 + k)
            elif len(textos) >= n:
                entradas.append(ini_falas[j * len(textos) // n])
            else:
                entradas.append(w0 + (w - w0) * j // n)
        for j, s in enumerate(b["slides"]):
            fim = entradas[j + 1] if j + 1 < n else w
            trocas.append({"t": seg(entradas[j]) if trocas else 0.0, "slide": s})
            por_slide[s] = (entradas[j], fim, w0, junto)
        for t, wi in zip(textos, ini_falas):
            slide = max((s for s in b["slides"] if por_slide[s][0] <= wi), key=lambda s: por_slide[s][0])
            falas.append({"t0": seg(wi), "t1": seg(wi + conta(t)), "slide": slide, "texto": t})
    total = seg(w) + SAIDA

    for a in spec.get("acoes", []):
        s = a["slide"]
        if s not in por_slide:
            raise SystemExit(f"aula {aula}: ação em slide {s}, que não está no roteiro")
        ini, fim, w0, junto = por_slide[s]
        if "fala" in a:
            k = acha(junto, a["fala"])
            if k < 0:
                raise SystemExit(f"aula {aula}, slide {s}: trecho da fala não encontrado: {a['fala']!r}")
            t = seg(w0 + k) + a.get("mais", 0.0)
        elif a.get("t", 0) < 0:
            t = seg(fim) + a["t"]
        else:
            t = seg(ini) + a.get("t", 0.0)
        acoes.append({"t": t, "slide": s, "faz": a["faz"], "rotulo": a.get("rotulo", "")})
    acoes.sort(key=lambda a: a["t"])
    return {"aula": aula, "unidade": u, "titulo": titulo, "ppm": ppm, "total": total,
            "palavras": w, "falas": falas, "trocas": trocas, "acoes": acoes}


def mmss(t: float) -> str:
    return f"{int(t // 60):02d}:{int(t % 60):02d}"


# ---------------------------------------------------------------- página: cursor e destaques

CSS_GRAVACAO = """
.nav, .btn-home { display: none !important; }
#vcur { position: fixed; left: 0; top: 0; z-index: 2147483647; pointer-events: none; opacity: 0;
  transition: opacity .25s; filter: drop-shadow(0 2px 4px rgba(0,0,0,.6)); will-change: transform; }
#vcur.on { opacity: 1; }
.vanel { position: fixed; z-index: 2147483646; pointer-events: none; width: 26px; height: 26px; margin: -13px 0 0 -13px;
  border-radius: 50%; border: 4px solid #F0CE29; animation: vanel .6s ease-out forwards; }
@keyframes vanel { from { transform: scale(.4); opacity: 1; } to { transform: scale(2.6); opacity: 0; } }
.vdest { position: fixed; z-index: 2147483645; pointer-events: none; border: 3px solid #F0CE29; border-radius: 10px;
  box-shadow: 0 0 0 4px rgba(240,206,41,.25), 0 0 22px rgba(240,206,41,.55); opacity: 0; transition: opacity .3s; }
.vdest.on { opacity: 1; }
"""

JS_GRAVACAO = r"""
(() => {
  const st = document.createElement('style'); st.textContent = __CSS__; document.head.appendChild(st);
  const c = document.createElement('div'); c.id = 'vcur';
  c.innerHTML = '<svg width="34" height="34" viewBox="0 0 24 24"><path d="M4 2l15 9.5-6.6 1.4 3.9 7.3-2.7 1.4-3.9-7.4L5 19z" fill="#fff" stroke="#001640" stroke-width="1.4" stroke-linejoin="round"/></svg>';
  document.body.appendChild(c);
  window.__cur = (x, y) => { c.style.transform = `translate(${x}px, ${y}px)`; };
  window.__curOn = (v) => c.classList.toggle('on', v);
  window.__anel = (x, y) => { const a = document.createElement('div'); a.className = 'vanel'; a.style.left = x + 'px'; a.style.top = y + 'px';
    document.body.appendChild(a); setTimeout(() => a.remove(), 700); };
  window.__dest = (x, y, w, h, ms) => { const d = document.createElement('div'); d.className = 'vdest';
    Object.assign(d.style, { left: (x - 8) + 'px', top: (y - 6) + 'px', width: (w + 16) + 'px', height: (h + 12) + 'px' });
    document.body.appendChild(d); requestAnimationFrame(() => d.classList.add('on'));
    setTimeout(() => { d.classList.remove('on'); setTimeout(() => d.remove(), 400); }, ms); };
  window.__limpa = () => document.querySelectorAll('.vdest').forEach((d) => d.remove());
})();
""".replace("__CSS__", json.dumps(CSS_GRAVACAO))


JS_LINHA = r"""(raiz, [texto, podeRolar]) => {
  const doc = raiz.ownerDocument, limpa = (s) => s.replace(/\s+/g, ' ');
  const w = doc.createTreeWalker(raiz, NodeFilter.SHOW_TEXT); let n, achou = null;
  while ((n = w.nextNode())) { if (limpa(n.nodeValue).includes(texto) && n.parentElement.getClientRects().length) { achou = n; break; } }
  if (!achou) return null;
  const bloco = (e) => e.nodeType === 1 && (e.nodeName === 'BR' || /block|flex|grid/.test(getComputedStyle(e).display));
  let fim = achou; while (fim.nextSibling && !bloco(fim.nextSibling)) fim = fim.nextSibling;
  const r = doc.createRange(); r.setStartBefore(achou); r.setEndAfter(fim);
  let b = r.getBoundingClientRect(); const alto = doc.defaultView.innerHeight;
  // rótulo e valor em células vizinhas da mesma linha: a moldura cobre os dois
  const viz = achou.parentElement.nextElementSibling;
  if (viz && fim === achou.parentElement.lastChild) { const v = viz.getBoundingClientRect();
    if (v.width && Math.abs(v.top - b.top) < 12) b = { x: b.x, y: Math.min(b.y, v.y), width: v.right - b.x, height: Math.max(b.bottom, v.bottom) - Math.min(b.y, v.y), top: Math.min(b.top, v.top), bottom: Math.max(b.bottom, v.bottom) }; }
  if (podeRolar && (b.top < 40 || b.bottom > alto - 20)) { achou.parentElement.scrollIntoView({ behavior: 'smooth', block: 'center' }); return 'rolou'; }
  return { x: b.x, y: b.y, width: b.width, height: b.height };
}"""


class Palco:
    """Executa as ações de video_acoes.py na página, com cursor visível."""

    def __init__(self, page):
        self.page = page
        self.x, self.y = LARGURA * 0.62, ALTURA * 0.55

    def loc(self, sel: str):
        ativo = self.page.locator("#deck > .slide.active")
        if sel.startswith("sim:"):
            return ativo.frame_locator("iframe").locator(sel[4:]).first
        return ativo.locator(sel).first

    async def caixa_linha(self, sel: str):
        """'LINHA:texto' (ou 'sim:LINHA:texto'): a linha de texto que contém `texto`, até a próxima quebra."""
        ativo = self.page.locator("#deck > .slide.active")
        no_sim = sel.startswith("sim:")
        texto = sel.split("LINHA:", 1)[1]
        if no_sim:
            quadro = ativo.locator("iframe").first
            desloc = await quadro.bounding_box()
            raiz = (await (await quadro.element_handle()).content_frame()).locator("body")
        else:
            desloc = {"x": 0, "y": 0}
            raiz = ativo
        for tentativa in range(2):
            r = await raiz.evaluate(JS_LINHA, [texto, tentativa == 0])
            if r is None:
                raise RuntimeError(f"linha não encontrada: {texto!r}")
            if r != "rolou":
                return {"x": r["x"] + desloc["x"], "y": r["y"] + desloc["y"], "width": r["width"], "height": r["height"]}
            await asyncio.sleep(0.9)

    async def caixa(self, sel: str, rolar: bool = True):
        if "LINHA:" in sel:
            return await self.caixa_linha(sel)
        alvo = self.loc(sel)
        await alvo.wait_for(state="attached", timeout=8000)
        if rolar:
            dentro = await alvo.evaluate("""e => { const r = e.getBoundingClientRect(); const h = (e.ownerDocument.defaultView.innerHeight);
                return r.top >= 40 && r.bottom <= h - 20 }""")
            if not dentro:
                await alvo.evaluate("e => e.scrollIntoView({ behavior: 'smooth', block: 'center' })")
                await asyncio.sleep(0.9)
        cx = await alvo.bounding_box()
        if not cx:
            raise RuntimeError(f"elemento sem caixa: {sel}")
        return cx

    async def mover(self, x: float, y: float, dur: float = 0.8):
        await self.page.evaluate("__curOn(true)")
        x0, y0 = self.x, self.y
        t0 = time.perf_counter()
        while True:  # pelo relógio: se a página estiver pesada, o cursor dá menos passos, mas chega na hora
            k = min(1.0, (time.perf_counter() - t0) / max(dur, 0.05))
            s = k * k * (3 - 2 * k)  # suaviza a saída e a chegada
            self.x, self.y = x0 + (x - x0) * s, y0 + (y - y0) * s
            await asyncio.gather(self.page.mouse.move(self.x, self.y), self.page.evaluate(f"__cur({self.x:.1f}, {self.y:.1f})"))
            if k >= 1.0:
                break
            await asyncio.sleep(1 / 40)

    async def ponto(self, sel, fx=0.5, fy=0.5, rolar=True):
        # visualizações que se redesenham a cada quadro trocam o elemento no meio da consulta: tenta de novo
        for tentativa in range(5):
            try:
                cx = await self.caixa(sel, rolar)
                break
            except Exception:
                if tentativa == 4:
                    raise
                await asyncio.sleep(0.12)
        return cx["x"] + cx["width"] * fx, cx["y"] + cx["height"] * fy, cx

    # ---- ações
    async def clicar(self, sel, fx=0.5, fy=0.5):
        x, y, _ = await self.ponto(sel, fx, fy)
        await self.mover(x, y)
        await self.page.evaluate(f"__anel({x:.0f}, {y:.0f})")
        await self.page.mouse.click(x, y)

    async def apontar(self, sel, ms=2600, fx=0.5, fy=0.5, caixa=True):
        await self.page.evaluate("__limpa()")  # a moldura anterior não fica para trás se a tela rolar
        x, y, cx = await self.ponto(sel, fx, fy)
        await self.mover(x, y)
        if caixa:
            await self.page.evaluate(f"__dest({cx['x']:.0f}, {cx['y']:.0f}, {cx['width']:.0f}, {cx['height']:.0f}, {ms})")
        else:
            await self.page.evaluate(f"__anel({x:.0f}, {y:.0f})")

    async def arrastar(self, sel, dx, dy, dur=3.0, fx=0.5, fy=0.5):
        x, y, _ = await self.ponto(sel, fx, fy)
        await self.mover(x, y)
        await self.page.mouse.down()
        await self.mover(x + dx, y + dy, dur)
        await self.page.mouse.up()

    async def roda(self, sel, delta, vezes=6, fx=0.5, fy=0.5):
        x, y, _ = await self.ponto(sel, fx, fy)
        await self.mover(x, y, 0.5)
        for _ in range(vezes):
            await self.page.mouse.wheel(0, delta / vezes)
            await asyncio.sleep(0.12)

    async def passar(self, sel, fx0, fx1, fy=0.5, dur=8.0):
        x0, y, cx = await self.ponto(sel, fx0, fy)
        await self.mover(x0, y)
        await self.mover(cx["x"] + cx["width"] * fx1, y, dur)

    async def slider(self, sel, valor, dur=3.5):
        alvo = self.loc(sel)
        cx = await self.caixa(sel)
        mn, mx, atual = await alvo.evaluate("e => [parseFloat(e.min || 0), parseFloat(e.max || 100), parseFloat(e.value)]")
        pos = lambda v: cx["x"] + 8 + (v - mn) / (mx - mn) * (cx["width"] - 16)  # noqa: E731
        y = cx["y"] + cx["height"] / 2
        await self.mover(pos(atual), y)
        await self.page.mouse.down()
        await self.mover(pos(valor), y, dur)
        await self.page.mouse.up()
        if abs(float(await alvo.evaluate("e => e.value")) - valor) > 1e-9:
            await alvo.evaluate("""(e, v) => { e.value = v; e.dispatchEvent(new Event('input', { bubbles: true }));
                e.dispatchEvent(new Event('change', { bubbles: true })) }""", valor)

    async def escolher(self, sel, rotulo):
        x, y, _ = await self.ponto(sel)
        await self.mover(x, y)
        await self.page.evaluate(f"__anel({x:.0f}, {y:.0f})")
        await self.loc(sel).select_option(label=rotulo)

    async def digitar(self, sel, texto, intervalo=0.07):
        """Clica no campo, apaga o que houver e digita `texto` tecla a tecla."""
        x, y, _ = await self.ponto(sel)
        await self.mover(x, y)
        await self.page.evaluate(f"__anel({x:.0f}, {y:.0f})")
        await self.page.mouse.click(x, y)
        await self.page.keyboard.press("Control+A")
        await self.page.keyboard.press("Delete")
        await self.page.keyboard.type(texto, delay=intervalo * 1000)

    async def esperar(self, s):
        await asyncio.sleep(s)

    async def sumir(self):
        await self.page.evaluate("__curOn(false)")

    async def executa(self, passos):
        for p in passos:
            nome, *args = p
            kw = args.pop() if args and isinstance(args[-1], dict) else {}
            await getattr(self, nome)(*args, **kw)

    async def slide(self, n):
        await self.page.evaluate(f"__curOn(false); __limpa(); Deck.show({n - 1})")


# ---------------------------------------------------------------- captura

class Captura:
    """Recebe os quadros do screencast do Chrome e os entrega ao ffmpeg em taxa constante."""

    def __init__(self, destino: Path):
        self.ultimo = None
        self.t0 = None
        self.parar = False
        self.ff = subprocess.Popen(
            ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
             "-r", str(FPS), str(destino)], stdin=subprocess.PIPE)
        self.fio = threading.Thread(target=self._escreve, daemon=True)
        self.recebidos = 0

    def quadro(self, dados: bytes):
        self.ultimo = dados
        self.recebidos += 1
        if self.t0 is None:
            self.t0 = time.perf_counter()
            self.fio.start()

    def _escreve(self):
        escritos = 0
        while not self.parar:
            devidos = int((time.perf_counter() - self.t0) * FPS) + 1
            while escritos < devidos:
                self.ff.stdin.write(self.ultimo)
                escritos += 1
            time.sleep(1 / (FPS * 2))
        self.escritos = escritos

    def agora(self) -> float:
        return 0.0 if self.t0 is None else time.perf_counter() - self.t0

    def fecha(self):
        self.parar = True
        self.fio.join()
        self.ff.stdin.close()
        self.ff.wait()


async def abre(p, deck: Path):
    nav = await p.chromium.launch(channel="chrome", args=[
        "--use-angle=d3d11", "--enable-gpu", "--ignore-gpu-blocklist", "--hide-scrollbars", "--run-all-compositor-stages-before-draw", "--autoplay-policy=no-user-gesture-required"])
    ctx = await nav.new_context(viewport={"width": LARGURA, "height": ALTURA}, device_scale_factor=1)
    page = await ctx.new_page()
    erros = []
    page.on("pageerror", lambda e: erros.append(str(e)))
    await page.goto(deck.as_uri())
    await page.wait_for_function("window.Deck && Deck.slides.length > 0")
    await page.evaluate(JS_GRAVACAO)
    await page.wait_for_timeout(1500)
    return nav, ctx, page, erros


async def grava(lt, destino: Path, ate: float | None):
    from playwright.async_api import async_playwright
    deck = RAIZ / f"unidade_{lt['unidade']}" / "slides" / f"aula{lt['aula']}.html"
    fim = min(lt["total"], ate) if ate else lt["total"]
    ini = {t["slide"]: t["t"] for t in lt["trocas"]}  # a ação nunca dispara antes do seu slide entrar
    eventos = [("slide", t["t"], t["slide"]) for t in lt["trocas"]] + [("acao", max(a["t"] - ANTECIPA, ini.get(a["slide"], 0) + 0.3), a) for a in lt["acoes"]]
    eventos = sorted((e for e in eventos if e[1] < fim), key=lambda e: e[1])
    async with async_playwright() as p:
        nav, ctx, page, erros = await abre(p, deck)
        palco = Palco(page)
        await palco.slide(lt["trocas"][0]["slide"])
        await page.wait_for_timeout(500)
        cap = Captura(destino)
        cdp = await ctx.new_cdp_session(page)

        def ao_quadro(ev):
            cap.quadro(base64.b64decode(ev["data"]))
            asyncio.ensure_future(cdp.send("Page.screencastFrameAck", {"sessionId": ev["sessionId"]}))

        cdp.on("Page.screencastFrame", ao_quadro)
        await cdp.send("Page.startScreencast", {"format": "jpeg", "quality": 85, "maxWidth": LARGURA, "maxHeight": ALTURA, "everyNthFrame": 1})
        while cap.t0 is None:
            await asyncio.sleep(0.05)
        atrasos = []
        for tipo, t, dado in eventos:
            falta = t - cap.agora()
            if falta > 0:
                await asyncio.sleep(falta)
            else:
                atrasos.append((mmss(t), round(-falta, 1)))
            try:
                if tipo == "slide":
                    await palco.slide(dado)
                    print(f"  {mmss(cap.agora())}  slide {dado}", flush=True)
                else:
                    await palco.executa(dado["faz"])
            except Exception as e:  # uma ação que falha não derruba a gravação
                erros.append(f"{mmss(t)} slide {dado if tipo == 'slide' else dado['slide']}: {e}")
        falta = fim - cap.agora()
        if falta > 0:
            await asyncio.sleep(falta)
        await cdp.send("Page.stopScreencast")
        cap.fecha()
        await nav.close()
    print(f"quadros recebidos do Chrome: {cap.recebidos} (média {cap.recebidos / fim:.1f} por segundo); gravados: {cap.escritos}")
    falta_s = fim - cap.escritos / 30
    if abs(falta_s) > 2:
        print(f"ATENCAO: duracao do vídeo difere {falta_s:+.1f} s do esperado ({fim:.0f} s); regravar com a máquina livre")
    grandes = [a for a in atrasos if a[1] > 1.5]
    if grandes:
        print("eventos atrasados mais de 1,5 s:", grandes)
    print("erros:", erros or "nenhum")


async def ensaia(lt, pasta: Path, so_slides=None):
    """Executa as ações de cada slide, sem esperar o tempo da fala, com uma captura por ação."""
    from playwright.async_api import async_playwright
    deck = RAIZ / f"unidade_{lt['unidade']}" / "slides" / f"aula{lt['aula']}.html"
    pasta.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        nav, ctx, page, erros = await abre(p, deck)
        palco = Palco(page)
        atual = None
        for i, a in enumerate(lt["acoes"], 1):
            if so_slides and a["slide"] not in so_slides:
                continue
            if a["slide"] != atual:
                atual = a["slide"]
                await palco.slide(atual)
                await page.wait_for_timeout(2500)
            try:
                await palco.executa(a["faz"])
                estado = "ok"
            except Exception as e:
                estado = f"ERRO: {str(e).splitlines()[0][:150]}"
            await page.wait_for_timeout(1200)
            nome = f"{i:02d}_slide{a['slide']:02d}.png"
            await page.screenshot(path=str(pasta / nome))
            print(f"  {nome}  {mmss(a['t'])}  {a['rotulo'] or a['faz'][0][0]}: {estado}")
        await nav.close()
    print("erros de página:", erros or "nenhum")


# ---------------------------------------------------------------- teleprompter

TELE = r"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Teleprompter — Aula __AULA__</title>
<style>
:root { --azul:#002057; --amarelo:#F0CE29; --fs:2.6rem; }
* { box-sizing:border-box; }
html, body { margin:0; height:100%; background:#05090f; color:#fff; font-family:'Segoe UI',system-ui,Arial,sans-serif; }
body.player { background:#000; }
body.player video { width:100vw; height:100vh; object-fit:contain; display:block; background:#000; }
body.player .barra, body.player main, body.player .linha { display:none; }
body:not(.player) video { display:none; }
.barra { position:fixed; inset:0 0 auto 0; z-index:5; display:flex; flex-wrap:wrap; gap:.6rem 1.2rem; align-items:center; padding:.6rem 1.2rem; background:var(--azul); font-weight:700; }
.barra .rel { font-variant-numeric:tabular-nums; font-size:1.5rem; }
.barra .slide { background:var(--amarelo); color:var(--azul); border-radius:8px; padding:.15rem .7rem; font-size:1.2rem; }
.barra .prox { font-variant-numeric:tabular-nums; color:#cfd8ee; font-weight:600; }
.barra .prox.logo { color:var(--amarelo); }
.barra .estado { margin-left:auto; font-weight:600; color:#cfd8ee; font-size:.95rem; }
.barra button { font:inherit; font-size:.9rem; color:#fff; background:rgba(255,255,255,.14); border:1px solid rgba(255,255,255,.35); border-radius:8px; padding:.35rem .8rem; cursor:pointer; }
.barra button:hover { background:var(--amarelo); color:var(--azul); }
.prog { position:fixed; left:0; top:0; height:4px; background:var(--amarelo); z-index:6; width:0; }
main { padding:45vh 7vw 60vh; max-width:1500px; margin:0 auto; font-size:var(--fs); line-height:1.5; }
p { margin:0 0 1.1em; color:#7d879c; transition:color .3s; }
p.atual { color:#fff; }
p.atual .dita { color:#8fa0c4; }
p.passada { color:#3d465a; }
.tela { display:block; font-size:.42em; font-weight:700; letter-spacing:.05em; text-transform:uppercase; color:var(--amarelo); margin:1.6em 0 .5em; }
.acao { display:inline-block; font-size:.42em; font-weight:700; vertical-align:middle; color:#04121f; background:#5fd0ff; border-radius:6px; padding:.1em .5em; margin:0 .4em; }
.linha { position:fixed; left:0; right:0; top:38vh; height:0; border-top:2px dashed rgba(240,206,41,.35); pointer-events:none; }
.barra .vel { color:var(--amarelo); font-variant-numeric:tabular-nums; }
.ajuda { color:#9aa5bd; font-size:.9rem; font-weight:500; }
</style></head>
<body>
<video src="__VIDEO__" preload="auto" playsinline></video>
<div class="prog"></div>
<div class="barra">
  <span class="rel" id="rel">00:00</span><span>/ __TOTAL__</span>
  <span class="slide" id="slide">slide 1</span><span class="prox" id="prox"></span>
  <span class="estado" id="estado">parado</span>
  <button id="abrir">Abrir o vídeo em outra janela</button>
  <button id="ini">Iniciar / pausar (espaço)</button>
  <button id="menos" title="Mais devagar (tecla -)">−</button><span class="vel" id="vel"></span><button id="mais" title="Mais rápido (tecla +)">+</button>
  <span class="ajuda">+ − velocidade (0 volta ao normal) · ← → 5 s · ↑ ↓ tamanho da letra · Home volta ao começo</span>
</div>
<div class="linha"></div>
<main id="txt"></main>
<script>
const D = __DADOS__;
const ehPlayer = new URLSearchParams(location.search).has('player');
const video = document.querySelector('video');
if (ehPlayer) {
  // Janela do vídeo (a que o OBS captura): obedece ao teleprompter e informa o tempo.
  document.body.classList.add('player');
  document.title = 'Vídeo — Aula ' + D.aula;
  const avisa = () => window.opener && window.opener.postMessage({ tele: 1, t: video.currentTime, parado: video.paused, vel: video.playbackRate }, '*');
  setInterval(avisa, 100);
  addEventListener('message', (e) => { const m = e.data || {};
    if (m.cmd === 'alterna') (video.paused ? video.play() : video.pause());
    if (m.cmd === 'vai') video.currentTime = Math.max(0, m.t);
    if (m.cmd === 'vel') video.playbackRate = m.v;
    avisa(); });
  addEventListener('keydown', (e) => { if (e.key === ' ') { e.preventDefault(); video.paused ? video.play() : video.pause(); }
    if (e.key === 'f' || e.key === 'F') document.documentElement.requestFullscreen(); });
  video.addEventListener('dblclick', () => document.documentElement.requestFullscreen());
} else {
  const txt = document.getElementById('txt');
  const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
  let slideAnt = null; const paras = [];
  D.falas.forEach((f, i) => {
    if (f.slide !== slideAnt) { const s = document.createElement('span'); s.className = 'tela'; s.textContent = 'Slide ' + f.slide + ' · ' + f.hora; txt.appendChild(s); slideAnt = f.slide; }
    const p = document.createElement('p');
    // cada palavra recebe o instante em que deve ser dita
    const dur = f.t1 - f.t0; const tok = f.texto.split(/\s+/); let n = 0;
    const tot = tok.reduce((a, w) => a + (w.match(/[\wÀ-ÿ]+/g) || []).length, 0) || 1;
    const acoes = D.acoes.filter((a) => a.t >= f.t0 && a.t < f.t1 && a.rotulo);
    p.innerHTML = tok.map((w) => { const t = f.t0 + dur * n / tot; n += (w.match(/[\wÀ-ÿ]+/g) || []).length;
      let chip = ''; while (acoes.length && acoes[0].t <= t + 1e-6) chip += '<span class="acao">▶ ' + esc(acoes.shift().rotulo) + '</span>';
      return chip + '<span class="w" data-t="' + t.toFixed(2) + '">' + esc(w) + '</span>'; }).join(' ');
    txt.appendChild(p); paras.push({ p, f, ws: [...p.querySelectorAll('.w')] });
  });
  let janela = null, t = 0, rodando = false, ultimoAviso = 0, tam = 2.6, antes = performance.now();
  let vel = Math.min(1.6, Math.max(0.7, parseFloat(localStorage.getItem('tele_vel')) || 1));
  const mostraVel = () => { document.getElementById('vel').textContent = Math.round(D.ppm * vel) + ' palavras/min (' + vel.toFixed(2).replace('.', ',') + '×) · dura ' + mmss(D.total / vel); };
  function mudaVel(v) { vel = Math.min(1.6, Math.max(0.7, Math.round(v * 20) / 20)); localStorage.setItem('tele_vel', vel);
    if (ligado()) janela.postMessage({ cmd: 'vel', v: vel }, '*'); mostraVel(); }
  const rel = document.getElementById('rel'), slide = document.getElementById('slide'), prox = document.getElementById('prox'), estado = document.getElementById('estado'), prog = document.querySelector('.prog');
  const mmss = (s) => String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(Math.floor(s % 60)).padStart(2, '0');
  const ligado = () => janela && !janela.closed && performance.now() - ultimoAviso < 1500;
  addEventListener('message', (e) => { const m = e.data || {}; if (!m.tele) return; ultimoAviso = performance.now(); t = m.t; rodando = !m.parado;
    if (Math.abs((m.vel || 1) - vel) > 0.001) janela.postMessage({ cmd: 'vel', v: vel }, '*'); });
  function alterna() { if (ligado()) janela.postMessage({ cmd: 'alterna' }, '*'); else rodando = !rodando; }
  function vai(nt) { nt = Math.max(0, Math.min(D.total, nt)); if (ligado()) janela.postMessage({ cmd: 'vai', t: nt }, '*'); else t = nt; }
  document.getElementById('abrir').onclick = () => { janela = window.open(location.pathname.split('/').pop() + '?player=1', 'video_aula', 'width=1280,height=720'); };
  document.getElementById('ini').onclick = alterna;
  addEventListener('keydown', (e) => {
    if (e.key === ' ') { e.preventDefault(); alterna(); }
    else if (e.key === 'ArrowRight') vai(t + 5); else if (e.key === 'ArrowLeft') vai(t - 5); else if (e.key === 'Home') vai(0);
    else if (e.key === '+' || e.key === '=') mudaVel(vel + 0.05); else if (e.key === '-' || e.key === '_') mudaVel(vel - 0.05); else if (e.key === '0') mudaVel(1);
    else if (e.key === 'ArrowUp') { tam = Math.min(5, tam + .2); document.documentElement.style.setProperty('--fs', tam + 'rem'); }
    else if (e.key === 'ArrowDown') { tam = Math.max(1.2, tam - .2); document.documentElement.style.setProperty('--fs', tam + 'rem'); }
  });
  let alvoY = 0;
  function quadro() {
    const agora = performance.now(), dt = (agora - antes) / 1000; antes = agora;
    if (!ligado() && rodando) { t += dt * vel; if (t >= D.total) { t = D.total; rodando = false; } }
    rel.textContent = mmss(t); prog.style.width = (t / D.total * 100) + '%';
    const tr = D.trocas.filter((x) => x.t <= t).pop() || D.trocas[0]; slide.textContent = 'slide ' + tr.slide;
    const pr = D.trocas.find((x) => x.t > t);
    if (pr) { const falta = pr.t - t; prox.textContent = 'slide ' + pr.slide + ' em ' + Math.ceil(falta) + ' s'; prox.classList.toggle('logo', falta < 6); } else prox.textContent = 'último slide';
    estado.textContent = (ligado() ? 'ligado ao vídeo' : 'relógio próprio') + (rodando ? ' · rodando' : ' · parado');
    let atual = null;
    for (const o of paras) { const a = t >= o.f.t0 && t < o.f.t1; o.p.classList.toggle('atual', a); o.p.classList.toggle('passada', t >= o.f.t1);
      if (a) { atual = o; for (const w of o.ws) w.classList.toggle('dita', +w.dataset.t <= t); } }
    if (!atual) atual = paras.find((o) => o.f.t0 > t) || paras[paras.length - 1];
    // mantém a palavra da vez na linha tracejada
    const w = atual.ws.find((x) => +x.dataset.t > t) || atual.ws[atual.ws.length - 1];
    const r = w.getBoundingClientRect(); alvoY += r.top - innerHeight * 0.38;
    const y = scrollY + (alvoY) * 0.08; alvoY = 0; scrollTo(0, y);
    requestAnimationFrame(quadro);
  }
  document.getElementById('menos').onclick = () => mudaVel(vel - 0.05);
  document.getElementById('mais').onclick = () => mudaVel(vel + 0.05);
  mostraVel();
  requestAnimationFrame(quadro);
}
</script>
</body></html>
"""


def escreve_teleprompter(lt, pasta: Path, video: str):
    dados = {"aula": lt["aula"], "ppm": lt["ppm"], "total": round(lt["total"], 2),
             "falas": [{"t0": round(f["t0"], 2), "t1": round(f["t1"], 2), "slide": f["slide"], "hora": mmss(f["t0"]), "texto": f["texto"]} for f in lt["falas"]],
             "trocas": [{"t": round(x["t"], 2), "slide": x["slide"]} for x in lt["trocas"]],
             "acoes": [{"t": round(a["t"], 2), "rotulo": a["rotulo"]} for a in lt["acoes"]]}
    pagina = (TELE.replace("__AULA__", str(lt["aula"])).replace("__VIDEO__", html.escape(video))
              .replace("__TOTAL__", mmss(lt["total"])).replace("__DADOS__", json.dumps(dados, ensure_ascii=False)))
    destino = pasta / f"aula{lt['aula']}_teleprompter.html"
    destino.write_text(pagina, encoding="utf-8", newline="\n")
    return destino


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("aula", type=int)
    ap.add_argument("--ppm", type=float, default=140, help="palavras por minuto da narração (padrão 140)")
    ap.add_argument("--saida", default="gravacao", help="pasta de saída (padrão gravacao/)")
    ap.add_argument("--ensaio", action="store_true", help="só executa as ações, com capturas")
    ap.add_argument("--slides", help="no ensaio, só estes slides (ex.: 6,8)")
    ap.add_argument("--ate", type=float, help="grava só os primeiros N segundos")
    ap.add_argument("--so-tele", action="store_true", help="só gera o teleprompter e mostra os tempos")
    a = ap.parse_args()

    lt = monta_linha_do_tempo(a.aula, a.ppm)
    pasta = RAIZ / a.saida
    pasta.mkdir(parents=True, exist_ok=True)
    video = pasta / f"aula{a.aula}_slides.mp4"
    print(f"Aula {a.aula}: {lt['palavras']} palavras a {a.ppm:g} ppm -> {mmss(lt['total'])} ({len(lt['trocas'])} slides, {len(lt['acoes'])} ações)")
    for x in lt["trocas"]:
        print(f"  {mmss(x['t'])}  slide {x['slide']}")
    if a.ensaio:
        asyncio.run(ensaia(lt, pasta / f"ensaio_aula{a.aula}", {int(x) for x in a.slides.split(",")} if a.slides else None))
        return
    print("teleprompter:", escreve_teleprompter(lt, pasta, video.name))
    if a.so_tele:
        for i, x in enumerate(lt["acoes"]):
            prox = lt["acoes"][i + 1]["t"] - x["t"] if i + 1 < len(lt["acoes"]) else lt["total"] - x["t"]
            print(f"  {mmss(x['t'])}  slide {x['slide']:>2}  (+{prox:5.1f} s até a próxima)  {x['rotulo'] or x['faz'][0][0]}")
        return
    asyncio.run(grava(lt, video, a.ate))
    print("vídeo:", video)


if __name__ == "__main__":
    main()
