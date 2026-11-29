# Swift para Rubistas, Rápida Introdução

- **Fonte:** https://akitaonrails.com/2014/06/03/swift-para-rubistas-rapida-introducao/
- **Data:** 03/06/2014 · **Tipo:** tutorial
- **Situação em 2026:** Datado · os exemplos são do Swift 1.0 (`println`, `countElements`, `0..self`), que mudou muito até o Swift 6; a comparação de conceitos com Ruby (ranges, `switch` com intervalos, opcionais × `try`, extensions × classes abertas, tuplas) continua útil.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Swift, lançado pela Apple em 2014 para substituir o Objective-C, é uma linguagem compilada (LLVM), tipada e minimalista que, pela herança comum do Smalltalk, tem conceitos parecidos com Ruby; o difícil não é a sintaxe, e sim aprender as APIs Cocoa.

## Quando a LLM deve consultar este cartão
- PM quer app nativo para iPhone/Mac.
- Explicar Swift a quem conhece Ruby.

## Regras práticas
1. Para apps nativos iOS/macOS, a linguagem padrão é Swift (substituiu Objective-C); o grosso do aprendizado são os frameworks da Apple. [A]
2. Ranges têm notação oposta: em Ruby `..` inclui o fim e `...` exclui; no Swift 1.0 era o contrário. [A] (no Swift atual: `...` inclui, `..<` exclui [C])
3. Opcionais (`?`) do Swift equivalem, na prática, ao `try` do Active Support (ou `&.` do Ruby 2.3+). [A, `&.` C]
4. Swift exige tipos e `return` explícitos; Ruby infere o retorno pela última expressão. [A]
5. Extensions do Swift permitem estender classes existentes, como classes abertas em Ruby. [A]
6. Concorrência em Swift vem dos frameworks (Grand Central Dispatch), não da linguagem. [A] (Swift 5.5+ ganhou async/await e actors [C])

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Swift é "Objective-C melhorado", sintaxe bem mais atraente | Menos verboso, sem headers | 2014 | Sim |
| A sintaxe é trivial; o desafio são as APIs Cocoa | Clone de Flappy Bird saiu em 1 dia | 2014 | Sim |
| Documentação da Apple é muito bem feita | — | 2014 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Swift | Apps nativos Apple | iOS/macOS nativo | Web/backend comum [D] | macOS + Xcode para desenvolver | Ativo (Swift 6) [C] |
| Objective-C | Linguagem antiga da Apple | Legado | Projetos novos | macOS | Legado [C] |
| LLVM | Compilador | — | — | — | Ativo |
| SpriteKit, GCD | Jogos 2D, filas | Apps Apple | — | Apple | Ativos |

## Como o Akita decidiria (heurísticas)
- App só para iPhone/Mac com acesso profundo ao sistema: Swift nativo. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** Swift como padrão Apple; APIs são o custo real.
- **Concordo em parte:** para apps que precisam rodar em iOS e Android, frameworks multiplataforma (React Native, Flutter) ou PWA podem ser mais econômicos. [C]
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| Ruby `if actual_number = possible_number && possible_number.to_i` | `to_i` nunca retorna nil ("abc".to_i é 0); o equivalente correto é `Integer(s, exception: false)` [C] |
| "não tempos tipos" | temos [C] |

## Termos explicados para o PM
- **Opcional:** variável que pode ter valor ou estar vazia (nil), e a linguagem obriga a tratar isso.
- **LLVM:** infraestrutura de compiladores usada por Swift, Rust, Clang.

## Ligações
- "Swift para Rubistas, Funções e Closures" (mesmo lote).
