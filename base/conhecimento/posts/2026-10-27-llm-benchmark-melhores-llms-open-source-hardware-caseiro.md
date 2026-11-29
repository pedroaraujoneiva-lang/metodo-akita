# LLM Benchmark: Quais as melhores LLMs open source pra hardware caseiro?

- **Fonte:** https://akitaonrails.com/2026/10/27/llm-benchmark-melhores-llms-open-source-hardware-caseiro/ · repositório https://github.com/akitaonrails/llm-opensource-benchmark
- **Data:** 27/10/2026 · **Tipo:** benchmark
- **Situação em 2026:** Atual · recomendação local mais recente do lote antes do Inkling (27/11): Qwen3.8 Flash-Next Q2_0 no Basalt numa RTX 5090.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para hardware caseiro, o melhor modelo é o que mantém qualidade suficiente na velocidade que deixa iterar: comparando quantizações do Qwen3.8 Flash-Next, o Q2_0 (2 bits) acertou tudo e foi o mais rápido (377–400 tok/s no motor Basalt numa RTX 5090, 223–259 no Strata), enquanto o Q4 nem coube.

## Quando a LLM deve consultar este cartão
- Escolher quantização e motor para rodar LLM local.
- O PM tem uma RTX 3090/4090/5090, Strix Halo ou pensa em RTX PRO 6000.
- Entender métricas de velocidade (prefill, TTFT, decode, TPOT, wall time) e não se enganar com números de cache.
- Montar um benchmark próprio com testes escondidos e sandbox.

## Regras práticas
1. Escolha a quantização pela combinação qualidade × velocidade no seu trabalho, não pela intuição "mais bits = melhor": num MoE com offload, mais bits ocupam memória e reduzem o cache quente. O Q4 travou a 5090 (OOM) e a Strix. [A]
2. Numa RTX 5090 (Blackwell), comece pelo Basalt; em Strix Halo, NVIDIA anterior a Blackwell ou outro hardware, use o Strata. [A]
3. Use Q2_0 no dia a dia; se o projeto for grande, a sessão passar de ~100K tokens ou o comportamento ficar estranho, repita o trabalho em IQ3_S antes de culpar o modelo (2 bits costuma sofrer primeiro em contexto longo e bases maiores). [A]
4. Separe as métricas: prefill (ler o prompt; depende de cálculo), TTFT (espera até a primeira palavra), decode (ritmo da geração; depende de banda), TPOT p50/p99 (regularidade), wall time (produtividade real). [A]
5. Não compare velocidade de continuação com cache (append) contra prefill frio: "seria fraude". [A]
6. Contexto máximo anunciado, contexto que cabe e contexto que continua rápido são três números diferentes. [A]
7. "Rodou" é métrica inútil: DeepSeek 2 bits a 17 tok/s na 5090 está fora da disputa para agente. [A]
8. Velocidade sem qualidade só faz errar mais rápido: meça as duas separadamente. [A]
9. Para benchmark confiável: testes escondidos que o modelo nunca vê, sandbox (Bubblewrap) sem rede, filesystem limitado, gateway local; repita (3 rodadas por combinação). [A]
10. Cuidado com falsos positivos do próprio harness (um `ps aux` mostrou caminhos do host e o detector puniu o modelo). [A]
11. gpu-unlock (3090/4090) acelera só o prefill em certos caminhos de Tensor Core; não cria VRAM nem banda. É hack com risco, exige Linux; não instale em workstation de produção sem ler o código. [A]
12. Não compre uma 4090 nova só para isso (24 GB, cara, unlock experimental); 3090 usada (ou duas) pode valer se você já tem ou acha barato, com 128 GB de RAM. [A]
13. Pense em concorrência separadamente: todos esses números são de um stream; para equipe, meça sessões simultâneas. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| A versão de 2 bits ganhou | 100 nas 6 rodadas difíceis, 7,2 min vs 12,1 do IQ3_S (Strata) | out/2026 | Sim, no escopo medido (Python pequeno, ≤85K) |
| RTX 5090 + Basalt + Q2_0 é o melhor equilíbrio caseiro | 377–400 tok/s, TTFT 4,9 s em 42K tokens | out/2026 | Sim |
| 5090 é a primeira configuração local que não o faz sentir que espera a máquina | Vs 159 tok/s que já o cansavam | out/2026 | Evolução da opinião do veredito (22/10) |
| Strix Halo serve para tarefas assíncronas | Quase 2 min de TTFT no prompt longo | out/2026 | Sim |
| RTX PRO 6000 só faz sentido se 96 GB resolvem um modelo que você precisa, ECC ou multiusuário | Mesma banda da 5090, 8x o preço | out/2026 | Sim |
| Esta régua não ranqueia Qwen contra Opus/GPT | Canários pequenos; outra escala | — | Sim (ressalva importante) |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Basalt (fork do Strata) | Motor especializado em Blackwell (CUDA 13, cc 12.0); pack `.basalt` único | RTX 5090 | Hardware não Blackwell | Linux ou Windows | Novo |
| Strata | Motor abrangente (CUDA, HIP/ROCm `hip-halo`) | Strix, NVIDIA antiga, outros | — | Linux/Mac/Windows | Atual |
| Qwen3.8 Flash-Next Q2_0 / IQ3_XXS / IQ3_S / UD-Q4_K_XL | Quantizações testadas (~62/71/78/104 GiB) | Q2_0 padrão; IQ3_S conservador | Q4 em 32 GB | — | Atual |
| OpenCode 2.1.4 | Harness do teste | — | — | Terminal | Atual |
| Bubblewrap (`bwrap`) | Sandbox sem rede | Rodar agente com segurança | — | Linux | Atual |
| gpu-unlock | Libera taxa total FP16/BF16 em 3090/4090 | Prefill longo, se já tem a placa | Produção; quem não lê o código | Linux, initramfs | Hack comunitário |
| systemd-oomd | Mata processos sem memória (matou o teste Q4) | — | — | Linux | Atual |
| RTX 3090 / 4090 / 5090 / PRO 6000; Strix Halo | Hardware comparado | Ver regras | — | — | Atual |

