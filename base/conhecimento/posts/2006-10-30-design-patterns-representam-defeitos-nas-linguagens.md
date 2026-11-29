# Design Patterns representam defeitos nas Linguagens

- **Fonte:** https://akitaonrails.com/2006/10/30/design-patterns-representam-defeitos-nas-linguagens/
- **Data:** 30/10/2006 · **Tipo:** tradução comentada (texto de Mark Dominus, com introdução do Akita)
- **Situação em 2026:** Atemporal · a ideia de que padrões repetidos revelam falta de recurso na linguagem continua certeira (vide lambdas, iteradores e `async` absorvidos por quase todas as linguagens).
- **Marcação:** [A] o Akita diz ou endossa ao traduzir · [D] deduzido · [C] complemento seu

## Em uma frase
Um design pattern (padrão de projeto) que você precisa reimplementar sempre é um sinal de que falta um recurso na linguagem; o objetivo deve ser absorvê-lo na linguagem ou no framework até ficar invisível.

## Quando a LLM deve consultar este cartão
- Decidir se vale aplicar um padrão GoF (Factory, Visitor, Decorator…) ou usar um recurso nativo da linguagem.
- Escolher linguagem ou framework para reduzir código de "encanamento".
- Revisar código cheio de classes que só existem para cumprir um padrão.

## Regras práticas
1. Quando a mesma estrutura aparece repetida em vários lugares, abstraia numa única solução (função, módulo, biblioteca); várias implementações da mesma ideia quase sempre são erro. [A]
2. Antes de aplicar um padrão GoF, verifique se a linguagem já resolve isso nativamente (blocos/lambdas, iteradores, módulos, funções de primeira classe). Se resolve, use o recurso nativo. [A/D]
3. Use o padrão como diagnóstico ("a ferramenta não cobre isto"), não como meta ("quantos padrões apliquei"). [A]
4. Prefira frameworks que já embutem o padrão (Rails embute MVC: é uma "DSL de aplicativos web"). [A]
5. Não descarte uma possibilidade só porque "não consegue imaginar" ela sendo resolvida; essa é uma falácia. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Patterns são sinais de fraqueza da linguagem | Sub-rotina era "pattern" em Assembly e virou função; OO era pattern em C e virou C++ | 2006, crítica a Java/C++ | Sim; Java ganhou lambdas, records, pattern matching [C] |
| Rails é a resposta certa | Embute MVC no framework | 2006 | Sim como princípio |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| C (struct + ponteiro de função) | OO "na mão" | Kernel, sistemas embarcados | App comum | Qualquer | Atemporal |
| C++/Java | OO embutida | — | — | Qualquer | Atual |
| Lisp/Haskell/Perl | Listas poderosas tornam Iterator invisível | — | — | Qualquer | Atual (nicho) |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "arquitetura com Factory, Strategy e Visitor", ele perguntaria primeiro se a linguagem não resolve com um bloco ou uma função simples. [D]
- Se o time escreve sempre o mesmo encanamento, ele procuraria (ou criaria) uma abstração na ferramenta para eliminá-lo. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a tese principal; a história das linguagens confirmou.
- **Concordo em parte:** padrões ainda servem como vocabulário comum entre desenvolvedores, mesmo quando a implementação é trivial. [C]
- **Discordo / alternativa:** nem sempre dá para trocar de linguagem; em times presos a Java/C#, aplicar o padrão com bom senso é legítimo (o próprio texto admite). [C]

## Termos explicados para o PM
- **Design pattern:** receita conhecida para um problema comum de código, como uma "jogada ensaiada" no futebol.
- **DSL:** linguagem específica de um domínio; Rails funciona como uma "língua" feita para escrever apps web.
- **Iterator:** objeto que percorre uma lista item a item.

## Ligações
- MVC vs Model 2 — https://akitaonrails.com/2006/11/01/mvc-vs-model-2/
- GoF Design Patterns - Sobreviveu ao teste do tempo? — https://akitaonrails.com/2007/07/30/gof-design-patterns-sobreviveu-ao-teste-do-tempo/
