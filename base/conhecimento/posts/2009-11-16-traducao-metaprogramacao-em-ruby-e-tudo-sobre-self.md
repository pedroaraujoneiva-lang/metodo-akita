# [Tradução] Metaprogramação em Ruby: é tudo sobre Self

- **Fonte:** https://akitaonrails.com/2009/11/16/traducao-metaprogramacao-em-ruby-e-tudo-sobre-self/ (tradução de Yehuda Katz)
- **Data:** 16/11/2009 · **Tipo:** tutorial (tradução)
- **Situação em 2026:** Atemporal · a explicação de `self`, metaclasse (hoje "singleton class"), `class_eval` e `instance_eval` vale no Ruby 3; atenção à correção feita no artigo seguinte (Yugui).
- **Marcação:** [A] o texto traduzido diz · [D] deduzido · [C] complemento seu

## Em uma frase
Toda a metaprogramação Ruby se explica por um conceito: em cada trecho de código existe um `self`, e as várias formas de definir métodos (`def self.x`, `class << self`, `class_eval`, `instance_eval`) só mudam quem é `self` e onde o método é definido.

## Quando a LLM deve consultar este cartão
- Ler ou escrever código Ruby com `class << self`, `class_eval`, `instance_eval`, `define_method`.
- Criar métodos de classe ou DSLs.

## Regras práticas
1. Para criar métodos de classe, escolha uma forma e use-a de modo consistente no projeto (`def self.metodo` é a mais legível; `class << self` para vários métodos). [A base · D regra]
2. Lembre que cada objeto tem uma "singleton class" (metaclasse) invisível; `def objeto.metodo` define o método só para aquele objeto. [A] (acesso moderno: `objeto.singleton_class` [C])
3. `class_eval` (bloco) enxerga variáveis locais de fora; `class Nome` abre escopo novo e não enxerga. Use `class_eval` quando precisar dessas variáveis (DSLs). [A]
4. `instance_exec` funciona como `instance_eval` mas aceita argumentos para o bloco. [A]

## Decisões e opiniões
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| As várias formas de definir método não são redundância planejada; saem da flexibilidade do `self` | Semântica unificada | 2009 | Sim |
| `instance_eval` faz `self` virar a metaclasse | — | 2009 | Errado em parte; ver correção [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `class << self`, `class_eval`/`module_eval`, `instance_eval`/`instance_exec` | Metaprogramação | Bibliotecas, DSLs | Código de negócio comum [D] | Qualquer | Atual |
| `singleton_class` | Acessar a metaclasse | Introspecção | — | Ruby 1.9.2+ | Atual [C] |

## Receitas e comandos
```ruby
class Person
  def self.species = "Homo Sapiens"   # método de classe
  class << self
    def kingdom = "Animalia"          # também método de classe
  end
end
Person.singleton_class.instance_methods(false)  # => [:species, :kingdom] [C]
```

## Como o Akita decidiria (heurísticas)
- Se o código mistura várias formas de método de classe sem motivo, padronize numa só. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a ideia de que tudo gira em torno de `self` é ótima para ensinar.
- **Concordo em parte:** a tabela do Yehuda mistura `self` com "onde o método é definido"; a correção de Yugui (cartão seguinte) é mais precisa.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| Na tabela, `instance_eval` com "definição de método na metaclasse" e o texto dizendo que muda `self` para a metaclasse | Em `instance_eval`, `self` é o próprio objeto; o que vira a singleton class é o "definidor padrão" (Yugui) [A do post seguinte] |
| `grep(speak)` | `grep(:speak)` [C] |
| "Homo Sapien" | Homo sapiens [C] |
| Tabela: `class << Person` → "metaclass do Person / mesmo" | coerente; `self.name` dentro dela retorna `nil` ou `"#<Class:Person>"`, não `""` (depende da versão) [C] |

## Termos explicados para o PM
- **`self`:** "eu" do código naquele ponto; quem recebe chamadas sem destinatário explícito.
- **Metaclasse / singleton class:** classe particular de um único objeto.
- **DSL:** mini-linguagem dentro do código para um domínio (ex.: rotas do Rails).

## Ligações
- "[Tradução] Três Contextos Implícitos em Ruby" (correção, mesmo lote); "Micro-Tutorial de Ruby - Parte I".
