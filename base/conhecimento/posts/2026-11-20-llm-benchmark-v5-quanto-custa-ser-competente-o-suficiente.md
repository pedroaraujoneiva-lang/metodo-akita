# LLM Benchmark v5: Quanto Custa ser Competente o Suficiente?

- **Fonte:** https://akitaonrails.com/2026/11/20/llm-benchmark-v5-quanto-custa-ser-competente-o-suficiente/ · repositório https://github.com/akitaonrails/llm-coding-benchmark
- **Data:** 20/11/2026 · **Tipo:** benchmark (custo e velocidade)
- **Situação em 2026:** Atual · **é a fonte mais recente do acervo sobre quais modelos comerciais ele usa e recomenda** (nov/2026); muda o critério de qualidade para custo, velocidade e cache.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Como todos os 16 modelos Tier A testados entregaram a mesma app Rails completa sem nenhum empurrão, a diferença ficou em custo (95x, de US$ 0,15 no GPT-6 Luna a US$ 14,19 no Grok 4.7) e tempo (12x, 7,4 min no GPT-6.1 Terra a 87 min no Grok); o preço por milhão de tokens engana, porque 94–99% da entrada é leitura de cache e verbosidade + regras de cache decidem a conta; ele hoje usa mais o Gemini 4 Neon, acha Opus 5.5 e GPT-6.2 Sol suficientes e raramente usa Fable 5.2 ou GPT-6.2 Astra.

## Quando a LLM deve consultar este cartão
- Escolher o modelo para uma tarefa considerando custo e prazo.
- O PM pergunta qual assinatura comprar (Claude Pro/Max, ChatGPT Plus/Pro, Google AI Pro, Z.ai).
- Estimar custo de usar API em agentes de código; entender prompt caching.
- Decidir entre modelos chineses e ocidentais pensando em preço real.

