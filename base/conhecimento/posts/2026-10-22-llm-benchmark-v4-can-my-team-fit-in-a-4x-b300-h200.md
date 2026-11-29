# LLM Benchmark v4: meu time cabe em 4x B300/H200?

- **Fonte:** https://akitaonrails.com/2026/10/22/llm-benchmark-v4-can-my-team-fit-in-a-4x-b300-h200/
- **Data:** 22/10/2026 · **Tipo:** benchmark (concorrência e custo)
- **Situação em 2026:** Atual · método de dimensionamento (SLO, p95, custo por usuário confortável) é durável; preços e modelos são de out/2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Dimensione infraestrutura de LLM por usuários **confortáveis** (TTFT ≤ 2 s e TPOT ≤ 20 ms para ≥ 95% das requisições), não por throughput ou mediana: o DeepSeek V4.1 Flash atende 32 em 4x B300 (US$ 1,13/usuário/h) e só 8 em 4x H200 (US$ 1,80); infra própria só fecha conta a partir de ~30 pessoas simultâneas ou por exigência de dados.

## Quando a LLM deve consultar este cartão
- A empresa do PM pergunta se monta servidor de IA para o time.
- Dimensionar qualquer serviço com SLO de latência (vale além de LLM).
- Comparar aluguel (Runpod, AWS, Azure), compra (DGX Station/Spark) e assinatura (Claude/Codex).
- Calcular TCO, depreciação e ponto de equilíbrio.

## Regras práticas
1. Defina conforto por SLO e percentil alto: TTFT ≤ 2 s, TPOT ≤ 20 ms (≥ 50 tok/s por stream), com ≥ 95% das requisições cumprindo. "A mediana ficou boa" engana; a cauda (p99) destrói a experiência. [A]
2. Throughput agregado alto não é capacidade interativa: a H200 fazia 2.506 tok/s agregados com p99 de TTFT de ~51 s em N=256. [A]
3. Escolha hardware pela arquitetura do KV cache e pelo prefill, não pela contagem de parâmetros: um modelo de 510 GB e outro menor empataram em 8 usuários por motivos opostos (prefill × KV a 97%). [A]
4. Meça requisições, não invente pessoas: sem multiplicador medido de duty-cycle, não diga que 1 stream = 2–3 devs. [A]
5. Infra própria começa a fazer sentido (sem ser vaidade) com ~30 pessoas concorrentes, pod desligado fora do expediente, dados que não podem sair e um modelo que entrega. Abaixo disso, API. [A]
6. Nunca deixe pod ligado 24/7 sem carga: "o pod cobra dormindo" (US$ 810/dev/mês vs US$ 198 no expediente). [A]
7. Hiperescalares custam muito mais pela mesma capacidade (AWS B300 ~1,8x; Azure H200 ~3x a Runpod); só use por compliance, procurement ou residência de dados. [A]
8. Comprar só se paga com uso diário por anos: DGX Station GB300 (~US$ 130 mil) se paga em ~20 meses contra aluguel no expediente; campanha curta → alugue. No Brasil, impostos e câmbio afastam ainda mais o break-even. [A]
9. Considere risco operacional do aluguel: o saldo zerou, o pod morreu num autotune e não havia B300 disponível na recarga. [A]
10. Some a hora de sysadmin na conta antes de assinar o pod. [A]
11. Planos de assinatura (Claude/Codex, ~US$ 200/mês) não são ilimitados e não cobrem automação/CI; a comparação é de preço, não de carga. [A]
12. "Caber não é servir": modelo que cabe na memória pode deixar pouco KV cache e atender poucos usuários. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| B300 ganha por pessoa mesmo custando 2,5x | 32 vs 8 usuários confortáveis | out/2026 | Sim |
| Neoclouds ganham dos hiperescalares no preço | Tabela Runpod × AWS × Azure | out/2026 | Sim (ordem de grandeza) |
| DGX Spark é boa para modelos pequenos/médios e classificadores | 128 GB, 273 GB/s; Flash-Next é o melhor para ela | out/2026 | Sim |
| "Hardware grande não é resposta pra pergunta pequena" | Conte usuários concorrentes reais primeiro | Atemporal | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `vllm bench serve` | Teste de carga com concorrência crescente | Dimensionar servidor LLM | — | Linux | Atual |
| 4x B300 (Runpod, US$ 36/h) | 32 usuários confortáveis com DeepSeek V4.1 Flash | Time ≥ 30 | Time pequeno | Nuvem | out/2026 |
| 4x H200 (Runpod, US$ 14,36/h) | 8 usuários; sem FP4 nativo | — | Concorrência alta | Nuvem | out/2026 |
| AWS p6-b300 / Azure ND H200 v5 | Mesma infra em hiperescalar | Compliance/região | Só preço | Nuvem | out/2026 |
| DGX Station GB300 (748 GB unificada) | Comprar máquina para modelos grandes | Uso diário por anos | Campanha curta | Desktop | out/2026 |
| DGX Spark | Modelos pequenos/médios | Classificadores, Flash-Next | Modelos >128 GB | Desktop | out/2026 |
| MLA (Multi-head Latent Attention) | KV eficiente do DeepSeek | — | — | — | Atual |

