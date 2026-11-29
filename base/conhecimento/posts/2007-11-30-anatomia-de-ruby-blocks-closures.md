# Anatomia de Ruby Blocks/Closures

- **Fonte:** https://akitaonrails.com/2007/11/30/anatomia-de-ruby-blocks-closures/ (tradução do artigo no RubyLearning)
- **Data:** 30/11/2007 · **Tipo:** tutorial
- **Situação em 2026:** Atemporal · o funcionamento de blocos, `yield`, `&` e closures é o mesmo no Ruby 3; só a nota sobre `proc` e a diferença lambda × Proc precisam de correção.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Blocos são trechos de código passados a métodos (via `yield` ou `&bloco`) que capturam o contexto onde foram criados; servem para iterar e para encapsular padrões como "abrir, executar, sempre fechar".

## Quando a LLM deve consultar este cartão
- Escrever métodos Ruby que recebem bloco (iteradores, transações, abrir/fechar recursos).
- Depurar ambiguidade de bloco com parâmetros sem parênteses.

## Regras práticas
1. Para iterar, prefira métodos com bloco (`each`, `map`, `select`, `reverse_each`) a `for`/`while`. [A]
2. Para recursos que precisam ser liberados (arquivo, conexão, transação), ofereça método que recebe bloco e garante a limpeza com `ensure` (como `File.open`). [A]
3. Use `{ }` para blocos de uma linha e `do...end` para várias linhas. [A]
4. Se o método recebe argumentos e bloco, use parênteses nos argumentos para evitar que o bloco vá para o argumento errado. [A]
5. Teste `block_given?` antes de `yield` quando o bloco for opcional. [A]
6. Defina variáveis externas usadas pelo bloco perto dele, para deixar a dependência visível. [A]
7. Use `&` para transformar bloco em Proc (no parâmetro) e Proc em bloco (na chamada). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Blocos escondem detalhes de implementação | Cliente foca na regra de negócio | 2007 | Sim |
| Iteradores não ficam presos a uma interface fixa (como Iterator do Java) | Basta criar métodos com `yield` | 2007 | Sim |
| Classes abertas permitem adicionar métodos a Array | Exemplo didático | 2007 | Use com cuidado; prefira refinements ou métodos próprios [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby blocks, Proc, lambda | Closures | Iteração, callbacks, padrões | — | Qualquer | Atual |
| JavaScript (funções anônimas), C# delegates, Java inner classes | Comparação | — | — | — | Todas ganharam lambdas [C] |
| Prototype (JS) | Exemplo de `each` em JS | — | Sempre | Navegador | Obsoleto [C] |

## Receitas e comandos
```ruby
def com_log
  yield if block_given?
rescue => e
  logger.error e
ensure
  # sempre executa (fechar conexão/arquivo)
end

saudacao = ->(prefixo) { ->(nome) { "#{prefixo}, #{nome}!" } }  # closure [C sintaxe moderna]
```

## Como o Akita decidiria (heurísticas)
- Código repetido de "preparar → fazer algo → limpar" vira método com bloco. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** tudo o que é essencial.
- **Concordo em parte:** tratar lambda e Proc.new como "a mesma coisa" simplifica demais: lambda checa número de argumentos e `return` sai só do lambda; Proc é flexível nos argumentos e `return` sai do método que o envolve. [C]
- **Discordo / alternativa:** abrir a classe `Array` para adicionar método é monkey patching; em projeto real, evite. [C]

## Correções
| No original | Correto |
|---|---|
| "proc é sinônimo de lambda e vai ficar obsoleto" | No Ruby 1.9+, `proc` virou sinônimo de `Proc.new` e não ficou obsoleto [C] |
| Vários trechos de código truncados na conversão do post (ex.: `[1,2,3,4].each`, `reverse_each`, `Test.new.say(c)` virou `say©`) | Ver o artigo original no RubyLearning [C] |
| Exemplo `{ |i| puts t }` | `puts i` [C] |

## Termos explicados para o PM
- **Closure:** função que carrega as variáveis do lugar onde nasceu.
- **`yield`:** "chame aqui o bloco que me passaram".
- **`ensure`:** trecho que roda sempre, com ou sem erro.

## Ligações
- "Entrevista com Yukihiro Matsumoto: parte III" (mesmo lote); "Ruby Symbols".
