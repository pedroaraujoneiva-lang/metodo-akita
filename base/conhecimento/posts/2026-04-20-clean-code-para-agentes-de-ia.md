# Clean Code pra Agentes de IA

- **Fonte:** https://akitaonrails.com/2026/04/20/clean-code-para-agentes-de-ia/
- **Data:** 20/04/2026 · **Tipo:** ensaio técnico (engenharia de software para agentes)
- **Situação em 2026:** Atual · um dos textos centrais do método dele para trabalhar com agentes; traz um template de CLAUDE.md pronto para uso. Limites citados (2.000 linhas por leitura) podem mudar por ferramenta.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Quando o leitor principal do código é um agente, os princípios do Clean Code continuam valendo, mas mudam de peso: funções e arquivos pequenos, responsabilidade única e nomes "grepáveis" viram restrição técnica; comentários de "porquê" passam a ser valiosos; e nada disso acontece se você não escrever as regras num CLAUDE.md/AGENTS.md.

## Quando a LLM deve consultar este cartão
- Começar qualquer projeto novo com agente: escrever o CLAUDE.md/AGENTS.md.
- Revisar código gerado por agente (tamanho, nomes, testes, comentários).
- Decidir se remove comentários "verbosos" num code review.
- Organizar estrutura de diretórios, logs, comandos de teste e setup.

## Regras práticas
(Em ordem de importância segundo ele.)
1. **Funções e arquivos pequenos:** funções de 4–20 linhas; arquivos abaixo de 500 (ideal 200–300) para caber numa única leitura do agente, sem truncamento. [A]
2. **Responsabilidade única (SRP):** três classes de 250 linhas são melhores para o agente que uma de 800, mesmo total. [A]
3. **Nomes específicos e únicos:** evite `data`, `handler`, `Manager`, `Service`; um bom nome retorna menos de ~5 resultados no grep. Grep é a principal forma de navegação do agente. [A]
4. **Comentários de porquê e proveniência:** registre por que a abordagem foi escolhida, qual bug/issue/commit motivou, qual limitação externa obriga. Não apague os comentários que o agente escreveu; só os óbvios. Docstrings públicas com intenção + um exemplo. [A]
5. **Tipos explícitos:** TypeScript em vez de JS, type hints em Python, RBS em Ruby; o agente erra menos com tipos. [A]
6. **Sem duplicação (DRY):** o agente atualiza uma cópia e esquece as outras. [A]
7. **Testes que o agente roda sozinho:** um comando documentado (README/CLAUDE.md/Makefile), saída previsível, sem setup manual, banco semeado à mão ou segredo. Teste a cada commit, CI rígido, cobertura > 80% (95%+ na regra de negócio). "TDD virou obrigação técnica." [A]
8. **Estrutura de diretórios previsível:** siga a convenção do framework (Rails, Django, Next.js, Laravel). [A]
9. **Injeção de dependência:** dependências por construtor/parâmetro e bibliotecas externas atrás de uma interface fina; centralize configuração (ele precisou tocar 24 arquivos para trocar um nome de modelo hardcoded). [A]
10. **Pouco aninhamento:** máximo 2 níveis; early return, guard clauses, pattern matching. [A]
11. **Erros com contexto:** a mensagem inclui o valor recebido e o formato esperado. [A]
12. **Formatação:** use o formatador padrão da linguagem (`cargo fmt`, `gofmt`, `prettier`, `black`/`ruff`, `rubocop -A`) no pre-commit; não discuta estilo. [A]
13. **Sem comentários óbvios** (`// incrementa i`): custam tokens. [A]
14. **Novidades da era dos agentes:** arquivo de regras (CLAUDE.md, AGENTS.md, `.cursor/rules`) curto, imperativo, em bullets; README com arquitetura (diagrama ASCII/Mermaid); logs estruturados em JSON; comandos de validação previsíveis (`make lint`, `pnpm test`); scripts de setup idempotentes (`bin/setup`). [A]
15. **Nenhum LLM faz isso por padrão.** Sem regras escritas, o agente faz funções de 80 linhas, arquivos de 2.000, sem DI, duplicando. Escreva as regras: ele lê a cada iteração e segue. [A]
16. **Programação defensiva também precisa ser pedida:** circuit breaker, retry com backoff, timeout, degradação graciosa; liste no CLAUDE.md as categorias que o projeto precisa. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| O leitor primário do código agora é o agente | "VS Code é o novo cartão perfurado" | abr/2026 | Sim |
| Comentário verboso deixou de ser "code smell" | O agente lê e usa o contexto | inversão em relação a 2008 | Sim (exceto óbvios) |
| XP/TDD viraram o jeito certo de trabalhar com agente | Em 274 commits o CI pegou bug real 50+ vezes | fev–abr/2026 | Sim |
| Quem desprezou fundamentos está apanhando | Agente sem teste chuta | — | Sim |
| "Código limpo nunca foi moda. Virou infraestrutura." | — | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| CLAUDE.md / AGENTS.md / `.cursor/rules` / `copilot-instructions.md` | Regras do projeto para o agente | Sempre | Prosa longa | — | Atual |
| ripgrep | Navegação do agente | — | — | Todos | Atual |
| Formatadores (cargo fmt, gofmt, prettier, black/ruff, rubocop) | Estilo automático | Pre-commit | — | — | Atual |
| TypeScript, type hints, RBS | Tipos | Sempre que possível | — | — | Atual |
| Mermaid / ASCII | Diagramas no README | — | — | — | Atual |

