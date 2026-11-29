# Existem Linguagens Melhores pra programar com LLMs?

- **Fonte:** https://akitaonrails.com/2026/10/11/existem-linguagens-melhores-pra-programar-com-llms/
- **Data:** 11/10/2026 · **Tipo:** benchmark + ensaio
- **Situação em 2026:** Atual · é a resposta medida dele (out/2026) para "qual linguagem usar com IA", com o mapa de ferramentas por tipo de projeto.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Em 112 tentativas (7 linguagens × 4 modelos), nenhum ranking de linguagem se sustentou: modelos de fronteira acertaram 53 de 53 em qualquer linguagem, Ruby conciso custou tantos tokens quanto Rust, tipagem forte não poupou reparo, e o que mudou o resultado foi ter testes; escolha a ferramenta pelo problema e faça engenharia de verdade.

## Quando a LLM deve consultar este cartão
- Escolher linguagem/stack para um projeto novo do PM.
- PM pergunta se deve usar Rust/TypeScript/Python "porque é melhor para IA".
- Discussões de throughput/escala (filas, backend de alto volume).
- Decidir quanto investir em testes.

## Regras práticas
1. Mapa de ferramentas dele (com IA): sistema baixo nível (drivers, daemons, FS) → Rust (C++ só estendendo legado); desktop só Windows → C#; Apple → Swift; multiplataforma → Rust/Tauri, Qt/C++, Flutter, Electron; sites simples → Node/TypeScript/Bun/Deno; backend altamente escalável → Elixir, partes em Rust/Go; CLI → Rust; web app novo → Ruby on Rails; padrão geral → Rust, salvo caso de borda. [A]
2. Infra em volta: SQLite por padrão; Postgres + pgBouncer quando precisa; Redis para cache/chave-valor; RabbitMQ ou NATS para filas; Kubernetes quando a escala pede. [A]
3. Pressão sob carga (backpressure) é problema resolvido: não reinvente; filas de alto volume → Elixir/OTP ou RabbitMQ. [A]
4. A stack evolui com o uso: comece com o framework mais completo (Rails) e troque partes quando o uso pedir; a arquitetura final nunca é a do primeiro commit. [A]
5. Forneça testes ao agente: com suíte pública, modelos mais fracos subiram de 16 para 24 acertos (Kimi: 14 de 14). [A]
6. Disciplina de teste vence linguagem e compilador: suíte cresce com o código; todo bug de usuário vira teste de regressão antes da correção; nunca repita o mesmo erro. QA virou a habilidade mais valiosa. [A]
7. Erros que sobram são de invariante de domínio, que nenhum compilador pega; não confie em tipagem para entender o problema. [A]
8. Token baixo pode ser desistência precoce (células mais baratas do GLM eram falhas). [A]
9. Não compare uma conversão com N rodadas de ajuste contra outra com uma; nenhum software real sai com meia dúzia de prompts. [A]
10. Diferença de linguagem que apareceu de verdade: memória (Rust 16 MiB vs BEAM 135 MiB num worker de fila). [A]
11. Se a discordância importa para seu projeto, pare de argumentar e rode seu próprio benchmark. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Thread do DHH sobre Campfire é rage bait | conversão única mede o modelo, não a linguagem; Rust teve mais iterações | out/2026 | Sim |
| "Linguagem concisa gasta menos tokens" é superstição | Ruby ~380 linhas custou ≈ Rust ~650; no Opus Ruby foi o mais caro | — | Sim (nesta tarefa) |
| "Tipagem forte poupa reparo" é superstição | zero ciclos de reparo de compilação auditados | — | Sim (nesta tarefa) |
| Sob carga, as 4 stacks empataram em vazão | gargalo era o coletor compartilhado; "todas acima do que o teste mediu" | protocolo forte não executado | Parcial (ele admite) |
| Em 30+ projetos em várias stacks não sentiu diferença relevante | erros viraram regras/skills, nunca troca de linguagem | — | Experiência dele |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby on Rails | Web app completo | Web app novo | Fila de altíssimo volume | — | Atual |
| Rust (Tokio, Lapin) | Sistemas, CLI, padrão geral | Densidade de memória, baixo nível | — | — | Atual |
| Elixir (OTP, Broadway) | Backend escalável, filas | Alta concorrência | — | — | Atual |
| RabbitMQ / NATS | Filas | Alto volume, backpressure | — | — | Atual |
| SQLite / Postgres + pgBouncer / Redis | Dados | Padrão / escala / cache | — | — | Atual |
| TypeScript, Python, C#, Kotlin, Haskell | Outras linguagens testadas | Conforme ecossistema | — | — | Atual |
| vibe-coding-benchmarks | Benchmark reproduzível | Rodar o seu | — | GitHub | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser um web app com cadastro, telas e banco, Rails (com SQLite no começo). [A]
- Se o PM perguntar "qual linguagem a IA programa melhor?", a resposta é: a que serve ao problema; invista em testes. [A]
- Se aparecer necessidade de fila pesada, tire do Rails para RabbitMQ/Elixir. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** testes > linguagem; ferramenta pelo problema.
- **Concordo em parte:** "padrão geral, Rust" é preferência pessoal dele; para um PM iniciante que precisa ler o código, uma linguagem mais legível (Python, Ruby, TypeScript) pode ter valor didático e de ecossistema. [C]
- **Discordo / alternativa:** nada. Uma tarefa só, duas repetições: amostra pequena (ele avisa).

## Termos explicados para o PM
- **Backpressure:** quando o consumidor não dá conta, o sistema desacelera o produtor em vez de quebrar.
- **Throughput / vazão:** quantas tarefas por segundo o sistema processa.
- **Invariante:** regra do domínio que precisa valer sempre (ex.: saldo nunca negativo).
- **Ledger:** livro-razão, registro contábil de lançamentos.
- **BEAM:** máquina virtual do Erlang/Elixir.

## Ligações
- Repositório: https://github.com/akitaonrails/vibe-coding-benchmarks
- Clean Code para agentes: https://akitaonrails.com/2026/04/20/clean-code-para-agentes-de-ia/
- Cartões 2026-09-19 (Bend 2), 2026-09-22 (deploy), 2026-06-14 (arquitetura emergente).
