# Tradução: Contar é Perda de Tempo

- **Fonte:** https://akitaonrails.com/2007/09/01/traduo-contar-perda-de-tempo/
- **Data:** 01/09/2007 · **Tipo:** tradução (Fred George) com introdução do Akita
- **Situação em 2026:** Atemporal · medir por medir continua sendo desperdício comum (hoje em Jira, métricas de produtividade).
- **Marcação:** [A] o Akita diz ou endossa ao traduzir · [D] deduzido · [C] complemento seu

## Em uma frase
Contar e medir artefatos (tarefas, horas reais) que não adicionam valor ao produto é desperdício; antes de medir, pergunte "como vou usar essa informação?".

## Quando a LLM deve consultar este cartão
- O PM quer acompanhar progresso e pede métricas, horas por tarefa, relatórios.
- Definir quanto detalhe registrar num quadro de tarefas.

## Regras práticas
1. Antes de criar qualquer medição, responda: "como vou usar essa informação?". Se não houver uso claro, não meça. [A]
2. Acompanhe o que permanece (histórias entregues, código), não artefatos transitórios (tarefas de 2 a 4 horas). [A]
3. Não peça "tempo real" por tarefa: o número que vier é outra estimativa, distorcida por reuniões e interrupções. Se precisar, meça por história e divida. [A]
4. Waterfall (cascata) funciona em certos contextos; não é proibido. [A, Akita concorda com Fred George]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Waterfall funciona (em contexto) | Experiência de Fred George | 2007 | Sim, para requisitos estáveis [C] |
| Contagem excessiva é desperdício Lean | Não agrega valor ao produto | 2007 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Lean | Eliminar desperdício | Gestão de qualquer projeto | Como dogma | — | Atemporal |
| Cartões de história/tarefa na parede | Visualizar trabalho | Times pequenos | — | Hoje Trello/Jira/GitHub Projects [C] | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um relatório de horas por tarefa, ele perguntaria para que serve e proporia acompanhar entregas por história. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** totalmente; também vale para métricas de "produtividade" de devs e de LLMs (linhas de código, tokens).
- **Concordo em parte:** algumas medições têm uso real (tempo de ciclo, taxa de bugs); a regra é ter o uso definido antes. [C]

## Termos explicados para o PM
- **Story (história):** uma funcionalidade descrita do ponto de vista do usuário.
- **Lean:** filosofia vinda da Toyota: cortar tudo que não agrega valor ao cliente.
- **Waterfall:** processo em fases sequenciais (requisitos, projeto, código, teste).

## Ligações
- Tradução: Dívida Técnica — https://akitaonrails.com/2008/12/18/tradu-o-d-vida-t-cnica/
