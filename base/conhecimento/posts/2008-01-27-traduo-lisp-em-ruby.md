# Tradução: Lisp em Ruby

- **Fonte:** https://akitaonrails.com/2008/01/27/traduo-lisp-em-ruby/ (tradução de post de Jim Weirich)
- **Data:** 27/01/2008 · **Tipo:** tutorial (tradução)
- **Situação em 2026:** Atemporal · implementar o `eval`/`apply` do Lisp 1.5 é exercício clássico de fundamentos que não envelhece.
- **Marcação:** [A] o post diz (texto de Weirich traduzido pelo Akita) · [D] deduzido · [C] complemento seu

## Em uma frase
O núcleo de um interpretador Lisp cabe em uma página (funções `eval` e `apply` do manual do Lisp 1.5) e pode ser transcrito quase direto para Ruby, usando células `cons`, `car` e `cdr`.

## Quando a LLM deve consultar este cartão
- Explicar ao PM como funciona um interpretador de linguagem.
- Escrever um mini-interpretador, DSL ou avaliador de expressões.

## Regras práticas
1. Para entender uma linguagem, implemente um interpretador mínimo: representação de dados (listas ligadas), `eval` (avalia expressão num ambiente) e `apply` (aplica função a argumentos). [A]
2. Linguagens modernas com coletor de lixo tornam viável o que antes exigiria Assembly e GC próprio. [A]
3. Comece sem parser: escreva as expressões em estruturas nativas (arrays Ruby) e só depois adicione parser e REPL. [A]
4. Ambiente de variáveis pode ser uma simples lista de associação (pares nome → valor). [A]

## Decisões e opiniões
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| A definição de Lisp em uma página é exemplo de concisão | Página 13 do manual Lisp 1.5 | 1962/2008 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Lisp 1.5 | Linguagem histórica | Estudo | Produto | — | Histórico; Lisp vive em Clojure, Racket, Common Lisp [C] |
| Ruby | Linguagem de implementação | Protótipo de interpretador | Interpretador de produção rápido [D] | Qualquer | Ativo |

## Receitas e comandos
Estrutura do código (simplificada):
```ruby
class Cons; attr_reader :head, :tail; def initialize(h, t); @head, @tail = h, t; end; end
def car(e) = e.head            # sintaxe Ruby 3 [C]
def cdr(e) = e.tail
def cons(h, t) = Cons.new(h, t)
# eval(e, a): átomo → busca no ambiente; :quote → devolve; :cond → evcon; senão apply
# apply(fn, x, a): primitivas :car :cdr :cons :atom :eq; :lambda → avalia corpo com pairlis; :label → recursão
```

## Como o Akita decidiria (heurísticas)
- Se o PM pedir uma "linguagem de regras" para usuários, comece com um avaliador pequeno sobre estruturas de dados antes de inventar sintaxe. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** ótimo exercício de fundamentos.
- **Concordo em parte:** —
- **Discordo / alternativa:** para DSL de produto, muitas vezes basta JSON/YAML com regras ou uma biblioteca pronta. [C]

## Correções
| No original | Correto |
|---|---|
| Código do post perdeu os operadores `==` na conversão (ex.: `when :eq then car(x) cadr(x)`, `elsif car(fn) :lambda`, método `def (other)`) e `(c)` virou `©` | Leia `car(x) == cadr(x)`, `car(fn) == :lambda`, `def ==(other)`, `caar(c)`; ver post original de Jim Weirich [C] |

## Termos explicados para o PM
- **Interpretador:** programa que lê código e executa na hora.
- **REPL:** console que lê, avalia, imprime e repete.
- **S-expression:** forma do Lisp de escrever código como listas entre parênteses.

## Ligações
- "Entrevista com Yukihiro Matsumoto: parte IV" (aprender paradigmas), mesmo lote.
