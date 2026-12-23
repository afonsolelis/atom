# TODO — simulador da obra Torre A e roteiros (atualizado em 27/11/2026)

## Concluído

- `simulador/` (9 abas, 7 cenários), `APLICACAO.md` (fonte única de nomes e números) e `aplicacao.html`; visualização `data-viz="plataforma"` em `assets/obra.js`; slide de laboratório em 10 decks (Aula 1: slide 16 · Aula 8: 15 · Aulas 9, 10 e 12: 15 · Aula 11: 14 · Aulas 13 a 16: 17).
- **Passo a passo dos cliques** ("Na tela (passo a passo do que clicar, na ordem):") em todos os slides interativos das 16 videoaulas, em `unidade_N/roteiros_15min.md`, com rótulos e números tirados do HTML dos decks, de `assets/obra.js` e do `simulador.js` (os números dos laboratórios saíram de uma execução do simulador no Node, com a semente fixa).
- **Bloco do laboratório** nas 10 aulas com simulador (passo a passo + fala de 250 a 300 palavras).
- **Renumeração das `[TELA]`** em `roteiros_15min.md` e nos roteiros sintéticos de `unidade_N.md` (as 4 aulas da U1 estavam com numeração antiga e foram corrigidas).
- Falas ajustadas onde contradiziam a tela (ex.: Aula 4, slide 17 — o vento só cai abaixo do limite a 40 m; Aula 14, slide 10 — o atraso do BIM 4D é máximo na semana 32). Decks corrigidos: painel da Aula 14 (semana 22 até a 32) e calculadora de autonomia da Aula 10 (capacidade mínima 100 mAh, para mostrar os 500 mAh do protótipo).
- Todas as aulas entre ~2.160 e ~2.540 palavras faladas (alvo 17–19 min). `tools/validar.py 1`…`4`: sem erros.
- `unidade_N/unidade_N_roteiro.md` (arquivos de gravação) e `entrega_docx/` regerados.

## Revisão de 27/11/2026 — simulador, especificação e instrumentos

Feito (conferido com o `simulador.js` rodado em Node, semente fixa; nada foi aberto em navegador):

- **Vento de atenção unificado em 30 km/h** (era 35 no simulador): `simulador.js`, `APLICACAO.md`, slide 17 da Aula 15, laboratório do roteiro da Aula 15 (e cópia) e `unidade_4.md`. Na rodada, só muda a última normalização: 07:50 com 29,2 km/h (era 07:48 com 34,2). Continuam iguais: atenção às 07:32 (35,0 km/h), alerta às 07:36 (43,8), pico de 47,4 às 07:40. A linha do tempo agora mostra "+30 min" no passo de atenção.
- **TARP dos inclinômetros** no simulador e na especificação igual ao slide 11 da Aula 13: atenção "no mesmo dia", alerta "24 h", alarme com "Responsável técnico".
- **ACC-01:** valor bruto corrigido (sobrava um `* 10`): PPV de 1,4 mm/s a 12 Hz ≈ 0,011 g.
- **Textos dos cenários alinhados ao modelo** (o modelo não mudou): escora acima de 960 kN "das 11 h às 15 h, aproximadamente" (simulador, especificação, slide 15 da Aula 9; roteiro: sai do alarme "perto das 15:20"); recalque "cerca de um dia e meio antes"; poeira ("cerca do dobro", alerta desde a primeira leitura, volta ao normal em +10 h); fim de semana (44 / 34 / 0 na especificação).
- **Barras antes do voo:** Fundações fica em 100% (era 95%); Estrutura 46%, Alvenaria 9%, Instalações 5%. Os indicadores (38,7%, IDP 0,86) não mudam.
- `APLICACAO.md`: conta da bateria com os 5 mA·s por leitura (fecha em 12,5 anos); `index.html`: dica da aba Cenários ("três horas sem internet") e volume do acelerômetro igual ao da Aula 12 (triaxial, 500 Hz, cerca de 130 milhões de valores por dia).
- `avaliacao_final.md`: enunciado da 31(c) e respostas esperadas da 35(c) e da 37(c) sem ambiguidade (gabaritos mantidos); `entrega_trabalho.md`: link do RBAC nº 100.
- `tools/validar.py 1`…`4`: sem erros. `roteiros_15min.md` e `unidade_N_roteiro.md` continuam com o corpo idêntico.

Falta:

- **Regerar `entrega_docx/`** (`tools/gerar_docx.py`): mudaram a avaliação final, a entrega de trabalho e os roteiros das Unidades 3 e 4.
- Cenário da senha: o I-2 real sobe 0,65 mm/h (15,6 mm/dia), ritmo irreal; ficou declarado como "exagerado para caber nas 4 h" no simulador e na especificação. Trocar a taxa mudaria o que a Aula 16 mostra (passa de 10 mm às 07:52, chega a quase 12 mm).
- História da obra: a tabela de voos mostra o volume escavado crescendo (38.100 → 46.900 m³) com Fundações 100% e Estrutura 50%. Não foi alterado: os 46.900 m³ estão nas falas das Aulas 8 e 14.
- Nomes fora da especificação em visualizações de conceito (INC-01 e PZ-07 na Aula 12; tópico abreviado no slide 11 da Aula 16): decidir se viram I-2/PZ-01 ou se a especificação passa a admitir nomes ilustrativos.

## Reescrita das falas em estilo oral (23/12/2026)

- As falas das 16 videoaulas (`unidade_N/roteiros_15min.md`) e do vídeo introdutório (`unidade_1.md`) foram reescritas para gravação pelo professor: frases completas no lugar de tópicos com dois-pontos, sem travessão nem ponto e vírgula, menos perguntas retóricas, com o Humanizador do projeto `tese`. Slides, passos "Na tela", números e ordem didática não mudaram; só o trecho entre aspas das âncoras `Na fala "..."` acompanhou a fala nova.
- Todas as aulas ficaram entre 18,0 e 19,9 min (140 palavras/min). `tools/validar.py 1`…`4`: sem erros. Cópias de gravação remontadas com `tools/montar_roteiros.py` e páginas HTML regeneradas.
- Não alterado, para decidir na passagem do roteiro (a fala e a tela não batem no original):
  - Aula 1, slide 8: o último clique deixa "Malha fechada", e o fim da fala descreve o tempo fixo (malha aberta).
  - Aula 4, slide 11: o passo clica em "Frio (0 °C)" no início, e a fala cita antes a curva de 25 graus.
  - Aula 7, slide 6: a fala diz "R vezes h" e a tela mostra "x · h / (H − h)".
  - Aula 10, seções 4 a 6: ADC do ESP32 "preciso até uns 2,4 V", mas o degrau é calculado com 3,3 V.
  - Aula 12: leitura de exemplo de 19/11/2026 no line protocol e payloads do simulador de 16/11/2026.
  - Aula 8, slide 11: os rótulos da tela somam 101% (36% + 64% + 1%).
- O `entrega_docx/` continua por regerar (o roteiro do vídeo introdutório mudou em `unidade_1.md`).

## Conferir antes de gravar

- Os passos "Na tela" foram conferidos pelo código, não na tela. Na passagem do roteiro, abrir cada deck no Chrome e seguir o passo a passo (`python3 -m http.server 5601` nesta pasta e `http://127.0.0.1:5601/unidade_4/slides/aula13.html#17`, por exemplo). O Live Server na porta 5500 aponta para a pasta de Red Team, não para esta.
- Aulas no limite de duração: Aula 2 (perto do piso) e Aulas 9 a 13 (perto do teto de 2.550 palavras).
- **Simulador, depois da revisão de 27/11** (ver em tela, no Chrome):
  - Aula 15, slide 17: linha "atenção 30,0" no gráfico do AN-01; notificações 07:32, 07:36, 07:46 e 07:50; passo "+30 min" na linha do tempo. A leitura das 07:30 aparece como "30,0 km/h" ainda em nível normal (é 29,98): não apontar essa linha.
  - Aula 13, slide 17: painel "TARP dos inclinômetros" com "prazo: no mesmo dia" e "prazo: 24 h".
  - Aula 9, slide 15: notificações do E-01 (alarme às 10:53, sai às 15:23) e o texto novo do passo "+4,0 h".
  - Aulas 1, 8 e 14: barras do "Avanço físico ponderado" antes do voo (100% / 100%, 46% / 55%, 9% / 15%, 5% / 10%) e depois do voo (iguais às do roteiro).
  - Aba Leituras: coluna "Bruto" do ACC-01 perto de 0,01 g.
  - Textos mais longos nos cartões e na linha do tempo (rajada, poeira, senha): ver se cabem no simulador embutido sem quebra feia.