## Receitas e comandos
Teste de concorrência [A]: `vllm bench serve` contra localhost, entrada 8.000 tokens / saída 800, subindo N por degraus; aprovar o maior N em que ≥ 95% das requisições têm TTFT ≤ 2 s e TPOT ≤ 20 ms.
Custo por usuário [A]: preço/hora do pod ÷ N confortável. Por dev/mês no expediente: preço/hora × 176 h ÷ N.
Break-even de compra [A]: preço ÷ 36 meses (depreciação) vs custo mensal de aluguel.

## Como o Akita decidiria (heurísticas)
- Se a empresa do PM (dezenas de pessoas, uso intermitente) pedir servidor de IA, ele tenderia a API/assinatura. [A]
- Se houver 30+ devs simultâneos e dados sigilosos, 4x B300 em neocloud com DeepSeek V4.1 Flash, desligando à noite. [A]
- Se alguém mostrar "throughput de X tok/s", ele perguntaria pelo p95/p99 de latência. [A/D]
- Ao dimensionar qualquer sistema, ele mediria com SLO e percentil, não mediana. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o método (SLO + percentil + custo por usuário confortável) é o certo para qualquer serviço interativo.
- **Concordo em parte:** "1 stream ativo por dev o dia todo" é premissa que ele mesmo chama de otimista para capacidade; a carga real de agentes é em rajadas, o que pode aumentar a capacidade efetiva, mas também gera picos. [A/D]
- **Discordo / alternativa:** para uma empresa de médio porte no Brasil, raramente haverá 30 devs simultâneos; a decisão quase sempre será API com contrato que garanta não-treinamento nos dados. [C]

## Termos explicados para o PM
- **TTFT:** tempo até o primeiro pedaço da resposta aparecer.
- **TPOT:** tempo para gerar cada token seguinte.
- **SLO:** meta de nível de serviço (ex.: "95% das respostas começam em até 2 s").
- **p95/p99:** o tempo que 95%/99% das requisições não ultrapassam; mostra os piores casos.
- **Prefill:** fase em que o modelo lê o prompt inteiro antes de responder.
- **TCO:** custo total de ter algo (compra + energia + administração).
- **Break-even:** ponto em que comprar fica mais barato que alugar.
- **Neocloud / hiperescalar:** provedores de GPU especializados (Runpod) × gigantes (AWS, Azure).

## Ligações
- Os top LLMs open source numa B300 — https://akitaonrails.com/2026/10/19/llm-benchmark-v4-os-top-llms-open-source-numa-b300/
- Open source que só cabe em 4x B300 — https://akitaonrails.com/2026/10/22/llm-benchmark-v4-open-source-que-so-cabe-em-4x-b300/
- O veredito de open source — https://akitaonrails.com/2026/10/22/llm-benchmark-v4-o-veredito-de-open-source-ate-out-2026/
