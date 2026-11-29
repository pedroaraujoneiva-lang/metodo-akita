# LLM Benchmark: Devo usar o que tem nota maior?

- **Fonte:** https://akitaonrails.com/2026/07/19/llm-benchmark-devo-usar-o-que-tem-nota-maior/
- **Data:** 19/07/2026 · **Tipo:** ensaio (metodologia)
- **Situação em 2026:** Atemporal · é sobre como ler qualquer benchmark de LLM; os números citados são exemplos de jul/2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
A nota é do projeto gerado, não do modelo; acima de 90 é um cluster sem hierarquia real; use ranking para descartar grupos ruins e achar candidatos, depois escolha por custo, velocidade, harness e pelos defeitos que você aceita, e para decisão que vale dinheiro rode seu próprio teste.

## Quando a LLM deve consultar este cartão
- PM pergunta "qual é o melhor modelo?" ou mostra um ranking.
- Escolher entre modelos de topo.
- Montar um teste próprio para comparar modelos numa tarefa do projeto.

## Regras práticas
1. Leia o topo como cluster: diferenças de poucos pontos acima de 90 são ruído (o mesmo Fable 5 fez 94 e 93 em runs seguidos). [A]
2. A diferença entre tiers (A vs C) é real; dentro do tier, não. Primeiro escolha o grupo, depois discuta custo, velocidade, assinatura, harness, preferência. [A]
3. Resultado = modelo + prompt + harness + contexto + tools + snapshot + execução + auditoria. Não atribua tudo ao modelo. [A]
4. Leia os defeitos, não só a nota: se seu sistema não usa cookie nem Docker, algumas deduções são irrelevantes; se usa, são decisivas. [A]
5. Se a decisão vale dinheiro ou risco de produção: troque o prompt por uma tarefa parecida com a sua, rode cada modelo mais de uma vez, faça revisão cega, meça tempo, custo e trabalho humano restante. [A]
6. Desconfie de quem publica só o gráfico; benchmark sério publica prompt, código, logs, critérios e correções. [A]
7. Considere eficiência: versões novas podem gastar menos tokens e tempo com a mesma qualidade (GPT 5.4 → 5.6: metade dos tokens; Opus 4.8: 15% menos que 4.7). [A]
8. Benchmark com teto (tarefa pequena saturada) não distingue modelos de capacidade maior; "pode ser modelo demais pra prova". [A]
9. Não terceirize a decisão técnica a um ranking, influencer ou ao próprio Akita. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Opus chegou ao platô deste benchmark no 4.7 | 4.8 refinou eficiência; Fable não extraiu diferença | hipótese dele | Hipótese |
| GPT 5.4 colocou a família no platô; 5.5/5.6 trabalharam eficiência | tokens caíram quase pela metade | chute declarado | Hipótese |
| Até a auditoria tem bugs | GPT 5.5 96→85 após reauditoria; erros antigos de "alucinação" que eram APIs válidas | — | Sim (postura) |
| Não existe "o melhor LLM" absoluto | cada benchmark testa uma parte (SWE-bench, Terminal-Bench, arena, o dele) | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| llm-coding-benchmark | Base para seu próprio teste | Decisões caras | — | GitHub | Atual |
| SWE-bench, Terminal-Bench, arenas | Outros benchmarks | Localizar grupos | Como verdade absoluta | — | Atual |
| DeepClaude, Kimi Code CLI, OpenCode | Harnesses que mudam a nota | — | — | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "o 1º lugar é o melhor?", ele diria: está no cluster; escolha pelo seu contexto. [A]
- Se a escolha do modelo for crítica para o produto, ele mandaria rodar um teste próprio, várias vezes, com revisão cega. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** totalmente; é a forma correta de ler benchmarks.
- **Concordo em parte:** nada.
- **Discordo / alternativa:** nada.

## Termos explicados para o PM
- **Cluster:** grupo de resultados próximos demais para ordenar com confiança.
- **Não determinístico:** a mesma pergunta pode gerar respostas diferentes.
- **Greenfield:** projeto novo, do zero.
- **Efeito de teto:** quando a prova é fácil demais para separar os melhores.
- **Compaction:** resumo automático do contexto quando a conversa fica longa.

## Ligações
- Parte 2 (variância): https://akitaonrails.com/2026/04/18/llm-benchmarks-parte-2-multiplos-modelos/
- Primeiro benchmark: https://akitaonrails.com/2026/04/05/testando-llms-open-source-e-comerciais-quem-consegue-bater-o-claude-opus/
