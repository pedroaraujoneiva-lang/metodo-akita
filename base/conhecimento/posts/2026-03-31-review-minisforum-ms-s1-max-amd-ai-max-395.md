# Review: Minisforum MS-S1 Max | AMD AI Max+ 395 com 96GB de VRAM

- **Fonte:** https://akitaonrails.com/2026/03/31/review-minisforum-ms-s1-max-amd-ai-max-395/
- **Data:** 31/03/2026 · **Tipo:** benchmark / review de hardware
- **Situação em 2026:** Atual · a física (largura de banda de memória manda na velocidade de LLM) é atemporal; números, preços e o bug do ROCm são de mar/2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para rodar LLM local, a velocidade é ditada pela largura de banda da memória e o tamanho máximo pela quantidade de VRAM: a RTX 5090 é ~7x mais rápida no que cabe em 32 GB, mas o Strix Halo (128 GB unificados, 96 GB como VRAM) roda modelos de 50–81 GB que a placa não comporta.

## Quando a LLM deve consultar este cartão
- O PM quer rodar IA localmente (privacidade, custo) e precisa escolher hardware.
- Estimar a velocidade de um modelo num hardware.
- Decidir entre modelo MoE e denso, quantização, offloading.

## Regras práticas
1. Estime tokens/s pela largura de banda: tok/s máximo ≈ banda (GB/s) ÷ tamanho dos pesos lidos por token (GB). GDDR7 ~1.792 GB/s vs LPDDR5X ~256 GB/s explica a diferença de ~7x. [A]
2. Prefira modelos MoE (mistura de especialistas) em hardware de banda baixa: só os parâmetros ativos são lidos por token (qwen3.5:35b ≈ 4B ativos → 43 tok/s; denso 72B → 4,5 tok/s). [A]
3. Não conte com offloading de camadas para a RAM via PCIe: cai para 2–8 tok/s, inviável para uso interativo. O modelo precisa caber inteiro na VRAM ou em memória unificada. [A]
4. Escolha por caso de uso: chat/código interativo com modelo < 32 GB → GPU dedicada; modelos grandes, densos 70B+, bf16, contexto longo em lote → memória unificada; API de baixa latência → GPU dedicada. [A]
5. Quantização Q4_K_M (GGUF) é o padrão prático para rodar local com pouca perda. [A]
6. No Ollama, ative `OLLAMA_FLASH_ATTENTION=1` e `OLLAMA_KV_CACHE_TYPE=q8_0`: ganho de graça. [A]
7. Se precisar de mais de 96 GB (ex.: DeepSeek-V3 671B em Q4 ~400 GB), a única opção de consumidor era o Mac Studio M3 Ultra 512 GB, caro demais no Brasil (> R$ 110 mil). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Inferência de LLM é limitada por banda, não por compute | Razão de banda ≈ razão de velocidade medida | — | Sim (atemporal) |
| Strix Halo vale pela capacidade, não velocidade | 96 GB a ~100 W, R$ 12–15 mil | mar/2026 | Sim |
| Mac Studio é a melhor máquina para LLM local, se houver orçamento | 512 GB, 819 GB/s, MLX maduro | mar/2026 | Sim, conferir novos modelos |
| Local é mais lento que Claude/ChatGPT, mas privado | 19 tok/s num 122B | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| AMD Ryzen AI Max+ 395 (Strix Halo) | LLM local grande | Modelos 50–90 GB | Chat interativo rápido | Linux + ROCm (gfx1151 experimental) | Atual |
| RTX 5090 32 GB | LLM local rápido | Modelos < 32 GB | Modelos maiores | CUDA | Atual |
| Mac Studio M3 Ultra | LLM local enorme | Orçamento alto | Brasil (preço) | macOS, MLX | Atual |
| Framework Desktop | Mesmo chip, modular | Alternativa | — | Linux | Atual |
| Ollama, llama.cpp (GGUF) | Rodar modelos locais | — | — | Todos | Atual |
| vLLM (PagedAttention) | Servir modelos | Produção | — | Linux/GPU | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser IA local para dados sensíveis da empresa, ele escolheria hardware pela VRAM necessária ao modelo-alvo e um modelo MoE quantizado. [D]
- Se o PM quiser velocidade igual à da nuvem, ele diria que local não chega lá; use API. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a regra da banda e o desprezo pelo offloading para uso interativo.
- **Concordo em parte:** "offloading não funciona" — para MoE, manter os especialistas na RAM e só a parte ativa na GPU (técnicas do llama.cpp) dá resultados usáveis em alguns casos. [C]
- **Discordo / alternativa:** para uma empresa pequena, pagar API costuma sair mais barato que comprar hardware; local se justifica por privacidade ou volume. [C]

## Correções
| No original | Correto |
|---|---|
| NVMe Apple "~7.4 GB/s" comparado com o T700 "~14 GB/s" como se Apple fosse inferior só em throughput | Números de leitura sequencial aproximados; conferir especificações oficiais. |

## Termos explicados para o PM
- **VRAM:** memória da placa de vídeo; o modelo precisa caber nela.
- **Largura de banda:** quantos dados por segundo a memória entrega; como a largura de um cano.
- **MoE:** modelo grande dividido em "especialistas"; só alguns trabalham por palavra gerada.
- **Quantização:** comprimir os números do modelo (16 → 4 bits) para caber em menos memória.
- **tok/s:** palavras (pedaços de palavra) geradas por segundo.

## Ligações
- Migrando meu Home Server com Claude Code: https://akitaonrails.com/2026/03/31/migrando-meu-home-server-com-claude-code/