## Receitas e comandos
Configuração na 5090 com Strata [A]: 4 GiB de VRAM reservados ao desktop; KV `int8`; contexto 128K com 32K residentes na GPU; cache elástico de especialistas; especulação de 4 tokens com MTP. No Basalt: mesmo contexto 131.072, KV `int8`, reserva 4.608 MiB.
Strix Halo [A]: 64 GB reservados à GPU, GTT 31 GB; headless, GPU inteira para o modelo, 8 GiB de folga para KV.
Metodologia de velocidade [A]: prompt frio 4K; prompt frio "32K" (42.400 tokens); continuação com cache; 256 tokens gerados; medir TTFT, prefill, decode, VRAM, RAM, potência, temperatura.

## Como o Akita decidiria (heurísticas)
- Se o PM tiver RTX 5090: Basalt + Qwen3.8 Flash-Next Q2_0, com IQ3_S de reserva. [A]
- Se tiver 3090/4090: Q2_0 com Strata, medindo; não compre 4090 nova para isso. [A]
- Se tiver Strix Halo: Q2_0 para tarefas de fundo. [A]
- Se alguém anunciar "X tok/s", ele perguntaria: prefill ou decode? frio ou com cache? um stream ou vários? [A/D]
- Se o resultado for estranho com 2 bits, repetir com mais bits antes de concluir. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a disciplina de métricas e a regra "medir no seu trabalho" são excelentes; a ressalva de que a escala é diferente do v4 é honesta.
- **Concordo em parte:** "2 bits sem perda" vale para bases pequenas e ≤85K tokens; em projeto real maior, o risco cresce (ele mesmo avisa).
- **Discordo / alternativa:** para o PM, o principal valor deste cartão é saber como ler números de velocidade; a compra de hardware para LLM local raramente se justifica para quem não é dev. [C]

## Termos explicados para o PM
- **Quantização Q2/Q3/Q4:** quantos bits por número do modelo; menos bits = menor e mais rápido, com risco de perder qualidade.
- **Prefill / decode:** ler o pedido / escrever a resposta.
- **TTFT:** tempo até a primeira palavra.
- **Wall time:** tempo total real da tarefa.
- **Sandbox:** ambiente isolado onde o agente não pode mexer no resto da máquina nem acessar a rede.
- **Testes escondidos:** testes que o modelo não vê, para medir de verdade se resolveu.
- **OOM:** falta de memória.

## Ligações
- O veredito de open source (até out/2026) — https://akitaonrails.com/2026/10/22/llm-benchmark-v4-o-veredito-de-open-source-ate-out-2026/
- Strata com Qwen 3.8 Flash Next — https://akitaonrails.com/2026/10/22/melhor-llm-open-source-strata-com-qwen-3-8-flash-next/
- Meu time cabe em 4x B300/H200? — https://akitaonrails.com/2026/10/22/llm-benchmark-v4-can-my-team-fit-in-a-4x-b300-h200/
- Novo competidor do Qwen 3.8 27bi: Inkling 2 Mini — https://akitaonrails.com/2026/11/27/novo-competidor-do-qwen-3-8-27bi-inkling-2-mini/
