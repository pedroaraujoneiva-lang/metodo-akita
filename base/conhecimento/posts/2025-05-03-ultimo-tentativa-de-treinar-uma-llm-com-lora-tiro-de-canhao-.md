# Último Tentativa de Treinar uma LLM com LoRa. Tiro de canhão, mas errando a mosca.

- **Fonte:** https://akitaonrails.com/2025/05/03/ultimo-tentativa-de-treinar-uma-llm-com-lora-tiro-de-canhao-mas-errando-a-mosca/
- **Data:** 03/05/2025 · **Tipo:** relato de experimento
- **Situação em 2026:** Histórico · registro de um experimento que falhou; lições sobre formato de dados de treino e custo de infraestrutura continuam úteis.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Treinar a LoRA de Zig no Qwen3-32B numa H100 de 80 GB levou ~6 h, ocupou ~75 GB de VRAM, obrigou a limitar o contexto a 10k e o modelo resultante passou a "pensar em círculos" e não devolveu código; provável causa: dados de treino longos sem marcação de onde cada resposta termina.

## Quando a LLM deve consultar este cartão
- O PM considera treinar um modelo próprio.
- Preparar dados de ajuste fino em formato de chat.
- Estimar custo/tempo de infraestrutura de GPU.

## Regras práticas
1. Formate dados de ajuste fino em turnos de chat com marcadores de início/fim (`<|im_start|>`, `<|im_end|>`), em pedaços curtos; texto longo corrido pode ensinar o modelo a nunca parar. [A, hipótese dele]
2. Faça a conta: 32B + 1 MB de dados quase lotou uma H100; cada tentativa custa 6-12 h entre setup e treino (H100 ~US$ 3/h). [A]
3. Organize o projeto em repositório com `requirements.txt` para reproduzir o setup em qualquer máquina alugada em minutos. [A]
4. Reserve VRAM para o KV cache ao servir; limite `--max-model-len` se o servidor não sobe. [A]
5. Contexto abaixo de ~15k inviabiliza agentes como Aider, cujo system prompt é longo. [A]
6. Teste a hipótese isolando variáveis (subiu o vLLM sem a LoRA e viu que a lentidão de carga não era dela). [A]
7. Apague o pod/servidor alugado ao terminar. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| 32B não é ordens de grandeza melhor que 14B para código, não compensa infra própria | Testes empíricos | Mai/2025 | Datado [C] |
| Falta material público sobre como montar e validar datasets | Tutoriais só mostram "carregue e treine" | 2025 | Parcialmente |
| RunPod é bom para experimento, não confia para produção | Mais VPS que AWS | 2025 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| RunPod H100 SXM 80 GB | Treino/serviço | Experimento | Esquecer ligado | Nuvem | Atual |
| vLLM | Servir modelo + LoRA | — | — | PyTorch 2.8, CUDA 12.8 | Atual |
| Qwen3-32B | Base | — | — | — | Superado |

## Receitas e comandos
```bash
vllm serve Qwen/Qwen3-32B --enable-lora --lora-modules ziglora=./qwen3-zig-lora --max-model-len 10000 --port 8888
# cliente: OPENAI_API_BASE=<url do pod>/v1 ; OPENAI_API_KEY=qualquer
```

## Como o Akita decidiria (heurísticas)
- Se o PM quiser treinar modelo próprio, ele mostraria o custo de iteração (horas por tentativa) e a dificuldade de preparar dados antes de começar. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o diagnóstico do formato de dados é plausível; isolar variáveis é boa prática.
- **Discordo / alternativa:** para um PM, treinar modelo raramente compensa; usar modelos de fronteira com documentação no contexto ou ferramentas de busca é mais barato.

## Correções
| No original | Correto |
|---|---|
| "H200 Blackwell" | H200 é arquitetura Hopper; Blackwell é a B200/GB200 |
| "PyTorch 2.8 estável" em maio/2025 | Em maio/2025 a estável era 2.7; 2.8 saiu depois (conferir) [C] |

## Termos explicados para o PM
- **KV cache:** memória que guarda cálculos já feitos do contexto para não refazê-los.
- **Pod:** container alugado com GPU.

## Ligações
- Ensinando Zig mais recente pra sua LLM · https://akitaonrails.com/2025/05/03/ensinando-zig-mais-recente-pra-sua-llm-treinando-loras-quase/
