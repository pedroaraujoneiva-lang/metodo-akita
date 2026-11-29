# Primeiras Impressões usando Oh-My-Pi e OpenCode

- **Fonte:** https://akitaonrails.com/2026/05/25/primeiras-impressoes-usando-oh-my-pi-e-opencode/
- **Data:** 25/05/2026 · **Tipo:** review / comparação de harnesses de agentes
- **Situação em 2026:** Atual · é a recomendação mais recente do lote sobre qual harness usar; versões (OpenCode 1.15, Oh-My-Pi 15.2) e políticas de assinatura mudam rápido, confira.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O resultado depende de modelo **e** harness: use Claude Code para Opus (plano Anthropic), OpenCode para GPT 5.5 (plano OpenAI), evite o Codex CLI quando houver alternativa, deixe o Oh-My-Pi para projetos cheios de artefatos (SQLite, PDF, planilhas), e nunca confie numa só LLM para auditar.

## Quando a LLM deve consultar este cartão
- Escolher a ferramenta de agente do PM e o modelo.
- O PM quer usar o plano Claude Pro/Max em ferramenta de terceiros.
- Revisão de PR / auditoria de código com IA.
- Decidir se paraleliza com subagentes.
- Decidir se usa modelo local "grátis" ou com contexto pequeno.
- Projetos com muitos arquivos não-código (SQLite, PDF, XLSX, notebooks, ZIP).

## Regras práticas
1. Harness é o programa entre você e o modelo: monta o system prompt, lê `AGENTS.md`/`CLAUDE.md`, define e executa ferramentas, gerencia permissões, plano, subagentes, compaction e interrupção. O mesmo modelo se comporta diferente em harnesses diferentes. [A]
2. Não use o plano Claude Free/Pro/Max (OAuth) em ferramentas de terceiros via hack: viola a política da Anthropic e pode custar a conta. Para Opus com plano, use Claude Code. [A]
3. Para GPT 5.5 com plano da OpenAI, prefira OpenCode ao Codex CLI (plano fraco, interrupção ruim, às vezes não termina o que prometeu). [A]
4. Steering (interromper e redirecionar sem perder a sessão) é obrigatório para Agile Vibe Coding. Claude Code é ótimo; OpenCode e Oh-My-Pi chegam perto; Codex não. [A]
5. Nunca confie numa única LLM para revisar algo importante: no mesmo PR, três combinações acharam conjuntos diferentes de problemas e nenhuma achou todos. Rode revisões com mais de um modelo/harness. [A]
6. Não force paralelismo com muitos subagentes: programação tem caminho crítico; coordenação come o ganho. Paralelize só lotes independentes (traduzir para 10 idiomas, converter 200 imagens). [A]
7. Não economize tokens cortando o contexto: deixe o harness rodar comandos e ler o output inteiro (log, stack trace, stderr). Copiar e colar pedaços manualmente deixa o modelo cego. [A]
8. Contexto mínimo para sessão séria: 200 mil tokens; abaixo de 100 mil é praticamente inutilizável em sessões longas. Por isso modelos de fronteira (~1M) e não modelos locais. [A]
9. Para economizar, use um modelo de nuvem de geração anterior (ex.: Kimi K2.6), não um modelo local pequeno. [A]
10. Se o custo de ~US$ 100/mês de plano é impeditivo, o problema é retorno sobre o investimento, não token. [A]
11. Prefira o pacote que funciona pronto (Oh-My-Pi, OpenCode, Claude Code) a montar o harness do zero (Pi puro), a menos que montar seja o objetivo. "Entrega primeiro, ajusta depois." [A]
12. Para busca/alteração estrutural de código (codemod), ferramentas de AST evitam falsos positivos em strings e comentários; para renomear símbolos, LSP rename é mais correto. [A]
13. Fique atento a edições que deveriam ser localizadas: o Oh-My-Pi retraduziu um arquivo inteiro quando pediu-se uma mudança pequena. Peça e verifique edições mínimas. [A/D]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Codex é um harness inferior; o GPT não | Plano fraco, interrupção ruim, tarefas incompletas | mai/2026 | Datado; ele já previa que o Codex poderia melhorar |
| OpenCode + GPT 5.5 = modelo "menos nerfado" | Harness deixa o modelo trabalhar melhor | mai/2026 | Datado; conferir |
| Claude Code tem a melhor compaction/memória | Camadas vistas no código vazado | mai/2026 | Sim, em mai/2026 |
| Oh-My-Pi brilha com artefatos variados | `read` universal (SQLite, PDF, XLSX, ipynb, ZIP, URL) | mai/2026 | Sim |
| Pi puro é como NeoVim sem plugins | Ótimo para quem gosta de montar; ruim para começar | mai/2026 | Opinião |
| Mais agentes ≠ mais paralelismo | Benchmark de 25/04/2026; modelos bons nem delegam | mai/2026 | Sim |
| Modelos locais (Qwen) são Tier C ou pior para código sério | Benchmark de 24/04/2026; KV cache limita contexto | mai/2026 | Sim em mai/2026; conferir |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code + Opus 4.7 | Harness + modelo principal | Plano Anthropic | Usar plano em terceiros | Terminal Linux/macOS | Atual |
| OpenCode (1.15.x) + GPT 5.5 | Harness para plano OpenAI (ChatGPT Plus, Copilot, GitLab Duo) | Código comum | — | Terminal | Atual |
| Codex CLI | Harness da OpenAI | Só se não houver alternativa | Com alternativa disponível | Terminal | Atual, criticado |
| Oh-My-Pi (15.2.x, Bun) | Harness com muitas ferramentas (AST, LSP, read universal) | Data science, auditoria, artefatos variados | Quando se quer algo enxuto/polido | Terminal | Atual |
| Pi | Harness minimalista (read, bash, edit, write, grep, find, ls) | Quem quer montar o próprio | Para começar | Terminal | Atual |
| Kimi K2.6 | Modelo de nuvem barato | Economizar | — | API | Atual |
| Qwen local | Laboratório | Estudo | Programação séria | GPU local | — |
| NeoVim/LazyVim, Tmux/Zellij, Kitty/Ghostty/Alacritty | Fluxo de terminal dele | — | — | Linux | Atual |

