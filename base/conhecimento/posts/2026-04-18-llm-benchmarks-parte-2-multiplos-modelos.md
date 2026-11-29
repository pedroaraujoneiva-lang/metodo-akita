# LLM Benchmarks Parte 2: Vale Combinar Múltiplos Modelos no Mesmo Projeto? Claude + GLM??

- **Fonte:** https://akitaonrails.com/2026/04/18/llm-benchmarks-parte-2-multiplos-modelos/
- **Data:** 18/04/2026 (marcado obsoleto pelo autor em 24/04/2026) · **Tipo:** benchmark
- **Situação em 2026:** Superado · rankings revistos na parte 3; a descoberta principal (multi-modelo não vale em projeto novo coeso) foi mantida no post canônico e segue útil.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Em 7 combinações "planejador + executor" (Claude Code, opencode, Codex), o modelo principal nunca chamou o subagente: em projeto novo coeso, delegar custa mais em coordenação do que economiza; e o mesmo modelo variou de Tier 1 a Tier 3 conforme o harness e a rodada.

## Quando a LLM deve consultar este cartão
- O PM sugere "Opus planeja, modelo barato executa" para economizar.
- Configurar subagentes (`.claude/agents/*.md`, opencode, Codex TOML).
- Escolher entre Claude Code e opencode; assinatura vs pagar por token.
- Interpretar benchmarks de uma única rodada.

## Regras práticas
1. Para projeto novo (greenfield) e coeso, use um modelo forte sozinho; não configure planejador + executor. Cada parte depende das outras e o plano nunca é perfeito de primeira; o laço planejar-tentar-ajustar fica mais caro com dois modelos. [A]
2. Multi-modelo só vale para tarefas paralelas e desacopladas (mesma transformação em 30 arquivos, tradução de centenas de posts) ou pesquisa pesada seguida de implementação mecânica. [A]
3. Um plano não transfere conhecimento factual de API: o executor menor implementa a API que acha que existe. [A]
4. A decisão de delegar é do modelo principal, guiada só pela `description` do subagente; não dá para forçar. Não force para "provar" algo. [A]
5. Não configure subagente "de mentira" esperando efeito placebo: muda o comportamento de forma imprevisível, custa tempo e tokens, não corrige erros. [A]
6. Uma rodada não prova nada: o mesmo modelo, mesmo prompt, variou entre tiers. Rankings são sinal, não prova; para produção, prefira modelo robusto à variância. [A]
7. Antes de culpar o modelo ("o 4.7 piorou"), peça o prompt, o repositório e o contexto; muitas vezes o culpado é um CLAUDE.md ruim ou contexto contaminado com documentação desatualizada. [A]
8. Testes que mockam uma API alucinada passam e não provam nada; contagem de testes é métrica de vaidade quando o mock está errado. [A]
9. Claude Code + assinatura (Pro/Max) para trabalho interativo, CLAUDE.md, skills, MCP, Plan mode e sessões longas; opencode para uso automatizado/headless, multi-provedor, saída JSON e comparações neutras. [A]
10. Pagando por token: uso leve → opencode mais barato (Claude Code carregou 6–11 M tokens de cache por execução vs ~210 K); uso pesado → Max 20x (US$ 200/mês) sai mais barato. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Opus planeja, Qwen executa" é mito para projeto real | Coordenação + conhecimento factual | abr/2026 | Sim (para greenfield) |
| O harness afeta a correção, não só o custo | Opus Tier 1 no opencode, 2/3 no Claude Code | abr/2026, amostra pequena | Hipótese |
| Claude Code + Max é a recomendação para 99% | Features e custo de assinatura | abr/2026 | Revisto depois (ver maratona e benchmarks) |
| Opus 4.7 não piorou em relação ao 4.6 | Centenas de horas de uso | abr/2026 | — |
| Ele perdeu chance de economizar na tradução usando Sonnet como executor | Tarefa paralela | abr/2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code subagentes (`.claude/agents/*.md`, ferramenta Task) | Delegar a outro modelo | Tarefas paralelas | Greenfield coeso | — | Atual |
| opencode (agentes em JSON, `--format json`) | Harness neutro | Automação, CI | — | Todos | Atual |
| Codex CLI (`-c agents.<nome>.config_file=...`) | Subagentes GPT | — | — | — | Atual |
| Opus 4.7, Sonnet 4.6, Haiku 4.5, GPT 5.4, GLM 5.1, Qwen 3.6 | Modelos testados | — | — | — | Versões de abr/2026 |

## Receitas e comandos
- Subagente Claude Code: arquivo Markdown com frontmatter `name`, `description` ("Use PROACTIVELY for..."), `model`; corpo = prompt do subagente. [A]
- Claude Code automatizado: `claude -p --output-format stream-json`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM propor dois modelos para economizar num app novo, ele recusaria e usaria um modelo forte. [A]
- Se o PM tiver uma tarefa repetitiva em centenas de arquivos independentes, ele usaria orquestrador + executor barato. [A]
- Se alguém disser "o modelo novo piorou", ele pediria evidência reproduzível. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** custo de coordenação, variância, "mock errado não prova nada".
- **Concordo em parte:** "o harness piora a correção" com 3 rodadas por lado é pouca amostra, como o próprio autor reconhece. [C]
- **Discordo / alternativa:** subagentes também servem para isolar contexto (pesquisa barulhenta num subagente, para não poluir o principal), não só para economizar; esse uso não foi testado. [C]

## Termos explicados para o PM
- **Subagente:** um segundo agente que o principal pode chamar para uma tarefa.
- **Harness:** o programa que "veste" o modelo (Claude Code, opencode, Codex) com ferramentas e regras.
- **Greenfield:** projeto começando do zero.
- **Variância:** o mesmo pedido dá resultados diferentes a cada vez.

## Ligações
- Benchmark parte 1: https://akitaonrails.com/2026/04/05/testando-llms-open-source-e-comerciais-quem-consegue-bater-o-claude-opus/
- Parte 3 (canônico): https://akitaonrails.com/2026/04/24/llm-benchmarks-parte-3-deepseek-kimi-mimo/
- Planner + Executor ($$): https://akitaonrails.com/2026/04/25/llm-benchmarks-vale-a-pena-misturar-2-modelos/
