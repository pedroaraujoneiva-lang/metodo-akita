# LLM Benchmarks: Vale a Pena ($$) Misturar 2 Modelos? (Planner + Executor)

- **Fonte:** https://akitaonrails.com/2026/04/25/llm-benchmarks-vale-a-pena-misturar-2-modelos/
- **Data:** 25/04/2026 · **Tipo:** benchmark + ensaio
- **Situação em 2026:** Superado (números) · modelos e preços de abr/2026 foram substituídos; a conclusão estrutural (dependência entre tarefas decide se paralelizar ajuda; multi-agente em projeto coeso é otimização prematura) é atemporal.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Em três rodadas (subagente livre, delegação forçada, orquestração manual entre processos), nenhuma combinação "planejador forte + executor barato" superou Opus 4.7 sozinho (97/100, 18 min, ~US$ 4); como em async/await, delegar só ajuda quando as tarefas são independentes, e em projeto coeso só adiciona custo de coordenação.

## Quando a LLM deve consultar este cartão
- O PM quer montar pipeline de vários agentes/modelos para economizar.
- Decidir quando paralelizar trabalho entre subagentes.
- Calcular custo de uso de agentes: por token vs assinatura.
- Avaliar promessas de "orquestrei 20 agentes em paralelo".

## Regras práticas
1. Antes de paralelizar, olhe a estrutura de dependência: tarefas independentes (traduzir 100 documentos, aplicar o mesmo refactor em 50 arquivos, converter 200 imagens) → delegar/paralelizar funciona; tarefas com dependências (construir um app coeso) → ficam sequenciais, e agentes extras só adicionam overhead. "Async não cria paralelismo, só expõe o que já existia." [A]
2. Para o caso paralelizável, o modelo forte planeja uma vez, descreve a transformação de forma reutilizável e despacha subagentes; o custo do planejador se dilui no volume. [A]
3. Some o custo escondido do orquestrador: cada despacho custou 3–5 turnos do planejador; a orquestração manual saiu ~3x mais cara que o modelo sozinho. [A]
4. Em assinatura (Pro/Max/Plus), o custo marginal de uma chamada é zero até a cota: otimizar tokens com vários modelos é otimizar um custo que não está sendo cobrado. [A]
5. Otimização prematura: não gaste o fim de semana montando orquestração para economizar US$ 30/mês antes de validar o produto. Primeiro entregue. [A]
6. Peça o resultado: quem se gaba de orquestrar dezenas de agentes e não mostra app em produção é "vendedor de fumaça". Benchmark sério é aberto e auditável. [A]
7. Vibe coding sério: desligue o IDE, não edite código à mão, atue como PM + QA + tech lead mentor e deixe o modelo escrever; nesse modo fica óbvio que dois modelos geram overhead. Se o plano precisa conter cada linha de código, por que delegar? [A]
8. Um planejador com prompts prescritivos (nomeando a API real) melhora muito um executor fraco (GLM 5.1: 46 → 93), mas o ganho é pago no planejador; se você tem acesso ao forte, use-o sozinho. [A]
9. Exceção estreita: quem já satura a cota mensal da assinatura pode desviar parte do trabalho para um executor barato bom (Opus + Kimi K2.6 deu 95/100). [A]
10. Maturidade das ferramentas em volta do modelo importa tanto quanto o modelo: DeepSeek V4 Pro falhava em silêncio no opencode (o SDK removia `reasoning_content`, e um fallback do Opus escrevia no lugar). Inspecione os traces, não só o "concluído". [A]
11. Adapte o benchmark ao seu caso real (código legado, integrações) antes de decidir. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Multi-agente em coding contínuo é "otimização prematura disfarçada" | Solo vence em qualidade, custo ou tempo | abr/2026 | Sim (estrutura) |
| Opus 4.7 solo no opencode é a melhor configuração | 97/100, 18 min, US$ 4 | abr/2026 | Modelos datados |
| Codex GPT 5.4 xHigh + medium é exceção útil | Cai de US$ 16 para 1–3, perde 3 pontos | abr/2026 | Datado |
| Assinaturas de US$ 20–200 são triviais perto de outros custos de aprendizado | — | — | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code `Task`, Codex `spawn_agent`, opencode subagentes | Delegação | Tarefas independentes | Projeto coeso | — | Atual |
| Opus 4.7, Sonnet 4.6, Haiku 4.5, GPT 5.4, Kimi K2.6, GLM 5.1, Qwen 3.6 Plus, DeepSeek V4 Pro | Planejadores/executores testados | — | — | — | Datados |
| ai-sdk | SDK usado pelo opencode | — | Com modelos que exigem eco de `reasoning_content` | — | Conferir |

## Receitas e comandos
- Prompt de delegação forçada (planejador proibido de usar Write/Edit/Bash; fluxo plan → delegate → converge → validate): `prompts/benchmark_prompt_forced_delegation.txt` no repositório llm-coding-benchmark. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "vários agentes trabalhando juntos" num sistema novo, ele perguntaria quais tarefas são realmente independentes; sem isso, um agente só. [A]
- Se o PM tiver um lote de trabalho idêntico em muitos arquivos/projetos, ele aprovaria um planejador + executores paralelos. [A]
- Se o PM quiser economizar, ele perguntaria primeiro se o produto já entrega valor. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a analogia com async/await é a melhor explicação de quando paralelizar.
- **Concordo em parte:** "desligue o IDE, não edite à mão" funciona para quem sabe revisar; para um PM não desenvolvedor, a revisão por testes e por um segundo agente revisor é ainda mais necessária. [C]
- **Discordo / alternativa:** subagentes também servem para proteger o contexto do agente principal (pesquisa, leitura de logs grandes), não só para economizar dinheiro. [C]

## Termos explicados para o PM
- **Planner/executor:** um modelo planeja, outro escreve o código.
- **Orquestração:** coordenar vários agentes.
- **Pay-as-you-go:** pagar por uso (por token), sem mensalidade.
- **Otimização prematura:** gastar esforço economizando antes de saber se vale a pena.
- **Trace:** registro detalhado do que o agente fez passo a passo.

## Ligações
- Parte 2 (multi-modelo): https://akitaonrails.com/2026/04/18/llm-benchmarks-parte-2-multiplos-modelos/
- Parte 3 (canônico): https://akitaonrails.com/2026/04/24/llm-benchmarks-parte-3-deepseek-kimi-mimo/
- Clean Code pra Agentes de IA: https://akitaonrails.com/2026/04/20/clean-code-para-agentes-de-ia/
- DeepClaude: https://akitaonrails.com/2026/05/04/llm-benchmarks-deepseek-unlocked-deepclaude/
