# [Akitando] #120 - Discutindo Gestão

- **Fonte:** https://akitaonrails.com/2022/06/13/akitando-120-discutindo-gestao/ · vídeo https://www.youtube.com/watch?v=2tpshOTtleM
- **Data:** 13/06/2022 · **Tipo:** transcrição Akitando #120 (ensaio)
- **Situação em 2026:** Atemporal · princípios de gestão de projetos e pessoas que não dependem de ferramenta; algumas referências (Peopleware, PMBOK) são antigas, como ele mesmo admite.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Gestão é decidir na hora certa com informação incompleta, priorizar recursos escassos e gerenciar expectativas; gerenciar projetos é, na verdade, gerenciar pessoas, e software não se especifica como uma fábrica: o código é a especificação.

## Quando a LLM deve consultar este cartão
- O PM pedir mais escopo no mesmo prazo, ou "dá para fazer igual ao app X em um mês?".
- Definir prazo, orçamento, prioridades e o que cortar.
- Decidir sobre estimativas, tamanho de tarefas e duração de sprints.
- Escolher métricas de acompanhamento (e evitar as ruins).
- Organizar comunicação: o que vai por chat, e-mail ou reunião.
- Decidir se terceiriza um projeto novo.
- Explicar ao PM qual é o papel dele × o do programador.

