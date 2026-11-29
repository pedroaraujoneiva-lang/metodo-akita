# GoF Design Patterns - Sobreviveu ao teste do tempo?

- **Fonte:** https://akitaonrails.com/2007/07/30/gof-design-patterns-sobreviveu-ao-teste-do-tempo/
- **Data:** 30/07/2007 · **Tipo:** tradução (notícia do InfoQ) com nota do Akita
- **Situação em 2026:** Atemporal · o debate "padrões como vocabulário vs. complexidade desnecessária" continua.
- **Marcação:** [A] o Akita diz ou traz · [D] deduzido · [C] complemento seu

## Em uma frase
Os padrões do livro GoF são úteis como exemplos de bom design, mas viram complexidade quando aplicados como receita; e muitos (como injeção de dependência) são desnecessários em linguagens dinâmicas.

## Quando a LLM deve consultar este cartão
- Decidir se usa injeção de dependência, Visitor ou outro padrão clássico.
- Revisar código "enterprise" com muitas camadas.

## Regras práticas
1. Comece pela solução simples; só recorra a um padrão quando o problema pedir. [A, via Jeff Atwood]
2. Estude padrões para entender o princípio, não para copiar a receita. [A, via Steve Rowe]
3. Em Ruby (e linguagens dinâmicas), injeção de dependência formal (containers IoC) quase nunca é necessária: é flexibilidade vital em Java e custo desnecessário em Ruby. [A, via Jim Weirich]
4. Visitor em Java sinaliza falta de `map`/`filter`; se a linguagem tem, use. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Padrões indicam deficiências (retoma o post de 2006) | Visitor = falta de map/filter | 2007 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Injeção de dependência / IoC | Trocar implementações | Java/C# grandes (Spring, .NET) | Ruby, Python, JS simples | — | Atual em Java/.NET [C] |

## Como o Akita decidiria (heurísticas)
- Se a LLM propuser um container de injeção de dependência num app Ruby/Python pequeno, ele cortaria: passe o objeto como parâmetro e pronto. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** padrões como vocabulário, não como meta.
- **Concordo em parte:** injeção de dependência simples (passar dependências no construtor) ajuda testes em qualquer linguagem; o que sobra em Ruby é o container. [C]

## Termos explicados para o PM
- **GoF:** "Gangue dos Quatro", autores do livro clássico de padrões de 1994.
- **Injeção de dependência:** entregar a um pedaço do código as peças de que ele precisa, em vez de ele mesmo criá-las.

## Ligações
- Design Patterns representam defeitos nas Linguagens — https://akitaonrails.com/2006/10/30/design-patterns-representam-defeitos-nas-linguagens/
