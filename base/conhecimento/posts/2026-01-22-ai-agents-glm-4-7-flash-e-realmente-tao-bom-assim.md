# AI Agents: GLM 4.7 Flash é realmente tão bom assim?

- **Fonte:** https://akitaonrails.com/2026/01/22/ai-agents-glm-4-7-flash-e-realmente-tao-bom-assim/
- **Data:** 22/01/2026 · **Tipo:** benchmark (modelo local)
- **Situação em 2026:** Superado (ranking) / Atual (trade-offs) · modelos abertos mudam rápido; a lição sobre VRAM x contexto x velocidade e o comportamento desejável de um agente seguem.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O GLM 4.7 Flash rodando local numa RTX 5090 foi o único modelo aberto a fazer o desafio de Zig compilar, com comportamento parecido com Opus/GPT 5.2 (um erro por vez, sem tangentes, pesquisa quando tem dúvida), mas preso ao dilema contexto pequeno e rápido x contexto maior e 20x mais lento.

## Quando a LLM deve consultar este cartão
- Rodar modelo aberto local como agente (privacidade, custo zero).
- Dimensionar contexto x VRAM.
- Reconhecer o que é um bom comportamento de agente.
- Decidir se compensa comprar hardware para IA local.

## Regras práticas
1. Para LLM local, o que importa é VRAM, não potência; se o modelo não cabe inteiro na GPU, fica muito lento (4 s → 90 s por resposta com 39 de 48 camadas na GPU). [A]
2. Quantize o KV cache (`q4_0`), ligue Flash Attention e ajuste o contexto ao máximo que cabe (45k no caso dele); acima disso há offload para CPU. [A]
3. Em máquina com iGPU + GPU dedicada, esconda a iGPU do runtime (`GGML_VK_VISIBLE_DEVICES=-1`). [A]
4. Agentes consomem contexto rápido (comandos, buscas, leituras); quando enche, a ferramenta resume e recomeça, perdendo detalhes. Mais contexto ajuda, mas custa velocidade. [A]
5. Bom comportamento de agente: corrige um erro pequeno por vez, roda o build após cada correção, pesquisa a documentação quando tem dúvida, não sai do escopo, não reescreve tudo. [A]
6. "Modelo lento que chega no resultado é melhor que rápido que entra em loop achando que resolveu." [A]
7. Deixar agente rodando sozinho por horas sem supervisão é má prática; ele só fez isso num exercício isolado, dentro do jail, com prompt que já conhecia. [A]
8. No dia a dia: prompts pequenos, tarefas unitárias, objetivas, bem explicadas e com contexto; um passo de cada vez. [A]
9. Comprar Mac Studio ou mini-PC com muita memória (>R$ 20 mil) para uso pessoal não se justifica; é mais barato pagar créditos de modelos comerciais. [A]
10. Para projeto pequeno do zero com tarefas curtas, um modelo aberto local como o GLM Flash pode bastar, com custo zero e privacidade. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| GLM 4.7 Flash é o melhor modelo aberto do começo de 2026 | Único que compilou o desafio | Jan/2026 | Datado |
| vLLM e LM Studio não funcionavam com ele na data; só Ollama compilado do master | Testes | Jan/2026 | Datado |
| Fez um PR "100% vibe coded" no Crush para continuar automaticamente após XML de tool call truncado ou falta de memória | Usou Crush + Opus no próprio Crush | Jan/2026 | Exemplo de uso de agente para contribuir em open source, tentando evitar "AI slop" |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| GLM 4.7 Flash (Z.ai) | Modelo aberto de código | Local em 32 GB | Tarefas que exigem muito contexto | RTX 5090 | Jan/2026 |
| Ollama (master) | Servir local | — | — | Linux, Go/cmake | Atual |
| Mac Studio / AMD Ryzen AI Max+ | Muita memória unificada | Modelos grandes locais | Orçamento | — | Atual |
| Crush | Agente | — | — | — | Atual |

## Receitas e comandos
```bash
git clone https://github.com/ollama/ollama.git && cd ollama && cmake -B build && cmake --build build && go build -v .
OLLAMA_FLASH_ATTENTION=1 GGML_VK_VISIBLE_DEVICES=-1 OLLAMA_KV_CACHE_TYPE=q4_0 OLLAMA_CONTEXT_LENGTH=45000 go run . serve
```

## Como o Akita decidiria (heurísticas)
- Se o PM quiser IA 100% local por privacidade, ele indicaria o melhor modelo aberto que cabe na GPU e tarefas pequenas, aceitando lentidão. [D]
- Se o PM quiser comprar hardware caro para isso, ele compararia com créditos de API. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** trade-offs claros e critérios de bom comportamento de agente.
- **Concordo em parte:** "o pior prompt possível" serve como teste de estresse, não como guia; ele próprio avisa.

## Correções
| No original | Correto |
|---|---|
| "GLM 4.7 é um modelo de 30 bilhões de parâmetros"; o Flash é "o mesmo modelo quantizado" | O GLM-4.7 completo é um MoE muito maior (centenas de bilhões); o Flash é um modelo menor (~30B, MoE) próprio, não só a versão quantizada [C, conferir números] |
| "7850x3d" | Provável 7950X3D (o 7850X3D não existe) |
| `OLLAMA_CONTEXT_LENGTH=65576` | 65536 (64k) |

## Termos explicados para o PM
- **Offload:** quando parte do modelo não cabe na GPU e vai para a CPU, que é muito mais lenta.
- **Sumarização de contexto:** o agente resume a conversa para liberar espaço, perdendo detalhes.

## Ligações
- AI Agents: Comparando as principais LLM no Desafio de Zig · https://akitaonrails.com/2026/01/11/ai-agents-comparando-as-principais-llm-no-desafio-de-zig/
- AI Agents: Garantindo a Proteção do seu Sistema · https://akitaonrails.com/2026/01/10/ai-agents-garantindo-a-protecao-do-seu-sistema/
