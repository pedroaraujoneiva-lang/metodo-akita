# A Resposta sobre Bun em Rust que Andrew Kelly deveria ter feito

- **Fonte:** https://akitaonrails.com/2026/07/09/resposta-sobre-bun-em-rust-que-andrew-kelly-deveria-ter-feito/
- **Data:** 09/07/2026 · **Tipo:** artigo técnico (análise de caso, com ajuda de LLMs como "árbitros")
- **Situação em 2026:** Atual (menos de 5 meses); o método de reescrita assistida por IA e a tese "linguagem não substitui arquitetura" são Atemporais.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
A reescrita do Bun de Zig para Rust foi uma aposta defensável — Rust compra garantias reais de ownership, ecossistema e feedback de compilador — mas não prova que Zig era inviável: muito do problema era arquitetura e processo, e o que mais vale estudar é o método de migração com agentes de IA.

## Quando a LLM deve consultar este cartão
- O PM pergunta "vale reescrever o sistema em outra linguagem?".
- Escolher entre Rust e Zig (ou C/C++) para software de sistemas.
- Planejar uma migração grande de código usando agentes de IA.
- Avaliar benchmarks "antes × depois" de uma reescrita.
- Explicar ao PM termos de memória: use-after-free, ownership, lifetime, FFI.

## Regras práticas
1. Separe apoio de prova: "eu faria parecido" é diferente de "era impossível continuar na linguagem antiga". Procure as causas: bug de linguagem, de arquitetura ou de ecossistema. [A]
2. Em projeto pequeno, disciplina basta; em centenas de milhares de linhas com callbacks, threads e FFI, disciplina vira custo recorrente, e garantias de compilador passam a valer muito. [A]
3. Toda fronteira FFI (chamada a C/C++) continua perigosa em qualquer linguagem: encapsule o `unsafe` atrás de APIs seguras e documente o contrato de posse. [A]
4. Arena resolve dados com tempo de vida claro (parser, AST, requisição); não resolve handles assíncronos, callbacks tardios e raízes de GC. "Arena é uma ferramenta boa. Não é religião." [A]
5. Não atribua ganho de desempenho só à linguagem: reescrita muda toolchain, LTO, linker, código morto e dívida técnica ao mesmo tempo. A causalidade é mista. [A]
6. Decida com o que a linguagem oferece hoje, não com o que promete (ex.: novo async/I/O do Zig ainda em transição). [A]
7. Reescrita com IA: monte loops verificáveis — documento de porte, piloto com poucos arquivos, implementador separado de revisores adversariais, erros de compilação como fila de trabalho, testes independentes da linguagem, CI multiplataforma como árbitro, comandos perigosos proibidos, worktrees separados. [A]
8. Considere conflitos de interesse de quem relata um caso (empregador que vende a ferramenta usada; criador da linguagem abandonada). [A]
9. Ecossistema (bibliotecas, contratação, ferramentas, IDE, documentação) é engenharia, não detalhe político. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| É a favor da reescrita do Bun em Rust | Contexto do Bun: runtime enorme, FFI, reentrância; execução séria | 2026 | Sim |
| Gosta muito de Zig; a escolha não "enterra" Zig | Zig tem `errdefer`, allocators de teste, `comptime` | 2026 | Sim |
| A resposta do criador do Zig foi decepcionante: ataque pessoal em vez de argumento técnico | Esperava análise de arquitetura | 2026 | Opinião |
| `Drop` do Rust é garantia de linguagem, não só açúcar sobre `defer` | Ownership, move, ordem de destruição | Atemporal | Sim |
| Borrow checker reduz muitas classes de erro, mas não entende o heap do motor JS nem regras de GC | Invariantes precisam ser modeladas | Atemporal | Sim |
| `comptime` é vantagem real do Zig | Bug de regressão no port de `Output.pretty`, corrigido com macro | 2026 | Sim |
| Miri e o ecossistema de crates são vantagens do Rust sem equivalente direto em Zig | Ferramentas e bibliotecas | 2026 | Sim |
| O processo do rewrite importa mais que a linguagem | Loops, revisão adversarial, CI | Atemporal | Sim |
| "Linguagem não substitui arquitetura" | Só muda quais erros ficam baratos de detectar | Atemporal | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Rust | Sistemas com garantias de memória | Base grande, muitos colaboradores ou agentes, muita FFI, longa manutenção | Quando o ganho não paga o custo de migração [D] | Linux, macOS, Windows | Atual |
| Zig | Sistemas com controle explícito, `comptime`, allocators | Projetos menores ou times disciplinados; APIs que se beneficiam de `comptime` [D] | Quando precisa de ecossistema grande ou async estável hoje [A/D] | Multiplataforma | Atual, ainda amadurecendo (pré-1.0) |
| Bun | Runtime JavaScript (alternativa ao Node) | — | — | Linux, macOS, Windows | Atual; agora em Rust |
| JavaScriptCore, libuv, uSockets, BoringSSL | Componentes C/C++ do runtime | — | — | — | Atuais |
| Miri | Detectar comportamento indefinido em Rust executado | Validar abstrações `unsafe` isoladas | Como prova formal ou substituto de teste | Rust nightly | Atual |
| DebugAllocator / `std.testing.allocator` (Zig) | Detectar leaks e double-free em testes | Sempre nos testes Zig | Como garantia estática | Zig | Atual |
| LTO, Identical Code Folding | Otimização no link | Builds de release | — | LLVM/lld | Atual |
| Claude Code e outros agentes | Executar reescrita em loops | Dentro de processo com revisão e testes | "Reescreva tudo" num prompt só | — | Atual |
| github-visualize (projeto do Akita) | Dashboard self-hosted de evolução de repositórios | — | — | Self-hosted | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "reescreve tudo em outra linguagem", ele perguntaria primeiro quais bugs são de linguagem e quais de arquitetura; a alternativa pode ser reestruturar na linguagem atual. [A]
- Se a reescrita for aprovada, ele exigiria piloto pequeno, testes independentes da linguagem, revisão adversarial e CI como árbitro. [A]
- Se o PM mostrar benchmark melhor depois da reescrita, ele aceitaria os números mas não a atribuição simples à linguagem. [A]
- Se o PM perguntar "Rust ou Zig?" para um projeto grande, com muita FFI e muitos contribuidores (ou agentes), ele tenderia a Rust; para APIs com metaprogramação em tempo de compilação, reconheceria a vantagem do Zig. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a separação entre causa de linguagem e de arquitetura; o alerta sobre causalidade de benchmarks; o foco no processo de engenharia com IA.
- **Concordo em parte:** "a resposta que Andrew deveria ter feito" foi escrita com ajuda de LLMs como árbitros; o texto é equilibrado, mas a autoridade técnica vem das fontes citadas, não dos modelos. [C]
- **Complemento:** compiladores com mensagens de erro ricas (Rust) dão aos agentes de IA um sinal de feedback mecânico; isso favorece linguagens estritas em projetos com muito código gerado. [D]
- **Complemento:** o próprio Akita aponta o viés institucional (Bun comprado pela Anthropic em dezembro de 2025, segundo o post). [A]

