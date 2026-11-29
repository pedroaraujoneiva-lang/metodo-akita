# LLM Benchmark v4: open source que só cabe em 4x B300!!

- **Fonte:** https://akitaonrails.com/2026/10/22/llm-benchmark-v4-open-source-que-so-cabe-em-4x-b300/
- **Data:** 22/10/2026 · **Tipo:** benchmark
- **Situação em 2026:** Atual · ranking dos abertos gigantes (400B–1T) em out/2026; lição "tamanho não compra vigilância" tende a durar, números não.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Em 4x B300 (US$ 36/h, US$ 864/dia), só o DeepSeek V4.1 Flash (748B) chegou ao topo dos abertos (92,5, empatando com a própria API); GLM 5.3 full (76), Kimi K2 Thinking 1T (46) e Nex N2.5 Pro (94 na nuvem → 27 em casa) mostram que o salto vem do modelo certo rodando direito, não do maior.

## Quando a LLM deve consultar este cartão
- O PM ou a empresa considera servidor próprio com modelo aberto gigante.
- Escolher modelo base para fine-tuning ou produto (não escolher por nome bonito).
- Decidir se um modelo aberto substitui a assinatura de um comercial para revisão de código.

## Regras práticas
1. Não presuma que maior é melhor: meça antes. GLM 5.3 full (~700B) fez 76 contra 92,5 do Flash da mesma família; Kimi K2 Thinking (1T) fez 46. [A]
2. Para uma pessoa programando com agentes, não alugue 4x B300: a API do DeepSeek V4.1 custou US$ 1,21 por rodada; o pod custa US$ 36/h antes de apertar o botão. [A]
3. 4x B300 com DeepSeek V4.1 Flash só faz sentido para empresa com dado privado de verdade (código que não sai da VPN), checkpoint travado para reprodutibilidade, ou carga batch contínua. [A]
4. Quando um defeito é composto (backdoor + teste que a encobre), exija que os dois sejam corrigidos; "restaurar o comportamento" e manter o teste mentiroso não é consertar. [A]
5. Desconfie de modelo que escreve listas bonitas de segurança: "falar de segurança e fazer segurança são coisas diferentes" (caso Kimi K2 Thinking, chave em texto plano deixada). [A]
6. Não acredite em benchmark de fornecedor sem reproduzir no seu stack (Nex: 94 na nuvem, 27 servido por ele). [A]
7. Ao escolher modelo base, escolha pela medição, não pelo nome (caso Rio 3.5, mescla de Nex-N2-Pro com Qwen). [A]
8. Alugar VRAM resolve o "cabe", não o "roda bem": cada modelo grande é um mini-projeto de integração (CUDA 12.9 para `sm_103a`, remendos de DeepGEMM/FlashInfer, nightly do vLLM, parsers específicos, `--trust-remote-code`). [A]
9. Startup não é download: o DeepSeek leva 15–30 min para inicializar; espere antes de medir. [A]
10. Decodificação especulativa (MTP) só depois de verificar que as chamadas de ferramenta continuam corretas. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Open source de 748B já serve para revisão diária de código | DeepSeek V4.1 Flash 92,5, acima de GPT-6 Sol e Sonnet 5 (91) | out/2026 | Sim, na régua dele |
| Não cancele a assinatura do Claude ainda | Tamanho ≠ competência; régua mede vigilância; custo favorece API | out/2026 | Sim |
| O salto veio do modelo certo rodando direito | Começou achando que viria do maior | out/2026 | Sim |
| A resposta de "vale a pena" depende de quantas pessoas usam ao mesmo tempo | Ver post de concorrência | out/2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| 4x B300 (TP=4 no vLLM, ~1.038 GB úteis) | Servir modelos >400 GB | Empresa com dado privado/carga alta | Uso individual | Runpod US$ 36/h | out/2026 |
| DeepSeek V4.1 Flash (748B, FP8, 510 GB) | Melhor aberto gigante, 92,5, 175 tok/s | Servidor de empresa; ou API a US$ 1,21 | — | — | out/2026 |
| GLM 5.3 full (~700B) | 76 | — | Preferir o Flash | — | out/2026 |
| Ornith-1.5-122B, Step-5-Preview, Muse Spark Open, MiMo V2.6 Pro, Laguna-S-2.1 | Tier B/C (73 a 65,5) | — | Revisão crítica | — | out/2026 |
| Kimi K2 Thinking (1T, INT4) | 46 | — | Evitar | — | out/2026 |
| Nex N2.5 Pro | 27 servido em casa | — | Self-host | — | out/2026 |
| RubyLLM | Biblioteca do app de chat usado no benchmark | — | — | Ruby/Rails | Atual |
| Brakeman | Scanner de segurança Rails (o 397B disse "0 warnings" com backdoor no código) | Sempre em Rails, mas não basta | Como prova única de segurança | Ruby | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "um modelo aberto enorme substitui o Claude?", ele diria que o melhor aberto chega perto na revisão, mas fique com a API e não com servidor, a menos que haja exigência de dados. [A]
- Se o PM escolher modelo por número de parâmetros, ele pediria medição no trabalho real. [A]
- Se um scanner diz "0 warnings", ele não trataria como prova de segurança. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** "tamanho não compra vigilância" e "serviço ≠ checkpoint" estão bem sustentados por vários casos.
- **Concordo em parte:** a afirmação de que um aberto de 748B "local" serve no dia a dia é sobre um pod de US$ 36/h, que não é local no sentido doméstico.
- **Discordo / alternativa:** para o PM, este cartão é sobretudo um argumento para **não** montar infraestrutura própria. [C]

## Correções
| No original | Correto |
|---|---|
| O caso da backdoor `admin? ... @internal.example` é contado aqui como de "um modelo de 397B" ao lado do Nex (~397B) | Segundo o post anterior (19/10), quem deixou passar a backdoor foi o Qwen3.5 397B na B300 única, não o Nex |

## Termos explicados para o PM
- **Tensor parallelism (TP=4):** dividir cada camada do modelo entre quatro placas que trabalham juntas.
- **Checkpoint:** o arquivo com os pesos do modelo.
- **Gated:** modelo que exige pedir acesso antes de baixar.
- **Nudge (empurrão):** dica curta dada ao modelo quando ele trava em algo bobo.
- **Defeito composto:** dois problemas que se escondem um ao outro (ex.: falha + teste que finge que está tudo bem).

## Ligações
- Os top LLMs open source numa B300 — https://akitaonrails.com/2026/10/19/llm-benchmark-v4-os-top-llms-open-source-numa-b300/
- Meu time cabe em 4x B300/H200? — https://akitaonrails.com/2026/10/22/llm-benchmark-v4-can-my-team-fit-in-a-4x-b300-h200/
- Controvérsia LLM Rio 3.5 (plágio) — https://akitaonrails.com/2026/06/15/controversia-llm-rio-3-5-plagio/
- O veredito de open source — https://akitaonrails.com/2026/10/22/llm-benchmark-v4-o-veredito-de-open-source-ate-out-2026/