## Regras práticas
1. Fixe data final e orçamento, liste os objetivos em ordem de prioridade, trate qualidade como requisito, e só então encaixe o escopo que couber. Normalmente não cabe tudo: corte escopo, não qualidade. [A]
2. Escopo, tempo e custo são uma trindade; a quarta variável invisível é a qualidade. Espremer escopo em pouco tempo e custo derruba a qualidade e empurra problemas para a operação. [A]
3. Não resolva atraso com hora extra como rotina: funciona por poucos dias de emergência; como hábito vira bola de neve de coisa malfeita. "Projeto atrasa um ano um dia de cada vez." [A]
4. Saiba dizer não, mas escolha as batalhas: lute as que pode ganhar agora e espere condições melhores para as outras. [A]
5. Projeto tem começo, meio e fim; sem objetivo e data final é operação. Cancele cedo um projeto cujas premissas se mostraram erradas. [A]
6. Estimar não é prever. Quebre tarefas em tamanhos parecidos: se a menor é meio dia, a maior não passa de 2 ou 3 dias; maior que isso é épico e deve ser dividido. Backlog + acompanhamento por sprint basta. [A]
7. Sprints de 1 semana, no máximo 2. Mais que isso esconde problemas, como reuniões demais. [A]
8. Não meça produtividade por código entregue. O maior problema de produtividade é desperdício (reuniões, interrupções). [A]
9. Cuidado com métricas que criam incentivo errado (ex.: premiar bugs corrigidos incentiva criar bugs). As pessoas seguem o caminho de menor esforço. [A]
10. Comunicação: diga o objetivo direto ("virar 15 graus a bombordo"). Resolva por e-mail o que der; reunião só para bater o martelo quando a discussão travou. Chat é para urgência real; se tudo é alerta vermelho, nada é. [A]
11. Se tudo é prioridade, nada é prioridade. Gerenciar é escolher prioridades e cortar. [A]
12. Avise os interessados (stakeholders) dos problemas cedo; erro descoberto cedo ainda tem conserto. [A]
13. Projeto novo com equipe ocupada: não entregue tudo a uma terceirizada. Coloque seus seniores liderando e os terceiros abaixo deles, como juniores, para o conhecimento ficar em casa. [A]
14. Monte equipes mistas (seniores + juniores) e rotativas; só seniores é desperdício, só juniores é desastre. [A]
15. Não copie processos de Netflix/Google sem o orçamento e as pessoas deles. [A]
16. Não monitore funcionário com câmera ou software de digitação: ou confia, ou não contrata. [A]
17. Decisões técnicas (o "como") cabem a quem é técnico; um gestor não técnico precisa de um líder técnico (CTO, tech lead) em quem confie. [A] No nosso arranjo, o PM decide o "o quê" e as prioridades; a LLM propõe o "como" e explica as trocas. [D]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Certificados (PMP, MBA) não fazem um bom gestor | São caixa de ferramentas; gestão se aprende na prática | 2022 | Sim |
| PMBOK vale como vocabulário básico | Evita reinventar a roda | 2022 | Sim |
| Software é jazz, não fábrica nem orquestra | O compilador é o operário; o programador é arquiteto | 2022 | Sim |
| É impossível especificar software com precisão antes de codar | Quanto mais preciso, mais vira o próprio código | 2022 | Sim; com LLMs, especificação escrita ganhou peso, mas o ponto continua [C] |
| Low-code/no-code funciona em domínio padronizado (ERP, WordPress) | O grosso já está pronto, sobra customização | 2022 | Sim |
| Gestor que não foi programador não ganha respeito da equipe técnica | Soldado não respeita general que não lutou | 2022 | Opinião forte; vale como alerta [D] |
| Motivação é intrínseca; gestor no máximo não desmotiva | Motivação externa é efeito passageiro | 2022 | Sim |
| Startups que só queimam dinheiro geram gente fraca | Sem escassez não se aprende a decidir | 2022 | Opinião |
| Só profissional "nível A" contrata outro nível A | Quem não é bom não reconhece bom | 2022 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Scrum (backlog, sprint, burndown) | Acompanhar trabalho em ciclos | Sempre que houver equipe | Como burocracia com reuniões longas | — | Atual |
| Slack/chat | Urgências | Alerta real | Para tudo | — | Atual |
| Balanced Scorecard | Métricas financeiras + não financeiras | Visão de empresa | — | — | Atual |
| Low-code/no-code | Integrar peças prontas | Domínios padronizados | Produto novo e específico | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "um chat igual ao do Facebook em um mês", ele responderia que "igual" custa o que o Facebook pagou; e proporia a versão mínima que cabe no prazo. [A/D]
- Se o PM quiser adicionar funcionalidade sem mudar o prazo, ele pediria para tirar outra de igual tamanho. [D]
- Se o PM pedir estimativa de algo grande, ele quebraria em tarefas de no máximo 2 a 3 dias antes de estimar. [A]
- Se o PM sugerir uma métrica de produtividade (linhas, tarefas fechadas), ele apontaria o incentivo perverso. [A]
- Se surgir um problema grave, ele avisaria o PM na hora, não no fim. [A]
- Se o PM quiser terceirizar, ele manteria alguém da casa no comando técnico. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** fixar prazo e custo e variar escopo; tarefas pequenas; métricas com cuidado; comunicação direta; cortar reuniões.
- **Concordo em parte:** "gestor não técnico nunca será respeitado". No arranjo PM + LLM, o PM não precisa ser técnico se aceitar que o "como" fica com o técnico e cobrar explicações das trocas.
- **Concordo em parte:** a história de que o contrato Microsoft–IBM saiu porque a mãe de Bill Gates era amiga do CEO da IBM é uma simplificação popular; a relação existia (ela conhecia o presidente da IBM por um conselho beneficente), mas o peso no contrato é debatido. Precisa conferir.
- **Discordo / alternativa:** "tudo por e-mail". Em 2026, equipes remotas usam bem chat assíncrono com threads e documentos escritos; o princípio dele (evitar interrupção, ir direto ao ponto) é o que importa, não o canal.

## Correções
| No original | Correto |
|---|---|
| "burn out chart" | burndown chart (gráfico de trabalho restante) |
| Totus | TOTVS |
| Peopleware, do Tom DeMarco | de Tom DeMarco e Timothy Lister |
| "mau definido", "mau entendidos" | mal definido, mal entendidos |

## Termos explicados para o PM
- **Stakeholder:** cada parte interessada no projeto (financeiro, marketing, suporte, cliente).
- **PO (Product Owner):** gerente responsável também pelo retorno do investimento (ROI) do produto.
- **Épico:** tarefa grande demais, que precisa ser dividida.
- **Burndown chart:** gráfico que mostra quanto trabalho falta no sprint.
- **Knowledge worker:** trabalhador do conhecimento; faz tarefas não rotineiras, como programar.
- **Firewall da equipe:** o gestor que filtra pressões externas para a equipe trabalhar.

## Ligações
- [Akitando] #119 - Rant: Aprendizado na Beira do Caos: https://akitaonrails.com/2022/05/30/akitando-119-rant-aprendizado-na-beira-do-caos-rated-r/
- [Akitando] #130 - Rant: Projetos, TESTES e Estimativa: https://akitaonrails.com/2022/10/25/akitando-130-rant-projetos-testes-e-estimativa-rated-r/
