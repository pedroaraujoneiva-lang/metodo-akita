# [Tradução] Três Contextos Implícitos em Ruby

- **Fonte:** https://akitaonrails.com/2009/11/16/traducao-tres-contextos-implicitos-em-ruby/ (tradução de Yugui, Yuki Sonoda)
- **Data:** 16/11/2009 · **Tipo:** tutorial (tradução)
- **Situação em 2026:** Atemporal · os três contextos (self, definidor padrão, cref para constantes) seguem a base do comportamento do Ruby; parte dos exemplos depende de gists externos que não estão no texto.
- **Marcação:** [A] o texto traduzido diz · [D] deduzido · [C] complemento seu

## Em uma frase
Ruby sempre carrega três contextos implícitos: `self` (quem recebe chamadas sem receptor), o "definidor padrão" (a classe onde um `def` sem receptor cria o método) e o "cref" (onde constantes são resolvidas); `instance_eval` muda `self` para o objeto e o definidor para a singleton class dele, enquanto `class_eval` muda os dois para a própria classe.

## Quando a LLM deve consultar este cartão
- Depurar onde um método foi parar após `instance_eval`/`class_eval`.
- Entender por que constantes se comportam diferente de métodos dentro de blocos.

## Regras práticas
1. Distinga `self` (quem recebe a chamada) de "onde o `def` cria o método". [A]
2. `class_eval`: `self` = classe e métodos viram de instância. `instance_eval`: `self` = objeto e métodos viram singleton daquele objeto. [A]
3. `def` dentro de outro método define o método na classe externa (não é aninhado nem privado ao método). Evite: confunde quem lê. [A fato · D recomendação]
4. Constantes são resolvidas pelo contexto léxico (cref), não pelo `self`; cuidado ao referenciar constantes dentro de blocos `class_eval`. [A conceito · C exemplo]

## Decisões e opiniões
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Yehuda confundiu `self` com o "klass" | `Person.instance_eval { p self }` imprime `Person` | 2009 | Sim, a correção procede |
| Ruby 1.8 e 1.9 diferem em detalhes do definidor dentro de métodos | Comportamento léxico no 1.8 | 2009 | Histórico; vale o comportamento 1.9+ [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `instance_eval`, `class_eval`, `Kernel#eval` | Metaprogramação | Bibliotecas | `eval` de strings vindas de usuário (risco de segurança) [C] | Qualquer | Atual |

## Receitas e comandos
```ruby
class Person; end
Person.instance_eval { p self }   # => Person
o = Object.new
o.instance_eval { def oi = "oi" }
o.oi                              # funciona (método singleton de o)
Object.method_defined?(:oi)       # => false
```

## Como o Akita decidiria (heurísticas)
- Ao revisar metaprogramação, peça um teste que mostre onde o método foi definido. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** explicação mais precisa que a do artigo anterior.
- **Concordo em parte:** texto denso para iniciantes; os exemplos em gists externos não aparecem no post.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "A desenvolvedora japonês" | japonesa [C] |
| "a definição `class` muda o definidor padrão mas não a definição de método" | provável erro de tradução: o valor padrão de argumento usa o definidor da classe externa [C, conferir original] |
| "U não tem um método…" | referência a exemplo de gist ausente no post [C] |

## Termos explicados para o PM
- **Eigenclass / singleton class:** classe particular de um único objeto.
- **Constante:** nome em maiúscula cujo valor não deveria mudar.
- **Léxico:** decidido pelo lugar onde o código está escrito, não por quem o executa.

## Ligações
- "[Tradução] Metaprogramação em Ruby: é tudo sobre Self" (mesmo lote).