## Regras práticas
1. Não escolha pelo preço de tabela por milhão de tokens: em agente de código, 94–99% da entrada é cache read; compare custo real por tarefa (desconto de cache, custo de cache write, verbosidade, tarifa acima de certo contexto). [A]
2. Fique atento a "cache write" caro: no Claude Code com TTL de 1 h (2x o preço de entrada), a escrita de cache foi 30–37% da fatura. [A]
3. Modelos com mesmo preço de tabela podem custar o dobro um do outro: GPT-6.2 Astra (US$ 5,78, 40 mil tokens de saída) × Claude Fable 5.2 (US$ 12,96, 159 mil de saída). Verbosidade é custo. [A]
4. Para preço × velocidade, só GPT-6 Luna (US$ 0,15, 19 min) e GPT-6.1 Terra (US$ 0,50, 7,4 min) estão na fronteira de Pareto. [A]
5. Saiba o que se ganha subindo de modelo: Luna/Terra entregam o mínimo que cumpre a especificação (4 arquivos de teste, ~260–320 linhas em `app/`); Sonnet 5.5, Gemini 4 Neon, Opus 5.5 e Fable 5.2 modularizam mais e escrevem 12–21 arquivos de teste. [A]
6. O meio da tabela (US$ 1,78–3,39: Qwen 4 Max, Gemini 4 Hydrogen, GPT-6.2 Sol, Claude Sonnet 5.5, Kimi K3.1 Pro, Gemini 4 Neon, Gemini 4 Carbon) é onde mora o custo-benefício real; Sonnet, Kimi e Hydrogen entregam em ~16 min por ~US$ 2. [A]
7. Não use modelo de topo para tarefa simples: "pare de pagar tarifa de foguete para fazer entrega de bicicleta". Fable 5.2 e GPT-6.2 Astra devoram quota sem ganho proporcional. [A]
8. Não presuma que modelos chineses são sempre mais baratos: DeepSeek V4 Pro (36,8M tokens) sai US$ 10,59 via OpenRouter; GLM-5.3 custa US$ 6,08 na API oficial (mais que Opus 5.5), mas US$ 1,58 em provedores com desconto ou no plano Coding Lite. [A]
9. Entre chineses no dia a dia, prefira GLM-5.3, depois Kimi K3.1 Pro; DeepSeek V4.1 Flash só quando todas as outras quotas acabaram (precisa de "babá": abandona tarefa, entra em loop). [A]
10. Não recomende modelo cuja quota impede o uso (Muse Wonder estourou a quota em 12 chamadas): modelo ótimo inutilizável não serve. [A]
11. Confira preços promocionais com data de fim (Gemini 4 Carbon dobra em 1º/12/2026) e tarifas de horário (DeepSeek off-peak). [A]
12. Use a tabela de ponto de equilíbrio para decidir assinatura vs API (ex.: Claude Pro US$ 20 se paga com ~9 execuções de Sonnet 5.5 no mês; ChatGPT Plus com ~40 de Terra). [A]
13. Escolha pelo seu problema e teste no seu código: medir tempo e tokens por tarefa real; nenhum benchmark (nem o dele) decide por você. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Em qualidade de código, "o jogo perdeu a graça" | Todos os 16 passaram de primeira; Fable 5.2 / GPT-6.2 Astra não mudam o dia a dia | nov/2026 | Sim |
| Novos modelos tendem a ficar mais caros ou queimar mais tokens | Percepção dele que motivou o v5 | nov/2026 | Opinião |
| O cache de prompt manda na conta | Economia de 69–94% | nov/2026 | Sim |
| A OpenAI (Luna, Terra) bate os chineses em preço real de entrega | Tabela | nov/2026 | Sim no recorte |
| Uso pessoal: mais Gemini 4 Neon do que Opus 5.5 ou GPT-6.2 Sol; raramente Fable 5.2 ou Astra; muitas vezes Sonnet 5.5 ou Terra bastariam | Experiência diária | nov/2026 | Sim (fonte mais recente) |
| DeepSeek é o único da geração que ainda se comporta mal | Babá, loops, abandono | nov/2026 | Sim (opinião dele) |
| Não existe um único modelo certo para todos | Complexidade do domínio varia | Atemporal | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| GPT-6 Luna (`codex`) | US$ 0,15, 19 min | Tarefas simples, orçamento mínimo | Quando precisa de testes extensos | API/assinatura | nov/2026 |
| GPT-6.1 Terra (`codex`) | US$ 0,50, 7,4 min, 4,67M tokens | Padrão rápido e barato | — | — | nov/2026 |
| Claude Sonnet 5.5 (`claude`) | US$ 2,14, 15,7 min | Dia a dia com testes mais completos | — | Claude Pro US$ 20 | nov/2026 |
| Gemini 4 Neon / Hydrogen / Carbon (`agy`) | US$ 3,10 / 1,89 / 3,29 (Carbon dobra em 1º/12) | Neon é o que ele mais usa hoje | — | Antigravity, Google AI Pro | nov/2026 |
| GPT-6.2 Sol | US$ 2,02 | Tarefas difíceis | — | — | nov/2026 |
| Claude Opus 5.5 / GPT-6.2 Astra | ~US$ 5,75 | Problemas que merecem | Tarefas comuns | Max 20x / Pro 20x US$ 200 | nov/2026 |
| Claude Fable 5.2 | US$ 12,96 | Raramente | Quase sempre (devora quota) | — | nov/2026 |
| Grok 4.7 (`grok`) | US$ 14,19, 87 min | — | Tarefas desse porte | — | nov/2026 |
| Qwen 4 Max (`qwen`) | US$ 1,78, 44 min | — | Pressa | — | nov/2026 |
| Kimi K3.1 Pro | US$ 2,66 (1,92 OpenRouter) | Segunda opção chinesa | — | — | nov/2026 |
| GLM-5.3 | US$ 6,08 oficial / 1,58 OpenRouter / plano US$ 18 | Primeira opção chinesa dele, via plano ou desconto | API oficial | — | nov/2026 |
| DeepSeek V4.1 Flash / V4 Pro | Baratos por desconto de cache, mas verbosos | Último recurso | OpenRouter (V4 Pro caro) | — | nov/2026 |
| Muse Wonder 1.0 | Fora do ranking por quota | — | Não recomendado | — | nov/2026 |
| Rails + RubyLLM, Tailwind, Hotwire, Minitest + SimpleCov, RuboCop, Brakeman, Docker Compose | Stack da tarefa do v5 | — | — | — | Atual |