## Correções
| No original | Correto |
|---|---|
| Título: "Andrew Kelly" | Andrew **Kelley** (no corpo do texto está correto) |

## Termos explicados para o PM
- **Use-after-free / double-free / leak:** usar memória já liberada / liberar duas vezes / esquecer de liberar.
- **Ownership / lifetime:** quem é responsável por destruir um recurso / por quanto tempo uma referência vale.
- **FFI:** fronteira onde uma linguagem chama código C/C++ e perde parte das garantias.
- **Borrow checker:** parte do compilador Rust que impede empréstimos inválidos de memória.
- **`comptime`:** código Zig que roda na hora da compilação.
- **LTO:** otimização feita no link final, enxergando o programa inteiro.
- **Revisão adversarial:** outro agente (ou pessoa), com contexto separado, revisa procurando erros.

## Ligações
- Post oficial do Bun: https://bun.com/blog/bun-in-rust
- Resposta de Andrew Kelley: https://andrewkelley.me/post/my-thoughts-bun-rust-rewrite.html
- Akitando #42 (LLVM, Rust, Crystal): https://akitaonrails.com/2019/03/06/akitando-42-entendendo-apple-gpl-e-compiladores/
- Cartão do lote sobre arquitetura pesar mais que linguagem (post 424, Crystal/Ruby).
