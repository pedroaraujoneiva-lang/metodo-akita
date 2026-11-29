# Swift para Rubistas, Funções e Closures

- **Fonte:** https://akitaonrails.com/2014/06/07/swift-para-rubistas-funcoes-e-closures/
- **Data:** 07/06/2014 · **Tipo:** tutorial
- **Situação em 2026:** Datado · a sintaxe do Swift 1.0 mudou (rótulos de argumentos, `var` em parâmetros removido), mas a comparação funções × blocos/lambdas e o ganho de legibilidade sobre blocos de Objective-C continuam corretos.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Swift trata funções como valores (passa, retorna, aninha) e tem closures com sintaxe mais limpa que os blocos de Objective-C; em Ruby métodos não são valores diretos, então o equivalente é usar lambdas/blocos (ou `send` com o nome do método).

## Quando a LLM deve consultar este cartão
- Explicar funções de alta ordem entre linguagens.
- Passar "comportamento" como parâmetro em Ruby.

## Regras práticas
1. Em Ruby, para passar comportamento, use lambda/bloco, não o nome do método; `soma` sem parênteses executa o método. [A] (`method(:soma)` também cria objeto chamável [C])
2. `bloco.(args)` é atalho para `bloco.call(args)`. [A]
3. Use `&bloco` para receber o bloco explicitamente; `yield` para o caso simples. [A]
4. `{}` para uma linha, `do...end` para várias. [A]
5. Callback em C (ponteiro de função) não é closure: não captura o estado ao redor. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Blocos em Objective-C eram "verborrágicos" | Excesso de delimitadores | 2014 | Sim |
| Swift viabiliza DSLs, embora mais verboso que Ruby | Parênteses e tipos obrigatórios | 2014 | Swift 5.4+ tem result builders (DSL tipo SwiftUI) [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Swift closures | Funções anônimas | Apps Apple | — | macOS/Xcode | Atual (sintaxe mudou) [C] |
| Objective-C blocks | Closures em ObjC | Legado | Novos projetos | Apple | Legado |
| Ruby lambda, `send`, Builder | Comparação | — | — | Qualquer | Atual |

## Receitas e comandos
```ruby
soma = ->(x, y) { x + y }
def calculadora(calc, a, b) = puts(calc.(a, b))
calculadora(soma, 10, 20)            # 30
calculadora(method(:puts).to_proc.curry, 1, 2) rescue nil  # method() gera objeto chamável [C]
```

## Como o Akita decidiria (heurísticas)
- Precisa de estratégia intercambiável (soma, multiplicação)? Passe lambdas, não use `if` gigante. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** comparação conceitual.
- **Concordo em parte:** "em Ruby não temos a mesma funcionalidade" — `method(:soma)` resolve sem `send`. [C]
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "Confinuando" | Continuando [C] |
| "executamos o método frase" | método `numero` [C] |

## Termos explicados para o PM
- **Callback:** função entregue para ser chamada depois.
- **Função de alta ordem:** função que recebe ou devolve outra função.

## Ligações
- "Swift para Rubistas, Rápida Introdução", "Anatomia de Ruby Blocks/Closures" (mesmo lote).
