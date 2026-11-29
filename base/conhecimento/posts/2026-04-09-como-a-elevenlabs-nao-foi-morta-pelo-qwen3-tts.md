# Como a ElevenLabs Não Foi Morta pelo Qwen3 TTS

- **Fonte:** https://akitaonrails.com/2026/04/09/como-a-elevenlabs-nao-foi-morta-pelo-qwen3-tts/
- **Data:** 09/04/2026 · **Tipo:** post (comparação em produção + engenharia de pipeline de dublagem)
- **Situação em 2026:** Atual · conclusão "demo não é produção" e técnicas de pipeline (chunking, cache por chunk, reescrita para fala) são duradouras; o ranking de TTS é de abr/2026 e pode mudar.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Depois de dois meses usando o Qwen3 TTS (open source) no podcast, ele trocou para a ElevenLabs v3: custa ~30x mais por episódio (US$ 2,70 vs 0,08), mas acaba com a operação de GPU, gera em 4 min em vez de 30 e soa muito melhor; e usou a mesma API para dublar 146 vídeos com uma pipeline cuidadosa.

## Quando a LLM deve consultar este cartão
- Escolher entre modelo open source self-hosted e serviço pago (TTS, OCR, transcrição).
- Construir pipeline de geração de áudio/vídeo com IA (podcast, dublagem, narração).
- Processar em lote com uma API cara: cache, idempotência, iteração barata.

## Regras práticas
1. Avalie modelos no seu fluxo de produção real, não por demo de 30 segundos no Twitter. [A]
2. Some o custo operacional, não só o preço por uso: GPU na nuvem, partida a frio, Docker, babá do modelo. Um serviço 30x mais caro por unidade pode sair mais barato no total. [A]
3. Open source faz sentido com dado sensível que não pode sair de casa ou com GPU ociosa e pouco orçamento recorrente. [A]
4. Guarde cada pedaço gerado num arquivo próprio com um manifesto (texto normalizado → arquivo); só regenere os pedaços cujo texto mudou. Isso tornou as iterações baratas (sem isso, 2–3x o custo). [A]
5. Divida o texto em blocos por fim de frase (teto de ~700 caracteres para o modelo não alucinar; quebra "suave" a partir de 60% cheio); depois passe a seguir parágrafos reais do roteiro, não a estrutura visual da legenda. [A]
6. Preveja antes de gerar: se o texto vai estourar a janela de tempo, peça velocidade maior à API (até 1,15x); depois meça e comprima com `atempo` do ffmpeg (até 1,20x). Prevenir preserva qualidade melhor que corrigir. [A]
7. Texto para fala não é texto para leitura: URLs, hashes, código e listas fazem o modelo soletrar. Reescreva para descrever a intenção ("rode o comando da descrição") e mantenha o literal na legenda. Revise essas reescritas à mão: um LLM "melhorando" comandos pode quebrá-los. [A]
8. Quando pedir a um LLM saída estruturada em lote (tradução cue a cue), use schema JSON estrito: com formato de texto livre ele perdia ~20% dos itens; com schema, zero. [A]
9. Use tags de emoção do modelo (`[sighs]`, `[sarcastically]`) e defina paletas por personagem no prompt do roteirista. [A]
10. Mantenha o código antigo como plano B, mas desligue a infraestrutura que não usa mais. [A]
11. Clone de voz herda ritmo e sotaque da amostra; para outro idioma, grave uma amostra separada nesse idioma, no ritmo desejado (~150 palavras/min para vídeo técnico). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Qwen3 TTS não é "ElevenLabs killer" | Prosódia morta, pronúncia ruim de termos em inglês | abr/2026 | Conferir modelos novos |
| ElevenLabs v3 segue imbatível em TTS comercial | Qualidade, tags, zero operação | abr/2026 | Provavelmente; conferir |
| Revisar reescritas manualmente é mais seguro que automatizar | Risco de comando mutilado | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ElevenLabs `eleven_v3` (TTS, clone de voz) | Narração e dublagem | Produção | Orçamento mínimo ou dado sigiloso | API | Atual |
| ElevenLabs Speech-to-Speech / Dubbing | — | — | Quando precisa forçar um clone específico com tradução | API | Atual |
| Qwen3 TTS 1.7B | TTS open source | Dado sensível, GPU ociosa | Qualidade profissional | GPU (RunPod) | Superado em qualidade |
| RunPod | GPU sob demanda | — | Partida a frio de 5–15 min | Nuvem | Atual |
| ffmpeg (`atempo`), ffprobe | Ajustar e medir duração | Pós-processo | — | Todos | Atual |
| pysrt | Ler legendas | — | — | Python | Atual |
| Claude Sonnet 4.6 com JSON schema | Tradução estruturada | Lotes | — | API | Versão de abr/2026 |
| Gemini Nano Banana Pro | Traduzir texto em thumbnails | Edição de imagem | — | API | Atual |

## Receitas e comandos
- Previsão: `expected_sec = chars / 16`; se `expected/target > 1.05`, `speed = min(ratio*0.98, 1.15)`. Pós: se `real/target > 1.02`, `atempo = min(ratio, 1.20)`. Resultado: 95 min, 194 chunks, drift total −0,7%. [A]
- Reparar legenda truncada: diff entre legenda traduzida e a original completa, traduzir só as faltantes com schema JSON, anexar. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM quiser economizar rodando modelo próprio, ele compararia o custo total (operação + tempo) com o serviço pago, testando no fluxo real. [A]
- Se o PM pedir um processamento em lote com API paga, ele faria cache por item antes de qualquer outra otimização. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** custo total, cache por pedaço, reescrita para fala, schema JSON.
- **Concordo em parte:** "imbatível" é retrato de abr/2026; TTS evolui rápido. [C]
- **Discordo / alternativa:** clonar voz exige consentimento do dono da voz; aqui é a própria, mas em produto isso é obrigação legal. [C]

## Termos explicados para o PM
- **TTS:** texto para fala (o computador lê em voz alta).
- **Clone de voz:** modelo que imita a voz de alguém a partir de uma amostra.
- **Prosódia:** a "música" da fala: entonação, ritmo, pausas.
- **Partida a frio:** tempo para ligar a máquina/modelo antes do primeiro uso.
- **Schema JSON:** formato obrigatório que a resposta do modelo tem que seguir.

## Ligações
- 20 Anos de Blog (tradução com Claude Code): https://akitaonrails.com/2026/04/09/20-anos-de-blog-o-ano-em-que-a-ia-finalmente-me-deixou-traduzir-tudo/
