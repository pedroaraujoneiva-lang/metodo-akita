# Novo competidor do Qwen 3.8 27bi: Inkling 2 Mini

- **Fonte:** https://akitaonrails.com/2026/11/27/novo-competidor-do-qwen-3-8-27bi-inkling-2-mini/ · repositório https://github.com/akitaonrails/llm-opensource-benchmark
- **Data:** 27/11/2026 · **Tipo:** benchmark
- **Situação em 2026:** Atual · **recomendação local mais recente do acervo** (27/11/2026): Qwen3.8 Flash-Next IQ3_S como titular na 5090; Inkling 2 Mini para hardware menor e iterações rápidas.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O Inkling 2 Mini (Thinking Machines Lab, Apache 2.0, MoE "em loop" de 26,4B com ~3,4B ativos, ~20 GB) empatou com o Qwen3.8 Flash-Next nos canários e fez 94,3 contra 98,4 no benchmark adversarial v3 de 18 tarefas, sendo 2,2x mais rápido e cabendo inteiro na VRAM; o Qwen continua titular para trabalho crítico (segurança, bugs latentes, multi-arquivo), e o Inkling vira a recomendação direta para quem não tem 5090 + muita RAM.

## Quando a LLM deve consultar este cartão
- Escolher modelo local para GPU de 24–32 GB, notebook de 32 GB ou Mac com memória unificada.
- Decidir entre um modelo rápido e um metódico conforme a tarefa (iteração rápida vs segurança).
- Entender por que um agente "declarou vitória cedo demais".
- Montar avaliação com testes escondidos e adversariais.

## Regras práticas
1. Na RTX 5090 com 64 GB+ de RAM, use o Qwen3.8 Flash-Next IQ3_S no Basalt como titular para trabalho pesado (98,4 no v3, 15 notas 100). [A]
2. Em GPU menor (24–32 GB) sem RAM para offload, notebook de 32 GB ou Apple Silicon de 32 GB+, use o Inkling 2 Mini (~20 GB, zero offload, TTFT 2,1 s na 5090, contexto de 1M). [A]
3. No Strix Halo, prefira o Qwen3.8 Flash-Next (Q2_0/IQ3_S): o loop de camadas do Inkling estoura a banda da LPDDR5X no decode (14–25 vs 47–65 tok/s). [A]
4. Combine os dois quando der: titular metódico para tarefas críticas e modelo rápido ao lado (roteador multi-modelo do Basalt) para iterações. [A]
5. Em segurança, CVEs latentes e apps multi-arquivo, desconfie do modelo que termina rápido demais: o Inkling encerrou a tarefa de CVE em 13 s e 5 chamadas (37,5) e o Qwen investigou 53 chamadas (75). Peça mais investigação ou segunda passada. [A/D]
6. Vigie loops de raciocínio em casos de borda: o Inkling chegou a gerar 377 mil tokens numa tarefa e estourar o timeout; ponha limites de tempo por tarefa. [A]
7. O motor importa tanto quanto o modelo: o Inkling foi de 110–154 tok/s no Strata para 250–346 no Basalt. [A]
8. Para separar modelos que saturam testes fáceis, use suítes escondidas e adversariais com peso maior em bordas (vazio, overflow, unicode, concorrência, entrada malformada) e travas de causa raiz, regressão e performance; testes que o próprio modelo escreve valem zero. [A]
9. Benchmarks de lançamento são marketing até você rodar no seu hardware e no seu tipo de tarefa. [A]
10. Modelos esparsos pequenos guardam menos "fatos do mundo" que densos maiores: o Inkling ganha em código, mas perde em tarefas de escritório/conhecimento amplo nos próprios números oficiais. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| O Qwen3.8 Flash-Next segue o melhor modelo local geral | 98,4 vs 94,3 no v3; vantagem onde dói (segurança, multi-arquivo) | 27/11/2026 | Sim (mais recente) |
| Inkling 2 Mini é segundo lugar muito próximo e 2,2x mais rápido | 34,1 vs 76,3 min | 27/11/2026 | Sim |
| Parâmetros totais ainda pesam em julgamento de segurança | Qwen 125B insiste mais e erra menos | 27/11/2026 | Sim |
| O loop de profundidade cobra caro em banda limitada | Strix: decode despenca | 27/11/2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Inkling 2 Mini (Thinking Machines Lab, Apache 2.0) | Modelo local de código, NVFP4/MXFP8, multimodal, 1M de contexto | GPU 24–32 GB, notebook 32 GB, Mac (MLX/Ollama) | Strix Halo; tarefas de segurança sem segunda passada | — | Novo (20/11/2026) |
| Qwen3.8 Flash-Next IQ3_S / Q2_0 | Titular local | 5090 + 64 GB RAM; Strix | Máquina sem RAM para offload | — | Atual |
| Basalt v0.5.7 | Motor Blackwell, pack `.basalt`, roteador multi-modelo | RTX 5090 | Não Blackwell | Linux/Windows | Atual |
| Strata 0.1.67–0.1.69 (CUDA/HIP) | Motor abrangente | Strix Halo, outras placas | — | — | Atual |
| OpenCode + bubblewrap | Harness e sandbox sem rede | Testes | — | Linux | Atual |
| benchmark-v3 (llm-coding-benchmark) | 18 tarefas adversariais em Python, Ruby, Go, Rust | Separar modelos que saturam canários | — | — | Atual |

