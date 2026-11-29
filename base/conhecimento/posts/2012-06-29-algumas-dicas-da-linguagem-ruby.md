# Algumas Dicas da Linguagem Ruby

- **Fonte:** https://akitaonrails.com/2012/06/29/algumas-dicas-da-linguagem-ruby/
- **Data:** 29/06/2012 · **Tipo:** tutorial
- **Situação em 2026:** Atual · idiomas como atribuição múltipla, interpolação, `%w`, `if`/`case` como expressão, ranges, `reduce`, splat e `zip` continuam o Ruby idiomático (com alguns atalhos mais novos: `sum`, `to_h`).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Ruby permite escrever como Java, mas o idiomático é mais curto: trocar variáveis com `a, b = b, a`, interpolar strings, usar `if`/`case` como expressão, ranges e `reduce`, splat para desmontar arrays e `zip` para montar hashes, sem chegar a one-liners ilegíveis.

## Quando a LLM deve consultar este cartão
- Escrever ou revisar código Ruby para ficar idiomático.
- Ensinar Ruby a quem vem de outra linguagem.

## Regras práticas
1. Use interpolação (`"#{nome} #{sobrenome}"`) em vez de concatenar com `+`. [A]
2. Para strings com muitas aspas, use `%{...}` (ou heredoc) em vez de escapar. [A]
3. Separe milhares com `_` em números grandes (`10_000`). [A]
4. Quando um `if`/`case` só serve para atribuir uma variável, atribua o resultado da expressão inteira. [A]
5. Prefira `case` com ranges para faixas de valores; lembre que `when` usa `===` (e por isso aceita ranges, classes, regex e lambdas). [A]
6. Para somar/acumular, use `reduce(:+)` (hoje `sum`). [A, `sum` C]
7. Use splat: `ano, mes, dia, *resto = partes`; `metodo(*args)`; `Array(x)`/`[*x]` para garantir array. [A]
8. Monte hash de dois arrays com `chaves.zip(valores).to_h`. [A, `to_h` C]
9. Evite os truques "estilo Perl" que ficam ilegíveis. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Código que parece Java/Python funciona mas não é "rubismo" | Ruby oferece formas mais expressivas | 2012 | Sim |
| Evitou one-liners cabeludos | Legibilidade | 2012 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby 1.9 (sintaxe `chave: valor`) | Hash moderno | Sempre | — | Qualquer | Atual |
| Range, Enumerable, splat | Coleções | Sempre | — | Qualquer | Atual |

## Receitas e comandos
```ruby
nome, sobrenome = sobrenome, nome
imposto = case dinheiro
          when 0..500 then 1
          when 500..10_000 then 10
          else 100
          end
(5..100).sum                          # 5040
ano, mes, dia, *resto = "2012 Agosto 26 Hello World".split
%i[a b].zip(["x", "y"]).to_h          # {a: "x", b: "y"}
9773914651.to_s(36)                   # "4hn4wt7"; volta com "4hn4wt7".to_i(36)
```

## Como o Akita decidiria (heurísticas)
- Viu variável temporária só para trocar valores, ou laço manual para montar hash? Reescreva com o idioma. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** idiomas listados.
- **Concordo em parte:** `[*args]` funciona, mas `Array(args)` é mais legível; `reduce(0) { |t, i| t += i }` tem `+=` desnecessário (basta `t + i`). [C]
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| Exemplo de troca: variáveis com valores invertidos ("sobrenome = Fabio") | Didático, mas confuso; o efeito final está certo [C] |
| `nome, sobenome = ...` | `sobrenome` [C] |
| Exemplo do HTML com aspas escapadas está corrompido na conversão | Ver post original [C] |
| `when (0..500)` e `when (500..10_000)` se sobrepõem em 500 | Use `0...500` ou `501..` para não sobrepor [C] |
| `multiplo_de(10)-=(10) multiplo_de(10) = 10` | Era `multiplo_de(10) === 10` (perdido na conversão) [C] |
| `id, method, action, length, size = "search", "get", 140, 28` (4 valores para 5 variáveis) | faltou um valor [C] |

## Termos explicados para o PM
- **Splat (`*`):** "espalha" um array em vários valores, ou junta vários valores num array.
- **Range:** intervalo, como `1..10`.
- **Idiomático:** do jeito que a comunidade da linguagem costuma escrever.

## Ligações
- "Micro-Tutorial de Ruby - Parte II" (mesmo lote).
