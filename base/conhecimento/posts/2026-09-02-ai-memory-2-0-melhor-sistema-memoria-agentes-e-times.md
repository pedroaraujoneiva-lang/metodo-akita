# AI-MEMORY 2.0 - o melhor sistema de memória para agentes e times

- **Fonte:** https://akitaonrails.com/2026/09/02/ai-memory-2-0-melhor-sistema-memoria-agentes-e-times/
- **Data:** 02/09/2026 · **Tipo:** post (lançamento de ferramenta + comparação)
- **Situação em 2026:** Atual · versão mais recente da ferramenta de memória dele no acervo (set/2026).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O ai-memory 2.0 traz formato aberto (OKF), embeddings locais por padrão, vários agentes simultâneos e times no mesmo servidor, com versionamento semântico, migração com backup verificado e desenho de "um binário, um writer" para evitar corrupção.

## Quando a LLM deve consultar este cartão
- Escolher sistema de memória para agentes (ai-memory, memória nativa do Claude Code, Mem0, Letta, Zep, basic-memory...).
- Projetar migração de formato de dados de usuários.
- Definir política de versionamento de um projeto.
- Projetar escrita concorrente segura num sistema pequeno.

## Regras práticas
1. Versionamento semântico de verdade: correção = patch, funcionalidade = minor, quebra de formato/contrato = major, sempre com aviso. Junte quebras num único major. [A]
2. Migração de dados do usuário: antes de mexer, faça backup compactado e verificado com data; se o backup falhar, aborte e não suba. Mostre uma vez onde está o backup e como voltar. "Nada de confia em mim." [A]
3. Guarde conhecimento em formato aberto e legível (Markdown com metadados padrão, OKF), sem passo de exportação que gere cópia divergente; o banco é índice derivado reconstruível. [A]
4. Prefira embeddings locais (sem chave, sem GPU, sem enviar dados): `all-MiniLM-L6-v2` via `candle` em Rust melhorou hit@5 de 0,617 para 0,779 no LongMemEval-S. [A]
5. Para escrita concorrente num sistema pequeno, passe todas as escritas por um único writer com fila e backpressure; versionar em vez de sobrescrever (a segunda escrita vira versão nova, a anterior continua acessível); regravar idêntico não cria versão. [A]
6. Identifique o projeto pelo nome do checkout, não pelo caminho absoluto, para o mesmo projeto em máquinas diferentes cair no mesmo lugar. [A]
7. Separe o compartilhado do pessoal: páginas são do time; handoff tem um dono só e não pode ser "roubado"; "no que estou trabalhando" é por pessoa e não vaza no briefing do time. [A]
8. Atribuição e auditoria (quem escreveu) em vez de permissão por página, para times pequenos. [A]
9. Seja honesto com termos ("tempo real" = leitura imediata no store central + briefing na abertura). [A]
10. Escolha dependências que não tragam classes de crash conhecidas (evitou runtime nativo que derrubava concorrentes). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| ai-memory 2.0 é a versão que recomenda "sem asterisco" para times | formato aberto, busca local, multiagente, multiusuário | set/2026 | Atual |
| Memória nativa do Claude Code é "funil" da categoria | presa a uma máquina e um agente, sem busca nem time | — | Opinião |
| Concorrentes: agentmemory (sidecar, dezenas de tools), basic-memory (captura manual), cognee (pesado), MemPalace (benchmark inflado, corrupção concorrente), Zep, Letta, Mem0 | pesquisa documentada no repo | 2026 | Conferir |
| "LLM e assinatura eu alugo; a memória fica comigo" | — | recorrente | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ai-memory 2.0 | Memória de agentes e times | Projetos com agentes; times | — | Binário único; container em homelab; SQLite | Atual |
| OKF (Open Knowledge Format, Google 2026) | Formato aberto de conhecimento | Portabilidade | — | — | Precisa conferir |
| `candle` + all-MiniLM-L6-v2 | Embeddings locais em Rust | Busca semântica privada | — | CPU | Atual |
| LongMemEval | Benchmark de memória | Medir recuperação | — | — | Atual |
| Proxy reverso + HTTPS | Expor o servidor ao time | Rede interna | — | — | Atual |

## Receitas e comandos
- `ai-memory export-okf` (empacota projeto validado); `embedding_provider = "none"` desliga embeddings locais. Ligações tipadas entre páginas (`causes`, `fixes`, `contradicts`) e consulta `as_of` (o que sabíamos numa data). [A]

## Como o Akita decidiria (heurísticas)
- Se o PM precisar de memória compartilhada entre pessoas e agentes, ele recomendaria um servidor self-hosted com Markdown aberto, não memória presa a um fornecedor. [A]
- Se uma mudança quebrar formato de dados de usuários, major version + migração com backup verificado. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** princípios de migração segura, writer único, formato aberto, semver.
- **Concordo em parte:** "o melhor sistema de memória" é avaliação do próprio autor; compare por necessidade. Para um PM solo, a memória nativa do harness + um AGENTS.md pode bastar no começo. [C]
- **Discordo / alternativa:** nada técnico. OKF e o cenário de concorrentes de 2026 precisam ser conferidos (posteriores ao meu conhecimento).

## Termos explicados para o PM
- **Semver (versionamento semântico):** número de versão MAIOR.MENOR.CORREÇÃO com significado definido.
- **Backpressure:** quando a fila enche, o sistema segura quem envia em vez de quebrar.
- **Embeddings / busca híbrida:** busca por significado combinada com busca por palavras.
- **hit@5:** porcentagem de vezes em que a resposta certa aparece entre os 5 primeiros resultados.
- **Homelab:** servidor caseiro.

## Ligações
- Cartões 2026-06-14, 2026-06-16, 2026-07-20.
