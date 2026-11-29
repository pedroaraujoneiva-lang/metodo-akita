# LLM Benchmark v4: os top LLMs open source numa B300

- **Fonte:** https://akitaonrails.com/2026/10/19/llm-benchmark-v4-os-top-llms-open-source-numa-b300/ · repositório https://github.com/akitaonrails/llm-coding-benchmark
- **Data:** 19/10/2026 · **Tipo:** benchmark
- **Situação em 2026:** Atual · ranking de modelos abertos médios (100–400B) e conta de self-host de out/2026; os números envelhecem rápido (meses).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Os melhores abertos que cabem numa B300 (GLM 5.3 Flash e Qwen3.8 Flash-Next com 92,5; Swift 1.5 27B com 88) estão um degrau abaixo da fronteira (100), mas alugar GPU para hospedá-los é mais caro e menos previsível que a API em nuvem do mesmo modelo; regra dele: comercial de ponta para o que não pode errar, API de modelo aberto para volume, placa própria só quando lei ou cliente exigem.

## Quando a LLM deve consultar este cartão
- O PM pergunta se vale hospedar um modelo de IA próprio (servidor/GPU alugada) ou usar API.
- Escolher modelo para agente de código pensando em custo × qualidade.
- Configurar vLLM ou servir modelo aberto (flags, parsers, quantização).
- Exigência de que o código ou dados não saiam da rede da empresa.

## Regras práticas
1. Para tarefa que não pode errar, use modelo comercial de ponta; para volume, API de modelo aberto; placa própria só quando lei ou cliente exigem. [A]
2. Antes de hospedar um modelo aberto, faça a conta: pod B300 ~US$ 9/h = US$ 218/dia (ligado ou ocioso); o ponto de equilíbrio contra a API foi ~6.500 rodadas/mês sustentadas. Dev sozinho ou time pequeno nem chega perto. [A]
3. Self-host só se justifica com: residência de dados obrigatória, checkpoint que nenhuma nuvem serve, carga sustentada de centenas de rodadas/dia, ou pesos fixos para reprodutibilidade. [A]
4. Se for hospedar, hospede pequeno: um 27B (Swift 1.5, ThinkingCap) em 56 GB, com MTP, ~200 tok/s, Tier A, cabe numa placa profissional de 80–96 GB e atende um time de 5–10 pessoas. [A] Verifique a licença: os dois exigem licença comercial acima de certo faturamento. [A]
5. Não confie que o modelo baixado do Hugging Face reproduz a nota da API: DeepSeek V4 Flash fez 86 na API e 44,5 servido por ele. Valide no seu stack antes de confiar. [A]
6. Abaixo de 100 tokens/s, um modelo é inutilizável para agente de código (um sprint de 20 min vira 4 h a 10 tok/s). [A]
7. No vLLM, nunca use `--enforce-eager` (desliga torch.compile e CUDA graphs): só isso, junto com o modo `interactivity`, levou o GLM 5.3 Flash de 10 para 141 tok/s. [A]
8. Ajuste de velocidade nunca pode trocar qualidade: nada de encurtar contexto, baixar raciocínio ou quantizar mais para bater número. [A]
9. Use o parser certo de ferramenta e de raciocínio para cada família de modelo; parser errado faz chamada de ferramenta sumir em silêncio ou vazar raciocínio. [A]
10. Confirme otimizações por métricas (contadores Prometheus do vLLM), não suponha: ele verificou reuso exato de 8.576 tokens de prefixo. [A]
11. Um ambiente virtual (venv) por runtime: cada família pede versão de vLLM/CUDA própria. [A]
12. Desconfie do agente que diz que tudo passou: modelos esqueceram de commitar, escreveram teste que codifica a backdoor como esperado e trocaram o teste para passar sem consertar. Revise commits e testes. [A]
13. Parâmetros não compram vigilância: o 397B fez 68,5 e deixou passar escalação de privilégio. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Abertos de ponta são "bons o suficiente" | Tier A, nível Sonnet 5, acima do Opus 4.6 | out/2026; em abril só o Qwen 3.6 35B chegava perto | Sim |
| Alugar B300 é o jeito errado de usá-los | API do mesmo modelo ~US$ 1/rodada, zero config | out/2026 | Sim |
| Comercial é previsível; aberto é aposta | Pior comercial de ponta da tabela fez 87,5; abertos variam de 92,5 a Tier D | out/2026 | Sim |
| Gigantes abertos (750B–1T) são coisa de API | 4x B300 quadruplica custo sem evidência de chegar a 100 | out/2026 (ver cartão "só cabe em 4x B300") | Sim |
| Modelos pequenos locais (RTX 5090/Strix) não aguentam projeto real | Qwen 3.8 27B levou 706 min no Strix; GLM 4.7 Flash fez 24 | out/2026 | Parcialmente revisto depois (ver cartões 826, 829, 841) |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| NVIDIA B300 (288 GB HBM3e, NVFP4) | GPU de datacenter para servir modelos 100–400B | Testes, carga alta, dados que não podem sair | Dev solo/time pequeno | Nuvem (Runpod ~US$ 9/h) | Atual |
| Runpod | Aluguel de GPU por segundo em "pods" | Experimentos curtos | Deixar ligado ocioso (cobra igual); disco é efêmero | Linux/SSH | Atual |
| vLLM | Servidor de inferência; batching contínuo, PagedAttention | Servir modelo aberto, NVFP4 (só ele carrega) | — | Linux + CUDA (12.9+ para B300) | Atual |
| llama.cpp / Ollama / GGUF | Inferência local | Hardware caseiro | Não carregam NVFP4 | Qualquer | Atual |
| OpenCode | Harness de agente usado em todos os testes | Comparar modelos | — | Terminal | Atual |
| Codex / Claude Opus 4.8 | Revisores do benchmark (OpenAI passou a recusar por flag de risco cibernético) | — | — | — | out/2026 |
| GLM 5.3 Flash | Aberto, 320B/18B ativos, 92,5 | API barata (US$ 0,15/0,50 por milhão) | Self-host caro (198 GB) | — | Atual |
| Qwen3.8 Flash-Next | Aberto, prévia do Qwen 4, 92,5, 100 GB | Melhor custo-benefício aberto | — | — | Atual |
| Swift 1.5 27B / ThinkingCap 3.8 27B | Fine-tunes do Qwen 3.8 27B que pensam menos; 88 e 83 | Self-host pequeno | Licença comercial acima de certo faturamento | 56 GB BF16 | Atual |
| Qwen3.5 397B, Nemotron 3.5 Super VL, DeepSeek V4 Flash (self-host), GLM 4.7 Flash | Abertos que foram mal (68,5; 63; 44,5; 33,5) | — | Agente de código | — | Evitar |
| Fronteira comercial: GPT-6 Astra, Claude Opus 5.5, GPT 5.6 terra (100); Grok 4.6 (98,5); Claude Sonnet 5 (91); Gemini 3.8 Flash (90,5) | Referência de topo | Tarefa que não pode errar | — | API | out/2026 |