## Receitas e comandos
Configuração de teste [A]: RTX 5090 com 4 GB reservados ao desktop; Strata `0.1.69` (pack `SQ-20`) e Basalt `v0.5.7` (pack `Inkling-2-Mini-NVFP4-MX8.basalt`); janela 131k; Strix Halo com GPU inteira (64 GB VRAM + 31 GB GTT), backend HIP.
benchmark-v3 [A]: sandbox sem rede, toolchains Python/Ruby/Go/Rust somente leitura, 900 s por tarefa; tarefas de depuração de causa raiz, refatoração segura, bordas, performance, segurança, bugs latentes (CVE, N+1, SQL), algoritmos e projetos multi-arquivo.

## Como o Akita decidiria (heurísticas)
- Se o PM tiver um notebook de 32 GB ou GPU média e quiser IA local, ele indicaria o Inkling 2 Mini. [A]
- Se o PM tiver 5090 + muita RAM, Qwen3.8 Flash-Next IQ3_S como principal e Inkling para iterações rápidas. [A]
- Se a tarefa for de segurança ou um sistema grande, ele usaria o modelo mais metódico, mesmo mais lento. [A]
- Se o agente encerrar rápido demais uma investigação, ele desconfiaria e pediria mais. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a combinação "titular metódico + reserva rápida" e a regra de desconfiar de vitória rápida em segurança são boas para qualquer fluxo com agentes.
- **Concordo em parte:** 18 tarefas, uma rodada no v3; diferenças de uma tarefa (37,5 vs 75) pesam muito na média.
- **Discordo / alternativa:** para o PM, modelos locais seguem sendo opcionais; nuvem é mais simples. Este modelo é posterior ao meu conhecimento (jun/2026); trate como relatado. [C]

## Termos explicados para o PM
- **Looped MoE:** modelo que reaproveita as mesmas camadas várias vezes por palavra, ganhando "profundidade" sem ocupar mais memória.
- **Offload:** parte do modelo fica na RAM do computador porque não coube na placa.
- **TTFT:** tempo até a primeira palavra da resposta.
- **Teste adversarial:** teste escondido feito para pegar casos difíceis e trapaças.
- **Timeout:** limite de tempo; passou, a tarefa é encerrada.
- **Apache 2.0:** licença aberta que permite uso comercial.

## Ligações
- LLM Benchmark: Quais as melhores LLMs open source pra hardware caseiro? — https://akitaonrails.com/2026/10/27/llm-benchmark-melhores-llms-open-source-hardware-caseiro/
- Strata com Qwen 3.8 Flash Next — https://akitaonrails.com/2026/10/22/melhor-llm-open-source-strata-com-qwen-3-8-flash-next/
- LLM Benchmark v4: open source nível consumidor — https://akitaonrails.com/2026/10/22/llm-benchmark-v4-open-source-nivel-consumidor-rtx5090-strix-halo-strata/
