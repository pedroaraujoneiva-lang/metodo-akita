# Saindo do Pivotal Tracker para o Fulcrum. Bom o Suficiente.

- **Fonte:** https://akitaonrails.com/2016/08/10/saindo-do-pivotal-tracker-para-o-fulcrum-bom-o-suficiente/
- **Data:** 10/08/2016 · **Tipo:** ensaio (gestão ágil + troca de ferramenta)
- **Situação em 2026:** Atemporal na parte de gestão (backlog, estimativa como proporção, velocity); a parte de ferramenta é Obsoleta (o Pivotal Tracker foi encerrado pela Broadcom em 2025 — conferir data exata).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Quem administra a velocity administra o projeto: backlog completo e priorizado, toda story estimada como proporção, sprints de tamanho fixo, bugs sem pontos, e o total de pontos dividido pela velocity dá a data provável de término.

## Quando a LLM deve consultar este cartão
- Organizar o backlog de um projeto do PM e decidir o que entra na próxima entrega.
- Responder "quando fica pronto?".
- Escolher ferramenta de gestão de tarefas (Trello, Jira, Linear, GitHub Projects).
- Lidar com mudança de ideia do PM depois de algo pronto.

## Regras práticas
1. Comece o projeto com o backlog mais completo possível, em ordem de prioridade, mesmo sabendo que faltam detalhes. [A]
2. Uma story precisa ter detalhe suficiente para qualquer dev do time implementar; se não tiver, marque como "bloqueada" e ninguém toca até o dono do produto completar. [A]
3. Estime todas as stories, inclusive as bloqueadas. A unidade não importa: é proporção (tamanho 2 ≈ metade do 4). [A]
4. Não perca tempo com consenso de estimativa ou fórmulas; em projetos longos, se tudo fica abaixo de 5 pontos, a velocity dilui os erros. Dá até para estimar tudo como 1. [A]
5. Sprints com duração fixa (ele sugere 1 semana de 5 dias, até 8 h por dia), para reavaliar com frequência. [A]
6. Bugs não ganham pontos: eles devem derrubar a velocity, porque são sinal de entrega mal feita. [A]
7. Data de término ≈ total de pontos restantes ÷ velocity. Use isso para cortar, simplificar ou repriorizar com antecedência. [A]
8. Mudança de ideia depois de implementado não é bug: vira story nova, com custo novo. "Não existe almoço grátis." [A]
9. Lista de desejos ("Ice Box") nunca é implementada até o dono do produto mover para o backlog. [A]
10. Não tente aumentar a velocity artificialmente; detalhe, simplifique ou corte stories. [A]
11. Leia os sintomas: muitas stories bloqueadas ou sem aceite = dono do produto ausente; velocity oscilando = stories mal escritas ou time desconcentrado; muitos bugs = falta de testes automatizados. [A]
12. Se o time é pequeno e pode pagar, pague a ferramenta pronta; auto-hospedar só se o objetivo for controle dos dados. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Tracker é superior a Trello e "listas de tarefas glorificadas" | Tem os 4 pilares: stories, estimativa, sprints, velocity | 2016 | O critério dos 4 pilares vale; a ferramenta acabou [C] |
| Estimativa não é previsão; não existe estimativa "correta" | É chute de calibre grosso | Atemporal | Sim |
| Monte Carlo, Six Sigma, Kanban "não importam" | Software é mundo de Pareto, não de Gauss: partes não são independentes | 2016 | Em parte (ver crítica) |
| Única responsabilidade do Product Owner é o retorno do investimento | Custo = pontos ÷ velocity | Atemporal | Sim, como foco |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Pivotal Tracker | Gestão ágil com velocity | — | — | SaaS | Encerrado (2025) [C] |
| Fulcrum / Central (fork da Codeminer 42) | Clone open source (Rails, AGPL) do Tracker | Quem quer controle dos dados | Time pequeno | Auto-hospedado | Sem manutenção ativa provável — conferir [C] |
| Trello | Quadro de cartões | Lista simples | Quando precisa de velocity | SaaS | Atual |
| Alternativas atuais [C] | Linear, Jira, GitHub Projects, Shortcut | Escolha a que tenha os 4 pilares | — | SaaS | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "quando fica pronto?", ele mediria a velocity de 2–3 sprints e dividiria o backlog por ela, sem prometer data exata. [A]
- Se o PM mudar de ideia sobre algo já entregue, ele criaria uma story nova e mostraria o impacto na data. [A]
- Se o PM quiser uma ferramenta de gestão, ele exigiria os 4 pilares e pagaria uma pronta se o time for pequeno. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** estimativa como proporção; velocity como régua; bugs sem pontos; mudança vira story nova.
- **Concordo em parte:** descartar Monte Carlo. Previsão por simulação sobre o histórico de entregas (throughput) é justamente uma forma de lidar com distribuição não normal; não contradiz a lógica dele. [C]
- **Concordo em parte:** backlog "o mais completo possível" no início. Em produto novo e incerto, um backlog curto e revisto a cada semana evita detalhar o que será cortado. [C] (Ele mesmo diz que o nível de detalhe não importa, só a visão do "minimamente completo".)
- **Contexto PM solo + LLM:** com a LLM como programadora, a velocity muda muito de uma tarefa para outra; use a régua para prioridade e corte, não como promessa. [C]

## Termos explicados para o PM
- **Story (história):** uma funcionalidade descrita do ponto de vista de quem usa ("como cliente, quero...").
- **Story points:** tamanho relativo de uma story, não horas.
- **Sprint:** período curto e fixo de trabalho (ex.: 1 semana).
- **Velocity:** quantos pontos o time entregou de verdade numa sprint.
- **Product Owner:** quem decide o que entra e em que ordem (é o seu papel).
- **Bikeshedding:** discutir detalhes irrelevantes enquanto o importante fica parado.
- **Gauss x Pareto:** Gauss é a curva de sino (eventos independentes, há "média"); Pareto é o 80/20, onde poucos itens concentram quase todo o efeito.

## Ligações
- Estimativas São Promessas - Uma Metáfora Melhor (2017): https://akitaonrails.com/2017/06/26/estimativas-sao-promessas-uma-metafora-melhor/
- Desmontando o #NoEstimates (2013): http://www.akitaonrails.com/en/2013/10/07/off-topic-desmontando-o-noestimates/
- Migrando para o GitLab (2016): https://akitaonrails.com/2016/08/03/migrando-para-o-gitlab-sim-vale-a-pena/
