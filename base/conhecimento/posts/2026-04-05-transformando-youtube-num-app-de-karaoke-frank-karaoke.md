# Transformando YouTube num App de Karaoke | Frank Karaoke

- **Fonte:** https://akitaonrails.com/2026/04/05/transformando-youtube-num-app-de-karaoke-frank-karaoke/
- **Data:** 05/04/2026 · **Tipo:** post (projeto mobile feito com agente em domínio desconhecido)
- **Situação em 2026:** Atual · o método "agente pesquisa um domínio que você não conhece e documenta em docs/" e as lições de iteração valem.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Sem saber nada de processamento de áudio, ele pediu ao Claude Code uma pesquisa extensa (papers, patentes, projetos open source), documentou em `docs/scoring.md` e construiu em Flutter um app Android que pontua karaokê do YouTube; a pontuação exigiu mais de 25 commits de ajuste e continua experimental.

## Quando a LLM deve consultar este cartão
- O PM pede algo num domínio que ninguém do time domina (áudio, visão, finanças).
- Projeto mobile que depende de hardware real (microfone, câmera).
- Decidir cortar uma plataforma que só atrapalha.

## Regras práticas
1. Em domínio desconhecido, comece pedindo ao agente uma pesquisa extensa (papers, patentes, código open source de projetos parecidos) e salve o resultado num documento do repositório (`docs/<tema>.md`); ele vira referência para você, para o agente e para colaboradores. [A]
2. Se não existe uma métrica única que resolva, ofereça modos diferentes que medem dimensões diferentes, e explique cada um. [A]
3. Documente o que foi tentado e abandonado, e por quê (subtração espectral, center clipping). Evita repetir caminhos mortos. [A]
4. Teste em dispositivo físico quando o recurso depende de hardware; emulador não representa microfone. Comportamentos de fabricante (AGC da Samsung atenuando em vez de amplificar) só aparecem no aparelho real. [A]
5. Quando uma plataforma secundária (Linux desktop) vira peso morto, delete o código (ele apagou ~1.500 linhas) e foque na plataforma que importa. [A]
6. Cache local de resultados caros (análise de áudio em JSON por vídeo) evita rede e rate limit nas repetições. [A]
7. Quando uma dependência externa falha (bloqueio do YouTube), degrade em silêncio para o modo sem ela. [A]
8. Seja honesto sobre o estado: "experimental", e convide especialistas a contribuir. [A]
9. Lógica de pontuação/heurística é onde mais se itera: cada bug corrigido revela outro; reserve tempo para isso. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Dá para construir em domínio que você não conhece, com pesquisa do agente | Ele não sabia nada de áudio | abr/2026 | Sim, com validação real |
| Flutter desktop Linux não serve para webview | Sem backend, CEF trava o Hyprland | abr/2026 | Conferir evolução |
| Funcionar "o suficiente para ser divertido" é o objetivo | Projeto pessoal | — | Sim, para hobby |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Flutter + Riverpod | App Android | Mobile multiplataforma | Webview em Linux desktop | Android | Atual |
| webview_flutter + injeção JS | Overlay sobre o YouTube | Wrapper de site | — | Android | Atual |
| youtube_explode_dart | Baixar áudio de referência | — | Sujeito a bloqueio/termos do YouTube | — | Instável por natureza |
| YIN (Dart puro) | Detecção de pitch | Tempo real no celular | — | — | Atemporal |
| Filtro bandpass Butterworth 200–3500 Hz | Isolar voz | — | — | — | Atemporal |
| UltraSinger (Demucs, basic-pitch, WhisperX) | Gerar referência de músicas | Futuro | — | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir uma funcionalidade num domínio novo, ele mandaria o agente pesquisar e documentar antes de codar, e validaria com uso real. [A]
- Se uma plataforma está consumindo esforço sem retorno, ele cortaria. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** pesquisa documentada no repo; teste em hardware real; cortar o que não paga.
- **Concordo em parte:** pesquisa feita por agente pode citar papers de forma imprecisa; confira as referências principais. [C]
- **Discordo / alternativa:** baixar áudio do YouTube pode violar os termos de serviço; para produto comercial, isso é risco. [C]

## Termos explicados para o PM
- **Pitch:** a altura da nota (grave/agudo).
- **Filtro bandpass:** deixa passar só uma faixa de frequências, cortando graves e agudos demais.
- **AGC:** ajuste automático de volume do microfone.
- **Webview:** um navegador embutido dentro do app.

## Ligações
- Data mining para influencer (outro projeto da série Frank/vibe coding): https://akitaonrails.com/2026/03/04/eu-fiz-um-sistema-de-data-mining-pra-minha-namorada-influencer-dicas-e-truques/
