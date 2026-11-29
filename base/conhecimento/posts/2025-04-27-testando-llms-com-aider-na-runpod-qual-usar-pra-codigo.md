# Testando LLMs com Aider na RunPod - qual usar pra código?

- **Fonte:** https://akitaonrails.com/2025/04/27/testando-llms-com-aider-na-runpod-qual-usar-pra-codigo/
- **Data:** 27/04/2025 · **Tipo:** benchmark (prático, informal)
- **Situação em 2026:** Superado (ranking) / Atual (método) · os modelos testados foram substituídos; o método (testar em código real, desconfiar de benchmark sintético, medir custo, maior não é melhor) segue no fluxo dele em 2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Benchmarks sintéticos mentem: em tarefa real (refatorar dois métodos e criar teste) o Qwen2.5-Coder 32B foi lento e ruim até numa H100, o 7B foi melhor, e Claude 3.7 Sonnet e Gemini 2.5 Pro venceram com folga e custo baixo.

## Quando a LLM deve consultar este cartão
- Escolher modelo para programar (pago x aberto, grande x pequeno).
- Decidir entre comprar hardware ou alugar GPU para LLM.
- Configurar Ollama (contexto, offload de camadas, VRAM).
- Avaliar uma alegação "modelo X supera Claude".

## Regras práticas
1. Teste modelos no seu código real, com tarefa típica, antes de acreditar em benchmark; benchmarks são exercícios tipo LeetCode já presentes no treino. [A]
2. Maior não é melhor: o 7B especializado acertou mais que o 32B; "quanto maior o modelo, mais dados ele tem pra errar" (hipótese dele). [A]
3. A resposta de um LLM é "uma" resposta, nunca "100% certa 100% do tempo"; acostume-se a verificar. [A]
4. Confira a janela de contexto máxima do modelo (`ollama show`) e não configure além; contexto também consome VRAM. [A]
5. Se a CPU está alta e a GPU ociosa, o modelo não coube na VRAM (offload parcial); reduza contexto ou modelo. [A]
6. Para uso ocasional, alugue GPU (RunPod A40 a ~US$ 0,44/h) em vez de comprar; use volume de rede para não baixar modelos de novo; desligue o pod (H100 esquecida = US$ 72/dia). [A]
7. Hardware mais caro não escala linearmente a velocidade (H100 vs A40). [A]
8. Um modelo que vai mal num agente pode ser culpa do agente (formato de prompt não adaptado ao modelo), não do modelo. [A]
9. Para assistência de programação, pelo custo, modelo comercial via OpenRouter compensa mais que modelo aberto alugado. [A]
10. A variável `OLLAMA_API_BASE` não pode terminar com "/". [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Claude 3.7 Sonnet e Gemini 2.5 Pro "imbatíveis" | Rápidos, poucos erros, < 10 min | Abr/2025 | Datado; em jan/2026 ele compara Opus 4.5, GPT 5.x etc. |
| Qwen2.5-Coder 32B foi uma das sessões mais frustrantes | Horas para resultado medíocre | Abr/2025 | Histórico |
| Mac com memória unificada faz sentido para LLM grande | Memória rápida compartilhada CPU/GPU | 2025 | Sim [C] |
| Ryzen AI Max (iGPU com DDR5) é lenta para modelos grandes | Banda de memória | 2025 | Ele próprio testa AMD Strix Halo em 2026 (ver cartão GLM Flash); conferir |
| LLM é essencial para ajudar em código, mesmo consertando à mão | Evita erro trivial de madrugada | 2025 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ollama (`OLLAMA_FLASH_ATTENTION`, `OLLAMA_CONTEXT_LENGTH`, `OLLAMA_NUM_GPU`, `OLLAMA_KV_CACHE_TYPE`) | Servir LLM local | — | — | Linux | Atual |
| RunPod (pods, network volume, templates) | GPU alugada | Testes, uso ocasional | 24/7 sem reserva | Nuvem | Atual |
| Qwen2.5-Coder 7B/14B/32B, DeepSeek-Coder(-V2), CodeLlama, CodeGemma, Codestral | Modelos abertos de código | — | — | Ollama | Superados |
| Claude 3.7 Sonnet, Gemini 2.5 Pro | Modelos pagos | Programar | — | API/OpenRouter | Superados por versões seguintes |
| Mac Mini/Studio | LLM local com memória unificada | Modelos grandes locais | — | macOS | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "qual modelo usar?", ele mandaria testar 2-3 candidatos numa tarefa real do projeto e medir tempo, erros e custo. [A]
- Se o PM quiser comprar GPU cara para IA, ele faria primeiro a conta de alugar. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** método de avaliação, desconfiança de benchmark, conta de custo.
- **Concordo em parte:** "maior é pior" vale para aquele caso; em geral, dentro da mesma família e com hardware suficiente, modelos maiores tendem a ir melhor. O problema dele era VRAM/contexto e formato de prompt do agente.
- **Discordo / alternativa:** a amostra é pequena (um projeto de 400 linhas); serve como heurística, não como ranking.

## Correções
| No original | Correto |
|---|---|
| "Ryzen 9 7940X3D" | Em outros posts ele cita 7950X3D (o 7940X3D não existe) |
| "16 dólares por gigabyte" (NVMe 4 TB a US$ 250) | ~US$ 0,06 por GB; o custo de aluguel citado (US$ 7 por 100 GB/mês) é ~US$ 0,07 por GB/mês; a conclusão (comprar compensa se usar por meses) continua |
| "OLAMA_NUM_THREADS" | Erro de digitação de `OLLAMA_NUM_THREADS` (e não é variável oficial documentada; conferir) |

## Termos explicados para o PM
- **Benchmark sintético:** teste padronizado e artificial; pode não refletir seu uso.
- **Offload de camadas:** parte do modelo vai para a GPU, o resto fica na CPU (lento).
- **KV cache:** memória que o modelo usa para lembrar o contexto já lido.

## Ligações
- Seu Próprio Co-Pilot: Aider-Ollama-Qwen · https://akitaonrails.com/2025/04/25/seu-proprio-co-pilot-gratuito-universal-que-funciona-local-aider-ollama-qwen/
- Testando o Qwen3 · https://akitaonrails.com/2025/04/28/testando-o-recem-lancado-llm-open-source-qwen3-com-aider-e-ollama/
