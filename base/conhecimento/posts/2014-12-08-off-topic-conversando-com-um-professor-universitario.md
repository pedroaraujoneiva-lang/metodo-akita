# [Off-Topic] Conversando com um Professor Universitário

- **Fonte:** https://akitaonrails.com/2014/12/08/off-topic-conversando-com-um-professor-universitario/
- **Data:** 08/12/2014 · **Tipo:** entrevista (o Akita responde)
- **Situação em 2026:** Atemporal · opiniões sobre UML, padrões de projeto, XP, OO e o papel da universidade continuam válidas.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Diagramas UML servem para o que é crítico e difícil de explicar (não para tudo), padrões de projeto são referência e não receita, de Agile o que importa é Extreme Programming, OO é uma abordagem entre várias, e a universidade deve ensinar ciência e fundamentos, não só o que o mercado pede.

## Quando a LLM deve consultar este cartão
- Decidir quanto documentar/diagramar antes de programar.
- PM pergunta se deve usar Scrum, Kanban ou outro método.
- Planejar estudo do PM (faculdade × mercado).

## Regras práticas
1. Diagrame só as partes críticas e difíceis de entender (casos de uso, sequência, estados, classes) para comunicar a arquitetura à equipe; deixe o resto emergir no código. [A]
2. Use padrões de projeto como catálogo de soluções conhecidas, avaliando caso a caso; não reinvente o que já foi resolvido. [A]
3. Não adote conceitos da moda (inversão de controle, modularização) sem entender quando ajudam e quando não. [A]
4. De Agile, aplique as práticas de Extreme Programming (testes, integração contínua, pares, refatoração, entregas pequenas); Scrum e Kanban são dispensáveis. [A, lista de XP C]
5. Trate OO como uma abordagem entre várias (funcional, protótipos, atores/concorrência). [A]
6. Java vale como linguagem comercialmente mais viável, não como melhor exemplo de OO. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Fábricas de software continuarão em Java/.NET com ferramental comercial; startups preferem open source; agências, o mais rápido (WordPress) | Perfis de mercado | 2014 | Em grande parte sim [C] |
| Universidade deve ensinar linguagens "mortas" (Smalltalk, Lisp, Eiffel) | Evitar apego à linguagem da faculdade | 2014 | Opinião válida |
| Faculdade 100% voltada ao mercado sucatearia a computação em 10 anos | Obsolescência rápida | 2014 | Sim |
| Quem nunca programou profissionalmente acha que o mundo corporativo é feito de diagramas | Quase nunca é verdade | 2014 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| UML | Comunicar design | Partes críticas | Diagramar 100% do sistema | — | Atual (hoje também Mermaid/C4) [C] |
| Extreme Programming | Práticas ágeis | Sempre | — | — | Atual |
| Java (JPA, JSF) | Ensino/mercado | Mercado corporativo | Como único exemplo de OO | JVM | Ativo |
| Smalltalk, Lisp, Eiffel, Io, Go, Scala, Elixir | Paradigmas | Estudo | — | — | — |

## Como o Akita decidiria (heurísticas)
- PM pede documentação completa antes de começar: diagrame só o fluxo crítico e comece pequeno. [D]
- PM pergunta "qual metodologia?": práticas de XP primeiro, cerimônias depois se precisar. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** diagramação seletiva; XP; fundamentos.
- **Concordo em parte:** Scrum "dispensável" depende do contexto (empresas grandes exigem algum ritual de planejamento).
- **Discordo / alternativa:** —

## Termos explicados para o PM
- **UML:** linguagem padrão de diagramas de software.
- **Extreme Programming (XP):** método ágil focado em práticas de engenharia (testes, refatoração, programação em par).
- **Inversão de controle:** o framework chama seu código, em vez de seu código chamar tudo.

## Ligações
- "Entrevista com Yukihiro Matsumoto: parte IV" (aprender paradigmas), "[Akitando] #29 - O que eu devo estudar?" (mesmo lote).
