# Brincando de PC Ports com Colin McRae 1

- **Fonte:** https://akitaonrails.com/2026/10/29/brincando-de-pc-ports-com-colin-mcrae-1/
- **Data:** 29/10/2026 (atualização até 31/10/2026) · **Tipo:** post (engenharia reversa com IA + decisão de estratégia)
- **Situação em 2026:** Atual · lições recentes sobre quando abandonar uma reescrita gigante feita com agentes e preferir um "invólucro" fino em volta do sistema original; projeto experimental.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Depois de 8 dias e ~250 mil linhas de Rust tentando reconstruir do zero um jogo de 1998 com agentes e o REA, ele percebeu que o repositório crescia mais rápido que o resultado, trocou para um launcher fino que preserva o executável original e só conserta as "bordas" envelhecidas (vídeo, controles, widescreen, 4K), e teve algo jogável em menos de 30 horas; "código barato também barateia a decisão de jogar código fora".

## Quando a LLM deve consultar este cartão
- Modernizar um sistema legado: reescrever tudo ou envolver o que já funciona?
- Um projeto com agentes gera muito código e testes, mas não se aproxima do objetivo.
- Engenharia reversa assistida por IA.
- Projetos que dependem de configuração manual frágil na máquina de alguém.

## Regras práticas
1. Quando o repositório cresce mais rápido que o resultado, pare e revise a estratégia. Volume de linhas, testes e itens do roadmap "completos" não é progresso se a distância até o objetivo não diminui. [A]
2. Trate reescritas grandes como spikes: aprenda o necessário, reconheça a deriva e pare; continuar por já ter investido é custo afundado. [A]
3. Se o sistema original ainda funciona no núcleo, preserve-o e substitua só as fronteiras quebradas pelo tempo (interfaces com o sistema operacional, vídeo, entrada, configuração). Entrega muito mais por token e por hora. [A]
4. Reduza o problema a uma lista fechada de pontos de integração antes de chamar os agentes. [A]
5. IA não é botão mágico: "decompila este jogo"/"porta para Windows" não funciona; você precisa entender a arquitetura, formatos, APIs antigas, o que observar e como provar que a reconstrução bate com o original. O pensamento continua com você; a ferramenta acelera a coleta de evidências. [A]
6. Mantenha evidência e procedência do que o agente descobre (o REA registra isso). [A]
7. Primeiro corrija o comportamento, depois embeleze: "embelezar uma física errada só produz um erro mais bonito". [A]
8. Fidelidade só aparece usando: uma checklist 119/119 com 2.900 testes ainda não pega a "sensação" errada; compare com o original rodando lado a lado. [A]
9. Configuração que depende de uma sequência secreta de passos manuais (registry, Wine, wrappers) não é preservação: empacote num launcher reproduzível. [A]
10. Não redistribua conteúdo protegido; valide a versão do original por hash (SHA-256) e mostre o hash quando encontrar variante desconhecida, em vez de adivinhar. [A]
11. Peça bug reports com dados: log, hash, sistema, GPU, versões e passos para reproduzir; "não funcionou" não ajuda. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Código barato também barateia a decisão de jogar código fora." | Descartou ~250 mil linhas | out/2026 | Sim |
| Rewiring entrega muito mais por token que decomp completo, quando a meta é usar | Lista fechada de problemas | out/2026 | Sim |
| Recomps completos continuam difíceis: meses/anos e muita validação | Experiência | out/2026 | Sim |
| Depois de ter um original jogável para comparar, o recomp voltou a fazer sentido | Cada contribuição ataca uma diferença visível | out/2026 | Sim |
| Abandonware não concede licença | Preservação ≠ redistribuição | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| REA (Ghidra, Hopper, IDA, Frida operados por agente) | Engenharia reversa assistida | Com conhecimento técnico | Como "botão mágico" | — | Atual (ferramenta dele) |
| Claude, Codex | Escrever e testar código | — | — | — | Atual |
| Rust, wgpu | Launcher e recomp | — | — | Linux/Windows | Atual |
| Wine, Proton (GE-Proton 11), gamescope | Rodar o executável original | Linux | — | Linux | Atual |
| OpenCMR2 / CMR2Decomp | Inspiração (port nativo do CMR2) | — | — | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para reescrever um sistema antigo inteiro com agentes, ele perguntaria se o núcleo ainda funciona; se sim, faria um invólucro que conserta só as integrações. [A]
- Se, após dias, o agente produzir muito código sem convergir, ele pararia, registraria o aprendizado e mudaria de abordagem. [A]
- Se o objetivo é "voltar a usar" e não "entender tudo", ele escolheria a solução menor. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** sinal de deriva, custo afundado, preservar o núcleo, corrigir antes de embelezar.
- **Concordo em parte:** "invólucro" mantém dívidas do original (bugs, dependência de camadas de compatibilidade); para sistemas que precisam evoluir por anos, a reescrita gradual (strangler) pode ser necessária. [C]
- **Discordo / alternativa:** defina antes um critério objetivo de convergência (ex.: "em 3 dias, X funcionalidades jogáveis") para detectar a deriva mais cedo que 8 dias. [C]

## Termos explicados para o PM
- **Engenharia reversa:** entender como um programa funciona a partir do executável, sem o código-fonte.
- **Decomp/recomp:** reconstruir o código-fonte de um programa compilado e recompilá-lo.
- **Launcher/invólucro:** programa pequeno que prepara o ambiente e abre o original com ajustes.
- **Spike:** experimento curto para aprender e decidir, não para virar produto.
- **Custo afundado:** continuar algo ruim só porque já se gastou muito nele.

## Ligações
- Retrogames de corrida no Distrobox: https://akitaonrails.com/2026/04/19/retrogames-de-corrida-favoritos-no-distrobox/
- Reescrevi o OpenClaw em Rust (port incremental): https://akitaonrails.com/2026/03/16/reescrevi-o-openclaw-em-rust-funcionou-frankclaw/
- Driveclub e shadPS4 (depuração com IA): https://akitaonrails.com/2026/04/23/driveclub-shadps4-e-ia-como-aprender/
- Engenharia reversa com IA (REA): https://akitaonrails.com/2026/10/13/engenharia-reversa-com-ia-a-adobe-morreu/
