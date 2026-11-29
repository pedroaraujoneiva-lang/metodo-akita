# class Ruby; include Smalltalk; end

- **Fonte:** https://akitaonrails.com/2007/12/02/class-ruby-include-smalltalk-end/
- **Data:** 02/12/2007 · **Tipo:** post (exercício de metaprogramação)
- **Situação em 2026:** Atemporal · a lição (metaprogramação permite imitar sintaxe, mas não faça só por pureza; meça o custo) não depende de versão. O código ainda roda em Ruby atual.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Dá para imitar em Ruby o `ifTrue:ifFalse:` e o `subclass:` do Smalltalk com metaprogramação, mas não há ganho: fica 2 a 4 vezes mais lento; prefira o pragmático ao "intelectualmente puro".

## Quando a LLM deve consultar este cartão
- Tentação de criar sintaxe própria com metaprogramação ou de reabrir classes centrais (`Object`).
- Decidir entre o recurso nativo da linguagem e uma versão "mais elegante".
- Criar uma DSL em Ruby.

## Regras práticas
1. Use o `if/else` nativo; versões via métodos e blocos são só curiosidade acadêmica. [A]
2. Antes de adotar uma construção "exótica", meça: no teste dele, passar condicionais como métodos foi 2 a 4 vezes mais lento em 500 mil operações. [A]
3. Metaprogramação (classes abertas, `eval`, blocos) é o que torna Ruby bom para DSLs; use para isso, não para enfeite. [A/D]
4. Evite reabrir `Object` para adicionar métodos globais em código de produção: afeta todas as classes. [D, ele mostra que afeta todas]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Prefiro pragmático a intelectualmente puro | Ruby e Smalltalk fazem compromissos | 2007 | Sim |
| Smalltalk é ambiente, Ruby é linguagem | Filosofias diferentes | 2007 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby (blocos, classes abertas, eval) | Metaprogramação, DSL | DSLs, frameworks | Código de app comum | Qualquer | Atual |
| Smalltalk | OO "pura", ambiente integrado | Estudo | Produção comum | Pharo [C] | Nicho |

## Receitas e comandos
```ruby
class Object
  def if_true(&b)  = (b.call if self; self)   # sintaxe de 2026; original usa def...end
  def if_false(&b) = (b.call unless self; self)
end
(n > 1).if_true { ... }.if_false { ... }
```

## Como o Akita decidiria (heurísticas)
- Se a LLM propuser uma DSL ou monkey patch "porque fica mais bonito", ele pediria a medição e o ganho real. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** pragmatismo e medição.
- **Concordo em parte:** reabrir classes ("monkey patching") hoje tem alternativa mais segura em Ruby: `refinements`. [C]

## Termos explicados para o PM
- **Metaprogramação:** código que escreve ou altera código.
- **Bloco/closure:** pedaço de código que se passa como argumento, levando junto o contexto onde foi criado.
- **Açúcar sintático:** forma mais bonita de escrever algo que por baixo é igual.

## Ligações
- 100% pure Object-Oriented: The Fallacy — https://akitaonrails.com/2007/09/04/100-pure-object-oriented-the-fallacy/
- Cuidado com suas Closures — https://akitaonrails.com/2007/12/21/cuidado-com-suas-closures/
