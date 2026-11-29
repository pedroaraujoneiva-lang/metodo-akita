# [Akitando] #117 - Linguagem Compilada vs Interpretada | Qual é melhor?

- **Fonte:** https://akitaonrails.com/2022/04/15/akitando-117-linguagem-compilada-vs-interpretada-qual-e-melhor/ · vídeo https://www.youtube.com/watch?v=SNyh-cubxaU
- **Data:** 15/04/2022 · **Tipo:** transcrição Akitando #117
- **Situação em 2026:** Atemporal · Lexer, parser, AST, IR, otimização, linker, AOT x JIT e máquinas virtuais continuam sendo como linguagens funcionam; só os nomes de alguns motores mudaram.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
"Compilada x interpretada" é uma falsa dicotomia: toda linguagem passa por lexer, parser e AST e acaba virando código de máquina, seja antes (AOT, como C/Rust) ou durante a execução (JIT, como Java, JavaScript, Erlang); a diferença real é estático x dinâmico e o que se troca entre velocidade, memória e flexibilidade — e código é escrito para pessoas, não para o computador.

## Quando a LLM deve consultar este cartão
- PM pergunta "qual linguagem é mais rápida?" ou propõe trocar de linguagem por desempenho.
- Escolher linguagem/plataforma para um projeto.
- Explicar por que servidor Java/JVM "esquenta" (warm-up) e consome memória.
- Configurar linters e ferramentas de análise estática.
- Projetos que leem formatos de texto (JSON, YAML, mini-linguagens, fórmulas) e precisam de parser.
- Justificar código limpo e legível em vez de "otimizado".

## Regras práticas
1. Não escolha linguagem por "ser compilada" ou "ser interpretada"; avalie o problema, o ecossistema e o que se troca (velocidade, memória, flexibilidade, produtividade). [A]
2. Escreva código para pessoas: nomes claros, intenção explícita, constantes nomeadas. O compilador já reescreve tudo para a máquina (ex.: `1 + 2 * 3` vira `7`). Boas práticas economizam hora de programador, que hoje custa mais que hardware. [A]
3. Não escreva Assembly à mão achando que será mais rápido; compiladores modernos fazem melhor, salvo raríssimas exceções. [A]
4. O compilador não salva arquitetura ruim: `SELECT *` numa tabela gigante para pegar uma linha continua lento. [A]
5. Antes de criar algo, procure: constantes e funções triviais já existem (ex.: `Math.PI`). [A]
6. Use linters/análise estática: eles trabalham sobre a AST e apontam bugs prováveis. [A]
7. Para ler formato estruturado (JSON, YAML, fórmulas), use parser pronto ou gerador de parser (ANTLR); `split` de string só serve para o caso mais trivial e quebra com precedência, aninhamento e variáveis. [A]
8. Em JVM (e similares com JIT), meça desempenho depois do aquecimento, não nos primeiros segundos. [A base · D regra]
9. Criar linguagem nova? Faça só o front-end e gere IR do LLVM (como Rust, Julia, Crystal). [A]
10. Docker não é máquina virtual. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Java é compilada e interpretada ao mesmo tempo | Compila para bytecode da JVM, que interpreta/JIT | Atemporal | Sim |
| Toda VM de linguagem é um interpretador; interpretador é caso especial de VM | Traduz instruções de uma máquina para outra | Atemporal | Sim, como modelo mental |
| Diferença real é estático x dinâmico | Dinâmico mantém a AST/bytecode modificável em execução | Atemporal | Sim |
| JIT aproxima Java/JS de C em trechos quentes | HotSpot, TurboFan | 2022 | Sim |
| Força da Apple no M1 vem de anos investindo em LLVM | Back-end novo basta para nova CPU | 2022 | Em parte (ver correções) |
| Web fez sucesso por ser aberta e dinâmica | Dá para inspecionar e mudar a página em tempo real | 2022 | Sim |
| Erlang/Elixir é interpretada e escala muito (WhatsApp) | VM BEAM com JIT | 2022 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `cc`/GCC, clang/LLVM, `ld` | Compilar e linkar C/C++ (AOT) | Sistemas, desempenho máximo | App de negócio comum | Linux/macOS/WSL | Atuais |
| `javac`, `java`, `javap`, HotSpot | Compilar/rodar/desmontar Java (JIT) | Backends corporativos | — | JVM | Atuais (GraalVM permite AOT) [C] |
| V8 (Ignition + TurboFan) | Motor JavaScript | Navegador, Node.js | — | Chromium/Node | Atual (novos estágios Sparkplug/Maglev) [C] |
| CPython (`.pyc`) | Interpretador Python | Cola, scripts, dados | Laços pesados em Python puro | Qualquer | Atual (3.13 tem JIT experimental e modo sem GIL) [C] |
| flex/lex, bison/yacc, ANTLR | Lexer e geradores de parser | Criar linguagem/formato | Formatos que já têm parser pronto | Qualquer | Atuais |
| BNF (Backus-Naur Form) | Descrever gramáticas | — | — | — | Atemporal |
| LLVM IR, GCC RTL, .NET IL, SPIR-V | Representações intermediárias | — | — | — | Atuais |
| Erlang/Elixir (BEAM) | Sistemas concorrentes | Mensageria, tempo real | — | — | Atuais |
| HipHop / HHVM | PHP do Facebook | — | — | — | HHVM hoje roda só Hack, não PHP [C] |
| ESLint/linters | Análise estática | Sempre | — | — | Atuais |

