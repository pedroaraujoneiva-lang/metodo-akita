# [Off-Topic] O Programador Humilde, por Edsger W. Dijkstra

- **Fonte:** https://akitaonrails.com/2010/04/12/off-topic-o-programador-humilde-por-edsger-w-dijkstra/
- **Data:** 12/04/2010 · **Tipo:** tradução comentada (discurso do Prêmio Turing de 1972)
- **Situação em 2026:** Atemporal · evitar bugs na origem, respeitar o limite do cérebro, abstração precisa e "não há bala de prata" seguem válidos; vale também para programar com LLMs.
- **Marcação:** [A] o Akita diz (nos comentários) · [DJ] Dijkstra diz · [D] deduzido · [C] complemento seu

## Em uma frase
O programador competente sabe que seu cérebro é limitado: evita truques espertos, prefere ferramentas modestas, previne bugs em vez de caçá-los e usa abstração para ser preciso, não vago.

## Quando a LLM deve consultar este cartão
- Decidir entre escrever teste antes/junto ou só depurar depois.
- Tentação de "código esperto" ou de usar a linguagem/ferramenta mais complexa.
- Automatizar tarefas manuais repetitivas (empacotar, publicar).
- Explicar ao PM por que nenhuma ferramenta nova resolve tudo.

## Regras práticas
1. Previna bugs em vez de depender de depuração: teste primeiro, pair programming, integração contínua, testes de regressão e de aceitação. [A]
2. Testes mostram a presença de bugs, não a ausência; pense na "prova" (critério verificável) antes do código. Ciclo TDD: teste que descreve o requisito → vê falhar → mínimo para passar → próximo. [DJ/A]
3. Evite truques espertos "como a praga"; o leitor (e você amanhã) tem cérebro limitado. [DJ]
4. Abstração serve para criar um nível onde se pode ser absolutamente preciso, não para ser vago. [DJ]
5. Prefira linguagens e ferramentas modestas e sistemáticas a "monstruosidades barrocas". [DJ] O Akita vê Ruby/Python como exemplos. [A]
6. Automatize toda tarefa manual repetitiva (ex.: "next, next, next" para empacotar versão) com script. [A]
7. Não espere bala de prata: ferramentas melhores só liberam para atacar problemas mais difíceis. [DJ/A]
8. Seja "burro e preguiçoso": não se ache sábio (continue pesquisando) e automatize o repetitivo. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Fábrica de software e barateamento da mão de obra sucateiam a profissão | Corta pesquisa e inovação | 2010 | Debate atual (agora também com IA) [C] |
| Dijkstra foi praticamente pioneiro do test-first | Prova antes do programa | 2010 | Analogia livre; Dijkstra falava de prova formal (o próprio Akita admite) |
| Talento é pré-requisito; depois, milhares de horas de prática real | — | 2010 | Opinião |
| Programadores histéricos sem debugger no editor | Deveriam evitar bugs | 2010 | Exagero; debugger continua ferramenta útil [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Práticas XP (TDD, par, CI, testes de regressão/aceitação) | Prevenir bugs | Sempre que possível | — | — | Atuais |
| Ruby, Python | Linguagens "modestas" de alto nível | Apps gerais | — | Qualquer | Atuais |
| Scripts de automação | Eliminar trabalho manual | Build, deploy, empacotamento | — | Qualquer | Atual (CI/CD) [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "corrige esse bug rápido", ele corrigiria com um teste que reproduz o bug primeiro. [A/D]
- Se a LLM gerar uma solução engenhosa e difícil de ler, ele pediria a versão simples. [DJ/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** praticamente tudo.
- **Concordo em parte:** Ruby/Python como "linguagens modestas" — Dijkstra provavelmente discordaria (dinâmicas, cheias de recursos); a leitura do Akita é livre. [C]
- **Complemento:** "sem bala de prata" vale para LLMs: geram código rápido, mas o gargalo passa a ser especificar, revisar e testar. [C]

## Termos explicados para o PM
- **Crise do software:** termo dos anos 60/70 para projetos atrasados, caros e cheios de bugs; ainda atual.
- **TDD:** escrever o teste antes do código.
- **Abstração:** dar nome a um conceito para esconder detalhes e raciocinar num nível mais alto.
- **Bala de prata:** solução mágica que resolveria tudo (não existe).

## Ligações
- [Tradução] O que faz um bom programador? — https://akitaonrails.com/2009/07/23/tradu--o-o-que-faz-um-bom-programador/
- Tradução: Scrum Flácido — https://akitaonrails.com/2009/02/03/tradu-o-scrum-fl-cido/