## Receitas e comandos
Escopo do v5 [A]: app Rails de chat com RubyLLM, 14 objetivos (Tailwind, Hotwire/Stimulus/Turbo Streams, streaming real, persistência segura com `WEB_CONCURRENCY=2`, tools `server_time` e `calculator`, auto-título com structured output, orçamento de tokens, Minitest + SimpleCov, RuboCop, Brakeman, Dockerfile e Compose). Fase 1 construção; Fase 2 validação local e em Docker; até 2 nudges padronizados (nenhum foi usado).
Custo calculado em 5 baldes [A]: `input_uncached`, `cache_read`, `cache_write`, `output`, `reasoning`, sobre a tabela oficial de 19/11/2026.

## Como o Akita decidiria (heurísticas)
- Se o PM pedir uma tarefa comum, ele usaria Terra, Sonnet 5.5 ou Gemini 4 Neon. [A]
- Se a tarefa for difícil, Opus 5.5 ou GPT-6.2 Sol já sobram; Fable/Astra quase nunca. [A]
- Se o orçamento for o principal, GPT-6 Luna ou Terra. [A]
- Se a quota dos ocidentais acabar, GLM-5.3, depois Kimi; DeepSeek por último. [A]
- Se o PM perguntar "qual plano assinar?", ele faria a conta de execuções por mês contra o custo por execução. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** medir custo por tarefa real (com cache) em vez de preço de tabela é a forma certa; o alerta sobre verbosidade é valioso.
- **Concordo em parte:** "Luna/Terra bastam" vale para uma app do zero com especificação clara; em código legado grande ou mudanças delicadas, a cobertura extra dos modelos maiores pode valer o preço (os próprios números de testes sugerem isso). [D]
- **Discordo / alternativa:** para o PM, que paga por assinatura e não por token, o critério prático é quota e velocidade do plano, não custo por execução; uma assinatura intermediária (ex.: Claude Pro ou ChatGPT Plus) + um segundo fornecedor de reserva costuma bastar. [C] Todos os nomes de modelos aqui são posteriores ao meu conhecimento (jun/2026); trate como relatado. [C]

## Correções
| No original | Correto |
|---|---|
| "Todos os 16 passaram no gate de qualidade de primeira, com zero nudges" | Vale para a tabela; o Opus 5.5 recebeu dois nudges falsos por bug do runner (sem Redis), excluídos do custo |

## Termos explicados para o PM
- **Prompt caching:** o provedor guarda partes repetidas do pedido e cobra bem menos para relê-las.
- **Cache hit:** porcentagem da entrada que veio do cache.
- **Cache write:** custo de gravar no cache (no Claude, mais caro que a entrada normal).
- **Fronteira de Pareto:** opções que não perdem para nenhuma outra em todos os critérios ao mesmo tempo.
- **Nudge:** empurrão padronizado quando o agente trava.
- **Verbosidade:** quantidade de texto/tokens que o modelo gera; mais verboso = mais caro e lento.
- **OpenRouter:** intermediário que revende acesso a vários modelos, às vezes mais barato, às vezes mais caro.

## Ligações
- LLM Benchmark v4: Gemini 4 Argon, GPT Sol 6.1 Terra... — https://akitaonrails.com/2026/10/28/llm-benchmark-v4-gemini-4-argon-gpt-sol-6-1-terra-kimi-k3-1-pro-claude-sonnet-5-5/
- LLMs, agentes, competente o suficiente — https://akitaonrails.com/2026/10/12/llms-agentes-competente-o-suficiente/
- O veredito de open source — https://akitaonrails.com/2026/10/22/llm-benchmark-v4-o-veredito-de-open-source-ate-out-2026/