## Receitas e comandos
- Recomendação curta dele (mai/2026): Opus → Claude Code; GPT 5.5 → OpenCode; artefatos variados → Oh-My-Pi; evitar Codex; Pi puro só para quem gosta de montar. [A]
- No OpenCode, login com assinatura via `/connect` ou `/login` (OAuth ≠ API key). [A]
- Leitura de SQLite no Oh-My-Pi: `file.db`, `file.db:table`, `file.db:table?where=...&order=...`, `file.db?q=SELECT ...` (somente leitura). [A]

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "qual ferramenta de IA?": Claude Code com Opus como base; OpenCode com GPT 5.5 como segunda opinião. [A]
- Se o PM quiser usar a assinatura do Claude em outra ferramenta: não. [A]
- Se for revisar PR importante: pelo menos duas revisões com modelos/harnesses diferentes. [A]
- Se o PM sugerir "vários agentes em paralelo para acelerar": só para tarefas independentes. [A]
- Se o PM quiser "usar modelo local para economizar": desaconselharia para código sério; sugeriria modelo de nuvem mais barato. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** "modelo + harness" e "revisão com mais de uma LLM" são lições centrais e duráveis.
- **Concordo em parte:** a crítica ao Codex é de maio/2026; harnesses evoluem a cada mês. Reavalie antes de descartar. [D]
- **Discordo / alternativa:** "se não pode pagar US$ 100/mês, o problema é ROI" ignora contextos (estudante, câmbio); para o PM, começar com um plano menor e medir o uso (ai-usagebar) é razoável. [C]

## Correções
| No original | Correto |
|---|---|
| Nenhum erro factual evidente | — |

## Termos explicados para o PM
- **Harness:** "arreio" do modelo: o programa que dá ferramentas, regras e memória ao LLM.
- **Steering:** redirecionar o agente no meio do trabalho.
- **AST:** árvore sintática; representação estrutural do código, permite buscar "chamadas de função" em vez de texto.
- **LSP:** protocolo que dá ao editor/agente inteligência de linguagem (ir para definição, renomear símbolo).
- **KV cache:** memória que o modelo usa para guardar o contexto; limita o tamanho da janela em GPUs pequenas.
- **OAuth vs API key:** login com a sua assinatura vs chave paga por uso.

## Ligações
- Memória de Agentes IA (18/05/2026): https://akitaonrails.com/2026/05/18/memoria-agentes-karpathy-llm-wiki-agentmemory/
- Dicas e Toolkit de IA do Akita (24/05/2026): https://akitaonrails.com/2026/05/24/dicas-e-toolkit-de-ia-do-akita-ai-jail-ai-memory-ai-usagebar/
- Por que as LLMs não te dão o resultado esperado (15/04/2026): https://akitaonrails.com/2026/04/15/como-falar-com-o-claude-code-efetivamente/
- Fora do lote: Benchmark de LLMs parte 3 (24/04/2026) https://akitaonrails.com/2026/04/24/llm-benchmarks-parte-3-deepseek-kimi-mimo/ · Vale misturar 2 modelos? (25/04/2026) https://akitaonrails.com/2026/04/25/llm-benchmarks-vale-a-pena-misturar-2-modelos/ · Código do Claude Code vazou (31/03/2026) https://akitaonrails.com/2026/03/31/codigo-fonte-do-claude-code-vazou-o-que-achamos-dentro/
