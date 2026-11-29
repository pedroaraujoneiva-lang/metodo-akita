# Micro-Tutorial de Ruby - Parte II

- **Fonte:** https://akitaonrails.com/2008/11/10/micro-tutorial-de-ruby-parte-ii/
- **Data:** 10/11/2008 · **Tipo:** tutorial
- **Situação em 2026:** Atual · mensagens/`send`, `method_missing`, blocos, lambdas, `map/select/inject`, arrays e hashes funcionam igual no Ruby 3; algumas observações envelheceram (hash agora preserva ordem; `Fixnum` virou `Integer`).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Em Ruby você envia mensagens a objetos (`send`), pode responder a mensagens inexistentes (`method_missing`, como no XML Builder), passa código como objeto (blocos, lambdas) para encapsular padrões e pensa em coleções como "o que filtrar/transformar" em vez de "como iterar".

## Quando a LLM deve consultar este cartão
- Escrever código Ruby idiomático com coleções.
- Implementar padrões (Command, abrir/fechar recurso) com blocos.
- Avaliar uso de `method_missing`/`send` em código de aplicação.

## Regras práticas
1. Pense em coleções declarativamente: `map` para transformar, `select` para filtrar, `inject`/`reduce`/`sum` para acumular; evite `each` com acumulador externo. [A] (`sum` existe desde Ruby 2.4 [C])
2. Para padrões como Command, passe um bloco em vez de criar interface + classe anônima. [A]
3. Para recursos que precisam ser fechados (arquivos), use a forma com bloco (`File.open(...) do |f| ... end`) que fecha sozinha. [A]
4. `private` em Ruby é aviso, não cadeado: `send` contorna. Use `send` em métodos privados só conscientemente. [A] (prefira `public_send` quando não quer furar a privacidade [C])
5. `method_missing` permite DSLs elegantes (Builder), mas sempre implemente também `respond_to_missing?` e não use para lógica comum. [A base · C ressalva]
6. Métodos com `!` são destrutivos (alteram o objeto); sem `!` devolvem cópia (`merge` × `merge!`). [A]
7. Use `{}` para blocos de uma linha e `do...end` para várias. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Enviamos mensagens", não "chamamos métodos" | Visão Smalltalk de OO | 2008 | Sim |
| Ruby não é paternalista; é para quem sabe o que faz | `send` fura `private` | 2008 | Sim (cultura Ruby) |
| Metaprogramação evita escrever mais código que o necessário | XML Builder × DOM do Java | 2008 | Sim, com parcimônia |
| Ruby é inspirada em linguagens funcionais, mas não é pura | Lambdas com efeitos colaterais | 2008 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Builder (gem) | Gerar XML | XML em Rails (`.builder`) | — | Qualquer | Ativa [C] |
| Java DOM | Contraste: XML verboso | — | — | JVM | — |
| Material em PT: Aprenda a Programar, Why's Poignant Guide (trad.), tutorial do TaQ | Aprender Ruby | Iniciantes | — | Web | Links antigos; conferir [C] |

## Receitas e comandos
```ruby
[1,2,3,4,5].map { _1 * _1 }         # [1,4,9,16,25] (_1: Ruby 2.7+; `it` no 3.4 [C])
[1,2,3,4,5].select(&:even?)          # [2,4]
[1,2,3,4,5].sum                      # 15
contents = File.read(arquivo)        # forma simples de ler tudo [C]
class Button
  def initialize(&acao) = @acao = acao
  def click = @acao.call
end
Button.new { puts "Clicked!" }.click
```

## Como o Akita decidiria (heurísticas)
- Viu laço com contador e acumulador? Troque por `map/select/sum`. [D]
- Viu interface com um único método só para passar comportamento? Troque por bloco. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** estilo funcional nas coleções; blocos para encapsular "encanamento".
- **Concordo em parte:** o exemplo `readlines.inject("") { |buf, line| buf += line }` é ineficiente (cria strings novas); `File.read` ou `join` é melhor. Reescrever `Array#[]` é só brincadeira didática. [C]
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "Hash é uma lista onde a ordem de inserção não é importante" | Desde Ruby 1.9, Hash preserva a ordem de inserção [C] |
| `lista2` | `lista[2]` (colchetes perdidos na conversão) [C] |
| `rescue e` | `rescue => e` [C] |
| `def File.open(<strong>args)` | `def File.open(*args)` (asterisco virou negrito na conversão) [C] |
| "Essa classe 'Foo'" | a classe se chama `Teste` [C] |
| "o primeiro parâmetro é a linha, o segundo é o totalizador" no `inject` | É o contrário: o 1º parâmetro do bloco é o acumulador, o 2º é o elemento [C] |
| "No Ruby 1.8, um bloco também é uma closure" | Em todas as versões [C] |

## Termos explicados para o PM
- **Lambda:** função anônima guardada numa variável.
- **Redutor (`inject`/`reduce`):** junta todos os itens de uma lista num só valor (soma, texto).
- **Método destrutivo (`!`):** altera o próprio objeto em vez de devolver uma cópia.

## Ligações
- "Micro-Tutorial de Ruby - Parte I", "Anatomia de Ruby Blocks/Closures", "Ruby Symbols" (mesmo lote). A Parte III não está neste lote.
