# Micro-Tutorial de Ruby - Parte III

- **Fonte:** https://akitaonrails.com/2008/11/10/micro-tutorial-de-ruby-parte-iii/
- **Data:** 10/11/2008 · **Tipo:** tutorial
- **Situação em 2026:** Datado · os conceitos (strings, symbols, splat, hash de opções, metaprogramação, nil) seguem; a sintaxe evoluiu: argumentos nomeados (keyword arguments), `&.` em vez de `try`, `find(:first, :conditions)` foi removido do Rails, symbols também são coletados pelo GC desde Ruby 2.2.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Introdução a tipos e métodos em Ruby (strings, symbols, parâmetros opcionais, splat, metaprogramação, nil) com a regra final: escreva Ruby do jeito Ruby, não como Java.

## Quando a LLM deve consultar este cartão
- Escrever ou revisar código Ruby idiomático.
- Montar strings com SQL (alerta de segurança).
- Criar métodos com muitos parâmetros opcionais.
- Orientar quem está aprendendo Ruby.

## Regras práticas
1. Nunca monte SQL concatenando valores do usuário; isso abre SQL injection. Use o ORM ou consultas parametrizadas. [A]
2. Use interpolação `"#{nome} #{sobrenome}"` em vez de vários `+`; para textos de várias linhas, heredoc. [A]
3. Prefira symbols como chaves de hash: mais legíveis e (em 2008) economizavam memória. [A] Hoje a convenção segue, com sintaxe `{ leg: "perna" }`. [C]
4. Para muitos parâmetros opcionais, receba um hash de opções (em 2026: keyword arguments `def initialize(nome, sobrenome: nil, email: nil)`). [A ideia · C sintaxe atual]
5. Mantenha métodos enxutos que delegam para métodos especializados (como o `find` do Rails); hash de opções facilita criar métodos que fazem coisas demais. [A]
6. Na dúvida sobre uma biblioteca, leia o código-fonte; código Ruby costuma ser simples de ler. [A]
7. "Em Roma, faça como os romanos": `snake_case` para métodos, sem camelCase; não escreva Ruby como Java/C#. [A]
8. Use livros e material online juntos; livros sempre ficam desatualizados. Pesquise antes de perguntar à comunidade. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Um livro de Ruby e um de Rails: The Ruby Way e The Rails Way | — | 2008 | Desatualizados; hoje documentação oficial e guias do Rails [C] |
| Metaprogramação faz parte do dia a dia em Ruby | Sem sintaxe obscura | 2008 | Sim, com moderação |
| Reflexão ≠ metaprogramação | Reflexão só pergunta ao objeto | 2008 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| IRB | Testar Ruby interativamente | Aprender, experimentar | — | Qualquer | Atual |
| ActiveSupport (`symbolize_keys!`, `try`) | Extensões do Rails | Em apps Rails | — | Ruby | Atual (`try` ainda existe; prefira `&.`) [C] |
| `Object#try` caseiro | Chamar método se objeto não for nil | — | Hoje use `obj&.metodo` (Ruby 2.3+) [C] | Ruby | Obsoleto |
| APIdock, Ruby Quiz | Consulta e exercícios | — | — | Web | APIdock datado; ruby-doc.org/docs oficiais [C] |

## Receitas e comandos
```ruby
def soma(*args) = args.sum          # original: inject(0) { |elem, total| total += elem }
soma(*[1, 2, 3])                    # splat expande array em argumentos
obj&.say_hello                      # 2026; original: obj ? obj.say_hello : nil / obj.try(:say_hello)
```

## Como o Akita decidiria (heurísticas)
- Se a LLM gerar Ruby com cara de Java (getters/setters manuais, camelCase), ele mandaria reescrever no estilo Ruby. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** idiomas da linguagem e o alerta de SQL injection.
- **Concordo em parte:** reabrir `Object` para criar `my_accessor` e `try` é didático, mas em produção é monkey patch arriscado. [C]

## Correções
| No original | Correto |
|---|---|
| `inject(0) { \|elem, total\| total += elem }` | Ordem dos parâmetros invertida: `inject(0) { \|total, elem\| total + elem }` (funciona por acaso porque soma é comutativa) [C] |
| `%{...}`, `%Q(...)`, `%q(...)` aparecem sem `%` (`{SELECT...}`, `Q(...)`, `q(...)`) | Perda de formatação; o certo é `%{}`, `%Q()`, `%q()` [C] |
| `nome = "F"<<-STR` | Duas linhas coladas: `nome = "F"` e `query = <<-STR` [C] |
| Symbols economizam memória porque nunca são duplicados | Correto em 2008; desde Ruby 2.2 symbols dinâmicos também são coletados, a diferença diminuiu [C] |

## Termos explicados para o PM
- **Symbol:** um "rótulo" fixo e único (`:nome`), mais leve que texto comum.
- **Splat (`*`):** junta vários argumentos numa lista, ou espalha uma lista em argumentos.
- **nil:** "nada"; diferente de zero ou texto vazio.
- **Metaprogramação:** código que cria código (ex.: gerar getters automaticamente).

## Ligações
- class Ruby; include Smalltalk; end — https://akitaonrails.com/2007/12/02/class-ruby-include-smalltalk-end/
- [Objective-C] Method Missing! — https://akitaonrails.com/2010/12/06/objective-c-method-missing/
