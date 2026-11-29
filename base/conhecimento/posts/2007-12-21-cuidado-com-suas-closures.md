# Cuidado com suas Closures

- **Fonte:** https://akitaonrails.com/2007/12/21/cuidado-com-suas-closures/
- **Data:** 21/12/2007 · **Tipo:** tradução comentada (Ola Bini)
- **Situação em 2026:** Atemporal · closures que vivem muito ainda prendem todo o contexto (self, variáveis) em Ruby, JavaScript e outras linguagens com coletor de lixo.
- **Marcação:** [A] o Akita diz ou endossa ao traduzir · [D] deduzido · [C] complemento seu

## Em uma frase
Um bloco (closure) que vive muito tempo mantém vivo o objeto e todas as variáveis do escopo onde nasceu; crie closures de longa vida no menor escopo possível.

## Quando a LLM deve consultar este cartão
- Investigar vazamento de memória em app Ruby (ou JS) que cresce sem parar.
- Guardar `Proc`/lambda/callback em variável global, cache ou `define_method`.

## Regras práticas
1. Quando um bloco vai ser guardado por muito tempo, crie-o num escopo mínimo (objeto limpo, método que recebe só o que precisa como argumento) para não capturar `self` e variáveis grandes. [A]
2. Prefira blocos que não alteram variáveis externas; modificar estado de fora costuma ser design ruim. [A]
3. Só se preocupe com isso quando o bloco vive muito (callbacks registrados, métodos criados dinamicamente); para `select`/`map` comuns, ignore. [A]
4. Uso alto de memória é um preço das linguagens de alto nível; não gaste tempo demais otimizando sem necessidade. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Não afeta a maioria das aplicações | Só blocos de vida longa | 2007 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby Proc/blocos | Closures | Sempre que útil | Guardar por muito tempo sem cuidado | Qualquer | Atual |
| JRuby | Ruby na JVM | — | — | JVM | Atual, nicho |
| ActiveSupport BlankSlate | Objeto "limpo" | — | Hoje `BasicObject` nativo [C] | Ruby | Obsoleto |

## Receitas e comandos
```ruby
o = Object.new
def o.create_something(v, v2)   # só v e v2 são capturados
  proc { puts "#{v} #{v2}" }
end
block = o.create_something("hello", "world")
```

## Como o Akita decidiria (heurísticas)
- Se o app vaza memória, ele procuraria primeiro referências de longa vida (closures, caches globais) antes de culpar a linguagem. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o mecanismo vale igual em JavaScript (listeners não removidos são a causa clássica de vazamento). [C]

## Termos explicados para o PM
- **Closure:** função que "lembra" o ambiente onde foi criada, como uma mochila com tudo que estava por perto.
- **Vazamento de memória:** o programa segura memória que não usa mais, até ficar lento ou cair.

## Ligações
- class Ruby; include Smalltalk; end — https://akitaonrails.com/2007/12/02/class-ruby-include-smalltalk-end/
