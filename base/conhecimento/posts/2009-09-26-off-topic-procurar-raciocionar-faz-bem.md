# [Off-Topic] Procurar Raciocinar Faz Bem

- **Fonte:** https://akitaonrails.com/2009/09/26/off-topic-procurar-raciocionar-faz-bem/
- **Data:** 26/09/2009 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · a regra "faça uma prática porque sabe o benefício, não porque uma autoridade mandou" e a visão de pair programming e accountability seguem válidas.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Nenhuma prática (TDD, pair programming, "fita adesiva") vale por autoridade de quem a defende; use cada uma porque entende o benefício e aceite conscientemente o preço quando não usar — dogma é a origem de todo mal.

## Quando a LLM deve consultar este cartão
- Decidir se usa TDD, pair programming ou outra prática num contexto.
- O PM cita uma celebridade técnica para justificar algo.
- Equipe se compromete com mais do que consegue entregar.

## Regras práticas
1. Justifique práticas pelo benefício que você conhece ("faço TDD porque sei o que ganho"), nunca pelo nome de quem defendeu. [A]
2. Se pular uma boa prática (ex.: testes num protótipo), faça-o conscientemente, sabendo e aceitando o preço. [A]
3. Pair programming exige os dois ativos e trocando o teclado; copiloto calado não é par. [A]
4. Em par desigual, quem sabe menos tem a obrigação de correr atrás fora da sessão e arriscar mais sob supervisão. [A]
5. A equipe só se compromete com o que acredita poder entregar; se 10 histórias é demais, diga "só 8" no início. Combinado não sai caro. [A]
6. Use a retrospectiva para colocar problemas às claras (ex.: par que não contribui). [A]
7. Escolher práticas ágeis ao acaso não é ser ágil, é ser aleatório; comece pelos problemas que quer resolver. [A]
8. Bagunça não é dívida técnica, é só bagunça (concordando com Uncle Bob); código "fita adesiva" sem testes entregue a outro não é aceitável. [A]
9. Todo conhecimento "escrito em pedra" vira dogma; mantenha-o revisável com novas evidências. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Spolsky e Uncle Bob não são antagônicos; cada um fala do seu contexto | Pragmatismo de William James | 2009 | Sim |
| Ele mesmo não faz testes o tempo todo nem TDD estrito; foi cowboy a maior parte da carreira | Honestidade | 2009 | — |
| Comunidade é o mais perto da onisciência | Conhecimento complementar | 2009 | Sim |
| Não garante resultado a quem adotar ágil | Compartilha o que funciona para ele | 2009 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Pair programming | Qualidade e aprendizado | Problemas difíceis, ensino | Como obrigação cega | — | Atual (inclui "par" com IA) [C] |
| TDD, SOLID, Clean Code | Práticas de qualidade | Quando se entende o benefício | Como dogma | — | Atuais |

## Como o Akita decidiria (heurísticas)
- Se o PM disser "fulano famoso faz assim", ele perguntaria qual benefício isso traz neste projeto. [A/D]
- Se a LLM decidir não escrever testes num experimento descartável, deve dizer isso explicitamente e o preço. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** integralmente; é o antídoto contra cargo cult.
- **Complemento:** "par" hoje inclui programar com assistente de IA; vale a mesma regra: copiloto passivo não é par, revise ativamente. [C]

## Termos explicados para o PM
- **Accountability:** responder pelo que se comprometeu, de forma consciente.
- **Retrospectiva:** reunião ao fim de cada ciclo para melhorar o jeito de trabalhar.
- **Programador fita adesiva:** quem entrega rápido "do jeito que der", sem testes.
- **SOLID:** cinco princípios de design orientado a objetos.

## Ligações
- Off-Topic: Método Científico vs Cargo Cult — https://akitaonrails.com/2008/12/16/off-topic-m-todo-cient-fico-vs-cargo-cult/
- Tradução: Dívida Técnica — https://akitaonrails.com/2008/12/18/tradu-o-d-vida-t-cnica/
