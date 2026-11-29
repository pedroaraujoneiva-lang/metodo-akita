# Tradução: De quem é essa variável, afinal?

- **Fonte:** https://akitaonrails.com/2008/02/11/tradu-o-de-quem-essa-vari-vel-afinal/ (tradução de Rick DeNatale)
- **Data:** 11/02/2008 · **Tipo:** tutorial (tradução)
- **Situação em 2026:** Atemporal · a diferença de como Java, Smalltalk e Ruby resolvem variáveis de instância continua válida (o Ruby 3.2+ otimizou com "object shapes", mas o efeito é o mesmo).
- **Marcação:** [A] o texto traduzido diz · [D] deduzido · [C] complemento seu

## Em uma frase
Em Java e Smalltalk as variáveis de instância são declaradas e têm posição fixa calculada pelo compilador; em Ruby elas são procuradas pelo nome e só passam a existir no objeto quando atribuídas, o que permite truques como dar a qualquer objeto uma lista de observadores sem custo para os demais.

## Quando a LLM deve consultar este cartão
- Explicar por que Ruby é "mais dinâmico" que Java por dentro.
- Implementar o padrão Observer em Ruby.
- Entender `instance_variable_get/set` e por que evitá-los.

## Regras práticas
1. Não acesse variáveis de instância por fora (`instance_variable_get/set`) a não ser em emergência: quebra o encapsulamento. [A]
2. Em Ruby, use inicialização preguiçosa (`@observers ||= []`) para só criar estado quando necessário. [A]
3. Para Observer em Ruby, um módulo mixin com `add_observer`, `delete_observer`, `notify_observers` e observadores como blocos (qualquer coisa que responda a `call`) basta. [A] (a biblioteca padrão tem `observer`; em Ruby 3.4 virou gem separada [C])
4. Cuidado com referências que impedem coleta de lixo: registros globais de dependentes mantêm objetos vivos para sempre; guarde a lista no próprio objeto. [A]
5. Abrir `Object` para adicionar métodos funciona, mas arrisca colisão de nomes. [A]

## Decisões e opiniões
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Existe um contínuo de tipagem estática a dinâmica; Ruby fica numa ponta | Tabela "fora/dentro" do objeto | 2008 | Sim |
| Java acessa campos via descritor para permitir compilação separada | Indireção na JVM | 2008 | Sim |
| Ruby 1.8 guarda variáveis numa tabela hash por objeto | — | 2008 | Ruby 3.2+ usa object shapes [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Java bytecode (`getfield`) | Acesso a campo | — | — | JVM | Atual |
| Smalltalk (Livro Azul, Squeak) | Modelo clássico | Estudo | — | — | Nicho |
| Self | Origem de variáveis dinâmicas | Estudo | — | — | Histórico |
| resource_controller (Rails) | Controllers REST genéricos | — | — | — | Abandonado [C] |

## Receitas e comandos
```ruby
module Subject
  def add_observer(&obs) = (@observers ||= []) << obs
  def delete_observer(obs) = observers.delete(obs)
  def notify_observers = observers.each { |o| o.call(self) }
  private def observers = @observers || []
end
```
(Adaptado; sintaxe Ruby 3 [C].)

## Como o Akita decidiria (heurísticas)
- Precisa notificar várias partes quando algo muda? Observer simples com blocos antes de framework de eventos. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** explicação de base sólida.
- **Concordo em parte:** abrir `Object` é exemplo didático; em projeto real, prefira módulo incluído só onde precisa.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "a maioria associa o tempo com Java" | o termo (bytecode) [C] |
| "substract" | subtract [C] |

## Termos explicados para o PM
- **Registrador:** gaveta minúscula e rapidíssima dentro da CPU.
- **Bytecode:** instruções de uma máquina virtual, cada uma ocupando um ou poucos bytes.
- **Observer:** padrão em que objetos "assinam" mudanças de outro e são avisados.

## Ligações
- "Tradução: Tipagem Dinâmica vs Linguagem Dinâmica Explicado" (mesmo lote); Akitando #80 (registradores, pilha).