## Receitas e comandos
Template de CLAUDE.md proposto por ele (resumo fiel; o original está em inglês, ~100 linhas, ~500 tokens):
```markdown
## Code style
- Functions: 4-20 lines. Split if longer.
- Files: under 500 lines. Split by responsibility.
- One thing per function, one responsibility per module (SRP).
- Names: specific and unique. Avoid `data`, `handler`, `Manager`.
  Prefer names that return <5 grep hits in the codebase.
- Types: explicit. No `any`, no `Dict`, no untyped functions.
- No code duplication. Extract shared logic into a function/module.
- Early returns over nested ifs. Max 2 levels of indentation.
- Exception messages must include the offending value and expected shape.
## Comments
- Keep your own comments. Don't strip them on refactor.
- Write WHY, not WHAT. Docstrings on public functions: intent + one usage example.
- Reference issue numbers / commit SHAs when a line exists because of a specific bug.
## Tests
- Tests run with a single command: `<project-specific>`.
- Every new function gets a test. Bug fixes get a regression test.
- Mock external I/O with named fake classes, not inline stubs.
- Tests must be F.I.R.S.T.
## Dependencies
- Inject dependencies through constructor/parameter, not global/import.
- Wrap third-party libs behind a thin interface owned by this project.
## Structure
- Follow the framework's convention. Small focused modules. Predictable paths.
## Formatting
- Use the language default formatter. Don't discuss style beyond that.
## Logging
- Structured JSON for debugging/observability; plain text only for user-facing CLI output.
```
Ele frisa: é ponto de partida, ajuste à sua linguagem e time. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM iniciar um projeto, a primeira entrega seria o CLAUDE.md/AGENTS.md com essas regras e o comando único de testes. [A]
- Se o revisor quiser apagar comentários explicativos do agente, ele diria para manter (só tirar os óbvios). [A]
- Se um arquivo passar de 500 linhas ou uma função de 20, ele pediria para quebrar. [A]
- Se o projeto for Python/JS sem tipos, ele priorizaria adicionar tipos antes de refatorar lógica. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** quase tudo; o template é uma base muito boa.
- **Concordo em parte:** "4–20 linhas" como regra rígida gera fragmentação excessiva em algumas linguagens; trate como alvo, não lei. Comentários com SHA de commit envelhecem; prefira link para issue e mantenha-os atualizados. [C]
- **Discordo / alternativa:** "menos de 5 resultados no grep" pode levar a nomes enormes; um bom equilíbrio é nome específico dentro de um módulo com namespace claro. [C]

## Correções
| No original | Correto |
|---|---|
| "Claude Opus tem contexto de 200k tokens, Sonnet de 1M" | No post sobre RAG (06/04/2026) o mesmo autor diz que Opus 4.6 e Sonnet 4.6 têm 1M; os limites dependem de versão e plano. Conferir. |
| "não pode os comentários" | Digitação: "não pode (pode = podar) os comentários" → "não apague os comentários". |

## Termos explicados para o PM
- **Clean Code:** livro de 2008 (Uncle Bob) sobre escrever código fácil de entender e mudar.
- **SRP:** cada parte do código tem um único motivo para mudar.
- **DRY:** não repetir a mesma lógica em vários lugares.
- **Injeção de dependência:** a peça recebe de fora aquilo de que precisa (ex.: o serviço de e-mail), o que permite trocar por uma versão falsa nos testes.
- **TDD:** escrever o teste antes (ou junto) do código.
- **F.I.R.S.T.:** testes rápidos, independentes, repetíveis, que se autoverificam e escritos na hora certa.
- **Idempotente:** pode rodar de novo sem estragar nada.

## Ligações
- VS Code é o novo cartão perfurado: https://akitaonrails.com/2026/04/11/vs-code-e-o-novo-cartao-perfurado/
- RAG está morto?: https://akitaonrails.com/2026/04/06/rag-esta-morto-contexto-longo/
- Do Zero a Pós-Produção em 1 Semana: https://akitaonrails.com/2026/02/20/do-zero-a-pos-producao-em-1-semana-como-usar-ia-em-projetos-de-verdade-bastidores-do-the-m-akita-chronicles/
- Software Nunca Está "Pronto": https://akitaonrails.com/2026/03/01/software-nunca-esta-pronto-4-projetos-a-vida-pos-deploy-e-por-que-one-shot-prompt-e-mito/
