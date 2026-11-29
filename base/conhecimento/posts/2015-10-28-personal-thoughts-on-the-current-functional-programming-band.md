# Personal Thoughts on the Current Functional Programming Bandwagon

- **Fonte:** https://akitaonrails.com/2015/10/28/personal-thoughts-on-the-current-functional-programming-bandwagon/
- **Data:** 28/10/2015 · **Tipo:** ensaio (em inglês)
- **Situação em 2026:** Atemporal · a tese (programação funcional é um paradigma útil, não religião; linguagens híbridas dominam) se confirmou: Rust, Swift, Kotlin e TypeScript são multiparadigma; Ruby 3 ganhou `&.` e pattern matching (as strings imutáveis por padrão ainda estão em transição [C]).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Escolher linguagem por identidade de grupo e justificar com "recursos" é falácia; funcional é um bom paradigma (imutabilidade, funções de alta ordem, pattern matching, Option/Maybe), mas não o fim da história; o futuro é de linguagens híbridas, e a aposta pessoal do Akita é Elixir.

## Quando a LLM deve consultar este cartão
- **Escolher linguagem** ou paradigma para um projeto; resistir a modismos.
- Explicar ao PM conceitos funcionais (imutabilidade, Option, pattern matching).
- Tratamento de erros (Option/Result × exceções × null).

## Regras práticas
1. Desconfie de posts que "provam" que uma linguagem é a melhor: são enviesados; nenhuma lógica elege um vencedor universal. [A]
2. Não faça de um paradigma um culto; a maioria das linguagens é multiparadigma. [A]
3. Use técnicas funcionais onde ajudam: transformar grandes volumes de dados em pipelines sem estado compartilhado, paralelismo. [A]
4. Estado mutável compartilhado dificulta paralelismo; prefira imutabilidade quando houver concorrência. [A]
5. Para erros e ausência de valor, tipos Option/Maybe (Rust, Swift, Java `Optional`) são melhores que códigos de erro, exceções ou null. [A]
6. Sistemas grandes e duradouros foram feitos sem recursos funcionais (C, C++, COBOL, Ada): funcional é ótimo, não obrigatório. [A]
7. Aprenda os conceitos funcionais a fundo, integrando com o resto da ciência da computação. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Git e Linux são bons em parte por serem em C | Defende Linus | 2015 | Opinião (Linux hoje aceita Rust) [C] |
| Haskell é acadêmico, não para ser mainstream | "Avoid success at all costs" | 2015 | Sim |
| Elixir é sua aposta pessoal: "um Ruby do mundo funcional" | Erlang testado em batalha | 2015 | Elixir é sólido, mas nicho [C] |
| Clojure: integração com Java é força e fraqueza | — | 2015 | Clojure ficou nicho [C] |
| Go, Swift e Rust são exemplos de híbridas que vão liderar | Evitam pureza | 2015 | Sim, se confirmou [C] |
| Option é o melhor jeito de lidar com erros, superior a exceções | — | 2015 | Muito aceito (Rust `Result`), mas exceções seguem comuns [C] |
| Ruby 3 deve ter operador opcional e strings imutáveis | Propostas da época | 2015 | `&.` veio no Ruby 2.3; strings imutáveis por padrão ainda em transição [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Haskell | Funcional puro | Estudo, pesquisa | Produto que precisa contratar fácil [D] | Qualquer | Nicho |
| Clojure | Lisp na JVM | Times JVM que querem FP | — | JVM | Nicho |
| Elixir/Erlang | Concorrência com atores | Sistemas concorrentes e resilientes | — | BEAM | Ativos |
| Scala/Akka | Atores na JVM | — | — | JVM | Em declínio [C] |
| Go | Goroutines e channels | Serviços concorrentes, infra | — | Qualquer | Ativo |
| Rust | Option/Result, pattern matching | Sistemas | — | Qualquer | Ativo, crescendo [C] |
| Swift, Java 8+, C#, JavaScript, Ruby | Linguagens com recursos funcionais | — | — | — | Ativas |

## Como o Akita decidiria (heurísticas)
- PM quer reescrever "porque funcional é melhor": exigir ganho concreto. [A/D]
- Problema de transformação de dados em paralelo: estilo funcional/imutável. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** anti-culto e previsão de híbridas.
- **Concordo em parte:** "C mantém programadores ruins longe" é provocação; segurança de memória levou o próprio Linux a aceitar Rust.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| Lema do Haskell "Avoid success at any costs" | Frase original: "avoid success at all costs" [C] |
| "funcional", "intricasies" | functional, intricacies [C] |

## Termos explicados para o PM
- **Paradigma:** estilo de programar.
- **Imutabilidade:** valores que não mudam depois de criados.
- **Option/Maybe:** tipo que é "tem valor" ou "não tem", obrigando a tratar os dois casos.
- **Pattern matching:** escolher o que fazer comparando a forma dos dados.
- **Mônada:** padrão funcional para encadear passos de um cálculo (ex.: Promises em JS).

## Ligações
- "[Primeiros Passos] Elixir 1.0 + Phoenix", "Ping Pong de Erlang em Clojure e Elixir", "Flertando com Crystal" (mesmo lote).
