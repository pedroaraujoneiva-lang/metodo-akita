# Micro-Tutorial de Ruby - Parte I

- **Fonte:** https://akitaonrails.com/2008/11/10/micro-tutorial-de-ruby-parte-i/
- **Data:** 10/11/2008 · **Tipo:** tutorial
- **Situação em 2026:** Atual · os conceitos (tudo é objeto, classes abertas, módulos, `include` × `extend`, `self.included`) valem no Ruby 3; detalhes mudaram (Fixnum virou Integer no Ruby 2.4; `ActiveSupport::Concern` simplifica o padrão de módulos).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Ruby difere de Java/C# porque quase tudo é objeto (até números e nil), operadores são métodos, classes podem ser reabertas a qualquer momento (monkey patching) e módulos organizam e injetam comportamento em classes.

## Quando a LLM deve consultar este cartão
- Ensinar Ruby a quem vem de Java/C#.
- Decidir entre reabrir uma classe, criar módulo ou criar classe utilitária.
- Organizar classe grande em módulos (como o Active Record faz).

## Regras práticas
1. Experimente tudo no `irb` (console interativo) enquanto aprende. [A]
2. Não programe Ruby como Java: aproveite o dinamismo ("The Ruby Way"). [A]
3. Em Ruby não há necessidade de classes "Utils" com métodos estáticos: dá para adicionar o método na própria classe. [A] Mas monkey patching é poderoso e arriscado; não abuse. [A]
4. Para organizar uma classe grande, divida em módulos em arquivos separados e inclua-os. [A]
5. `include` adiciona métodos de instância; `extend` adiciona métodos ao objeto/classe que estende ("métodos de classe"). [A]
6. Para um módulo adicionar métodos de instância e de classe ao ser incluído, use o gancho `self.included(base)` e `base.extend(ClassMethods)`. [A] (no Rails, use `ActiveSupport::Concern` com `class_methods do ... end` [C])
7. Métodos terminados em `?` expressam perguntas (ex.: `empty?`); o retorno é a última expressão, use `return` só para sair antes. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Classes fechadas forçam "Big Design Up Front" | Não dá para mudar de ideia depois | 2008 | Em parte; Java ganhou métodos default e Kotlin tem extensões [C] |
| `StringUtils` com métodos estáticos é programação procedural disfarçada | Não é OO | 2008 | Opinião válida |
| Rails começa estendendo o próprio Ruby (Active Support) | `2.weeks.ago`, `1.gigabyte` | 2008 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| IRB | Console interativo | Aprender, testar | — | Qualquer | Atual |
| OpenStruct | Objeto com atributos livres | Protótipos, testes | Código de produção (lento) [C] | Qualquer | Virou gem separada no Ruby 3.5/4 [C, conferir] |
| Active Support | Extensões do Ruby no Rails | Projetos Rails | Fora do Rails sem necessidade [D] | Qualquer | Atual |
| `class_eval`, `instance_eval` | Alterar classe/objeto programaticamente | Bibliotecas, DSLs | Código de aplicação comum [D] | Qualquer | Atual |
| Rails Guides | Documentação do Rails | Sempre | — | Web | Atual (guides.rubyonrails.org) [C] |

## Receitas e comandos
```ruby
1.+(2)              # => 3 (operador é método)
nil.class           # => NilClass
module Recursos
  def self.included(base) = base.extend(ClassMethods)
  module ClassMethods
    def metodo_de_classe = "classe"
  end
  def metodo_de_instancia = "instância"
end
class Pessoa; include Recursos; end
```

## Como o Akita decidiria (heurísticas)
- Precisa de helper para uma classe padrão em app Rails? Veja se o Active Support já tem; se criar, prefira módulo/refinement a reabrir classe global. [D/C]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a explicação de objetos, módulos e metaclasse.
- **Concordo em parte:** o exemplo de mudar `Integer#+` para concatenar strings é só didático; em projeto real seria um desastre. Use refinements (Ruby 2.0+) para limitar o escopo de patches. [C]
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| `Pessoa.new :nome = "Fabio"` | `Pessoa.new(nome: "Fabio")` ou `:nome => "Fabio"` [C] |
| `1.class => Fixnum` | Desde Ruby 2.4: `Integer` [C] |
| `self.nil? \|\| self.size == 0` dentro de String | uma String nunca é nil; `size == 0` basta [C] |
| `require 'activesupport'` | `require 'active_support/all'` [C] |

## Termos explicados para o PM
- **Monkey patching:** alterar uma classe existente (até do próprio Ruby) em tempo de execução.
- **Módulo:** pacote de métodos que não vira objeto sozinho, mas pode ser misturado em classes.
- **Metaclasse:** classe "escondida" que guarda métodos de um objeto específico ou da própria classe.

## Ligações
- "Micro-Tutorial de Ruby - Parte II" (mesmo lote); "Metaprogramação em Ruby: é tudo sobre Self" (2009).