## Receitas e comandos
```bash
javac Calc2.java && javap -c Calc2   # mostra bipush 7: o compilador pré-calculou 1+2*3
objdump -d hello                     # ver o call para puts/printf no binário C
python -m compileall .               # gera .pyc (bytecode da VM do Python)
```
Exemplo dele de "linguagem mais estúpida do mundo": `1 add 2` lido com `split(' ')` e `switch` em Node. Serve para mostrar o limite: precedência (`1 + 2 * 3`) exige gramática e árvore. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM propuser reescrever em linguagem "compilada" para ganhar velocidade, ele pediria medição e lembraria que JIT e arquitetura pesam mais. [A/D]
- Se houver código "esperto" e ilegível para ganhar microssegundos, ele preferiria a versão clara. [A]
- Se o projeto precisar interpretar fórmulas ou regras configuráveis (ex.: cálculo de reajuste de contrato), ele usaria parser/gramática de verdade ou biblioteca pronta, não `split`. [A base · D aplicação]
- Se o PM perguntar por que o servidor Java fica rápido só depois de um tempo, ele explicaria o JIT e o warm-up. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a desmistificação; código para pessoas; usar ferramentas prontas.
- **Corrijo:** linguagens de programação não são "linguagens regulares" (definíveis por regex); elas são, em geral, livres de contexto. Só os tokens (lexemas) são regulares. O próprio cartão #86 lembra que regex não lida com aninhamento. [C]
- **Complemento:** em 2026 há AOT também para linguagens "de VM" (GraalVM Native Image, .NET NativeAOT), útil para inicialização rápida em serverless. [C]

## Correções
| No original | Correto |
|---|---|
| Linguagens de programação são "linguagens regulares" | Gramáticas de linguagens de programação são livres de contexto; regulares são só os tokens |
| "Universidade de Cambridge em Londres" | Cambridge fica em Cambridge, não em Londres |
| Interpretador do V8 "Igniter" | Ignition |
| Apple migrou de PowerPC para Intel graças ao LLVM | Em 2006 a transição usou principalmente GCC; o LLVM ganhou peso na Apple depois (clang a partir de ~2009); para o M1 o LLVM foi central |
| JIT "cacheia o valor final" de uma função chamada com o mesmo argumento | O JIT faz inlining e dobra constantes; não memoriza resultados de chamadas em geral |
| HHVM compatível com PHP 7 | Desde 2019 (HHVM 4) suporta só Hack |
| `printf` com "parâmetro opcional nulo" vira `puts` | O GCC troca `printf("texto\n")` sem formatação por `puts` como otimização |

## Termos explicados para o PM
- **Compilar (AOT):** traduzir todo o programa para código de máquina antes de rodar.
- **Interpretar / JIT:** traduzir enquanto roda; o JIT compila os trechos mais usados durante a execução.
- **Lexer / parser / AST:** separar o texto em "palavras" (tokens), checar a gramática e montar uma árvore do programa.
- **Bytecode / máquina virtual:** instruções para um computador imaginário (JVM, V8) que um programa real executa.
- **IR (representação intermediária):** "idioma neutro" onde o compilador otimiza antes de gerar código para cada CPU.
- **Linker:** junta os pedaços compilados e resolve os endereços entre eles.
- **Estático x dinâmico:** programa fixo depois de compilado x programa que pode ser alterado enquanto roda.
- **Linter:** ferramenta que lê o código e aponta erros prováveis e más práticas.
- **Warm-up:** período inicial em que um programa com JIT ainda está otimizando.

## Ligações
- Akitando #91 (ELF, binário x texto, shebang): https://akitaonrails.com/2021/01/20/akitando-91-qual-a-real-diferenca-entre-arquivos-binario-e-texto/
- Akitando #93 (stack, linguagens "cola"): https://akitaonrails.com/2021/03/06/akitando-93-hello-world-como-voce-nunca-viu-entendendo-c/
- Akitando #95 (árvores, AST): https://akitaonrails.com/2021/04/06/akitando-95-arvores-o-comeco-de-tudo/
- Akitando #86 (Turing completo, regex): https://akitaonrails.com/2020/10/23/akitando-86-o-computador-de-turing-e-von-neumann-por-que-calculadoras-nao-sao-computadores/
- Akitando #87 (emuladores, Rosetta): https://akitaonrails.com/2020/11/27/akitando-87-turing-complete-emuladores-e-o-chip-arm-m1/
