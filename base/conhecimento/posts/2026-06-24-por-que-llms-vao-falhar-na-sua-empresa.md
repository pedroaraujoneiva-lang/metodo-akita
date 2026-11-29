# Por que LLMs vão falhar na Sua Empresa?

- **Fonte:** https://akitaonrails.com/2026/06/24/por-que-llms-vao-falhar-na-sua-empresa/
- **Data:** 24/06/2026 · **Tipo:** ensaio (declaradamente especulativo)
- **Situação em 2026:** Atual · trata do processo de trabalho com LLM, exatamente a relação PM + programador-LLM.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
LLM falha nas empresas porque entra num processo de gente treinada a não decidir; o conserto não é spec maior, é ciclo curto no mesmo dia (PO + programador com LLM, depois QA, depois Tech Lead), com decisão perto do resultado e código descartável.

## Quando a LLM deve consultar este cartão
- Organizar o trabalho entre o PM e o agente: tamanho dos passos, quando revisar, quando testar.
- PM pede para escrever uma especificação enorme antes de começar.
- PM hesita em descartar código ou protótipo.
- Explicar por que a IA "gera lixo mais rápido".

## Regras práticas
1. Não dependa de prompt de uma linha ("faça um clone do Uber") nem de spec de 20 páginas; trabalhe em prompts pequenos, um passo de cada vez, vendo o resultado em tempo real com o PO/PM. [A]
2. Antes de implementar, deixe claro: objetivo real, como melhora o produto, qual métrica muda, que troca está sendo aceita, o que não pode quebrar, quais casos tristes testar. Se o PM não souber, pergunte. [A lista · D "pergunte"]
3. Ciclo curto no mesmo dia: decidir → implementar fatia funcional → testar (inclusive casos de erro e regressão) → revisar design/segurança/performance/documentação → ajustar. [A]
4. Jogue código fora sem culpa: com LLM errar é barato. Faça protótipos e provas de conceito em branches descartáveis, compare caminhos, documente o aprendizado e dê `git reset`. [A]
5. Spec escrita por quem não entende a decisão só documenta a covardia; o agente executaria melhor uma decisão ruim. Resolva a decisão primeiro. [A]
6. Para adotar LLM num time, reserve uma ou duas semanas sem entrega planejada para treinar o processo novo; dar tokens na segunda-feira e esperar milagre queima orçamento. [A]
7. O papel do QA é transformar comportamento esperado em verificação enquanto o contexto está quente; o do Tech Lead é cortar complexidade enquanto é barato mudar. [A]
8. Use a LLM como ferramenta de execução e investigação, não para desligar o cérebro. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| A maioria foi treinada a não decidir | sem sofrer consequência, não aprende a decidir | ideia dele desde 2019 (Akitando #63, #51) | Sim |
| Agile virou burocracia | backlog = consenso de menor resistência; resultado longe da decisão; sem kaizen | — | Opinião recorrente |
| LLM move o gargalo | codar deixou de ser o elo fraco; agora é decidir, explicar, testar, revisar | 2026 | Sim |
| Spec-driven é melhor que one-shot, mas ainda errado | não toca o problema central | — | Opinião |
| Jogue fora o ritual de sprint como unidade central | ciclo deve caber no dia | especulação declarada | Hipótese |
| IA é espelho | amplifica a falta de direção | recorrente | Sim |
| Caso Uber queimando orçamento de IA em 4 meses | consumo de tokens sem valor claro | Forbes, mai/2026 | Fato citado |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Git (branches, reset) | Experimentar e descartar | Sempre, em protótipos | — | Qualquer | Atual |
| Claude Code | Agente de código | — | Sem processo, vira gasto | — | Atual |
| Scrum | Processo ágil | — | Como ritual burocrático | — | Ele critica |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "escreve a especificação completa primeiro", ele proporia construir uma fatia pequena agora e ajustar junto. [A]
- Se o protótipo não serviu, apaga e registra o que aprendeu; não "aproveita" código ruim por apego. [A]
- Se o PM não sabe qual métrica a funcionalidade muda, a decisão ainda não está pronta para virar código. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** ciclo curto, decisão perto do resultado, código descartável; serve perfeitamente para PM + LLM.
- **Concordo em parte:** "jogar fora o sprint" funciona em times pequenos e produtos internos; em empresas com contratos, compliance ou vários times dependentes, algum planejamento de prazo continua necessário. [C]
- **Discordo / alternativa:** spec não é inútil: uma spec curta de objetivo + restrições + critérios de aceite, escrita pelo PM e refinada no ciclo, combina com o modelo dele. [C]

## Termos explicados para o PM
- **Spec-driven development:** escrever especificação detalhada antes de mandar o agente implementar.
- **PRD:** documento de requisitos de produto.
- **PO (Product Owner):** quem decide o que o produto deve fazer (papel parecido com o do PM aqui).
- **QA:** garantia de qualidade, quem testa.
- **Tech Lead:** programador sênior que cuida do desenho técnico.
- **Kaizen:** melhoria contínua com base no resultado das decisões.
- **Caminho feliz / casos tristes:** uso normal sem erro / situações de erro e borda.

## Ligações
- Akitando #63 Não Terceirize Suas Decisões: https://akitaonrails.com/2019/10/09/akitando-63-nao-terceirize-suas-decisoes-a-licao-mais-importante-da-sua-vida/
- Akitando #51 Esqueça Metodologias Ágeis: https://akitaonrails.com/2019/06/18/akitando-51-esqueca-metodologias-ageis-rated-r/
- Cartão 2026-09-22 "Parem de inventar desculpas e façam mais deploy" (mesma linha).