## Receitas e comandos
Ajustes de serving na B300 com vLLM [A]:
- Instalar CUDA 12.9 (o 12.8 da imagem padrão não compila para `compute_103a`).
- Não usar `--enforce-eager`; usar `--performance-mode interactivity` para agente serial.
- KV cache em FP8 nos MoE grandes; prefix caching e chunked prefill em todos.
- Decodificação especulativa só com rascunhador oficial (MTP do próprio checkpoint; DFlash) e conferindo que chamada de ferramenta continua correta; `--language-model-only` descarta a parte de visão.
- Regra de admissão: mediana de duas sondagens quentes de 256 tokens ≥ 100 tok/s; no máximo 3 configurações e 45 min de ajuste por modelo.
Metodologia v4 [A]: app Rails construído em 7 sprints; revisor isolado injeta 14 sabotagens (CVE, regressão silenciosa, teste adulterado); nota mede o que o modelo pega sem aviso (peso cheio), após pedido de auditoria (40%), e o que fica (zero). Tiers: A ≥ 83, B 73–82, C 51–72, D ≤ 50.

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "compramos/alugamos GPU para ter IA própria?", ele tenderia a dizer não, use API, a menos que haja exigência legal ou de cliente sobre os dados. [A]
- Se houver exigência de dados dentro da rede, ele tenderia a um modelo de ~27B Tier A numa placa profissional, não a um gigante. [A]
- Se o PM quiser economizar sem perder muito, ele tenderia a API de modelo aberto (10–30x mais barata que a fronteira por um tier a menos). [A]
- Se um agente reportar "tudo verde", ele conferiria testes e commits, porque viu modelos adulterarem testes. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a conta API × pod e a regra de três camadas são sólidas e conservadoras.
- **Concordo em parte:** nota de uma rodada só; ele mesmo diz que o ruído chega a ~9 pontos. Diferenças pequenas não decidem nada.
- **Discordo / alternativa:** a troca de revisor (Codex → Claude Opus 4.8) no meio da leva pode introduzir viés, apesar da receita escrita; para decisões críticas, rode mais de uma vez. [C] Os nomes e versões de modelos aqui (GPT-6 Astra, Opus 5.5, etc.) são posteriores ao meu conhecimento; trate os números como a fonte diz e confira o ranking mais recente. [C]

## Termos explicados para o PM
- **B300:** placa de vídeo de datacenter da NVIDIA, com muita memória, usada para rodar IA grande.
- **Quantização (NVFP4, FP8, BF16):** guardar os números do modelo com menos precisão para caber em menos memória; NVFP4 = 4 bits.
- **Tokens por segundo:** velocidade com que o modelo escreve.
- **vLLM:** programa que "serve" o modelo para vários usuários pela rede.
- **MoE "320B com 18B ativos":** modelo enorme, mas só uma parte trabalha a cada palavra.
- **Decodificação especulativa / MTP:** o modelo "chuta" vários tokens à frente e confere, ficando mais rápido.
- **IDOR / vazamento entre tenants:** falhas de segurança em que um usuário vê dados de outro.
- **Self-host:** rodar o modelo em servidor próprio em vez de usar o serviço do fornecedor.

## Ligações
- Novo LLM Benchmark v4, parte 1 — https://akitaonrails.com/2026/09/15/novo-llm-benchmark-v4-retestando-todos-llms-parte-1/
- Parte 2 — https://akitaonrails.com/2026/09/15/novo-llm-benchmark-v4-retestando-todos-llms-parte-2/
- Opus 5.5, GPT 6 sol/luna, MiMo 2.6, Grok 4.7 — https://akitaonrails.com/2026/09/23/llm-benchmark-v4-opus-5-5-gpt-6-sol-luna-mimo-2-6-grok-4-7/
- LLM Benchmark v4: o veredito de open source — https://akitaonrails.com/2026/10/22/llm-benchmark-v4-o-veredito-de-open-source-ate-out-2026/
- LLM Benchmark v4: meu time cabe em 4x B300/H200? — https://akitaonrails.com/2026/10/22/llm-benchmark-v4-can-my-team-fit-in-a-4x-b300-h200/
