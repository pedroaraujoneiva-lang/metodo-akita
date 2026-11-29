# LLM Benchmark v4: o veredito de open source (até out/2026)

- **Fonte:** https://akitaonrails.com/2026/10/22/llm-benchmark-v4-o-veredito-de-open-source-ate-out-2026/ · repositório https://github.com/akitaonrails/llm-coding-benchmark
- **Data:** 22/10/2026 · **Tipo:** benchmark (fechamento da série v4)
- **Situação em 2026:** Atual · é o resumo mais completo do acervo sobre quais modelos usar para código em out/2026 (comerciais, abertos de empresa e de PC); o ranking será substituído pelo v5 e por novos lançamentos.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Em ~70 rodadas e ~60 modelos, os abertos bons (DeepSeek V4.1 Flash, GLM 5.3 Flash, Qwen3.8 Flash-Next) chegaram ao pelotão do Sonnet 5 em vigilância de revisão de código, mas ainda são menos consistentes que os fechados de ponta; para comerciais ele aponta Claude Opus 5.5 e GPT 5.6 terra no topo e GPT 6 luna no custo-benefício; em casa só o Flash-Next com Strata numa 5090 presta, e mesmo 159 tok/s já o cansa.

## Quando a LLM deve consultar este cartão
- Escolher qual modelo/agente usar para programar com o PM (e quanto vai custar).
- Escolher modelo barato para volume.
- Empresa decidindo entre API, servidor próprio (B300/H200/DGX) ou PC local.
- Entender quantização (BF16, FP8, Q8, Q4, NVFP4, IQ3) ao baixar modelos.
- Configurar sessão de agente com contexto limitado (skills, plugins, MCP).

## Regras práticas
1. Para nota máxima em código, use Claude Opus 5.5 ou GPT 5.6 terra (100, ~1 h, preço de rodada de um dígito a pouco mais). [A]
2. Se a nota máxima não for obrigatória, comece pelo GPT 6 luna: 95,5 por ~US$ 0,84 a rodada. [A]
3. Para empresa grande (≈30 pessoas simultâneas) ou código que não pode sair da rede: DeepSeek V4.1 Flash em 4x B300 (~US$ 36/h, 32 sessões confortáveis, ~US$ 200/dev/mês no expediente). Time menor: 1x B300 com Qwen3.8 Flash-Next ou GLM 5.3 Flash; time de 5–10: modelo de 27–35B. Abaixo disso, use a API. [A]
4. Para PC: só o Qwen3.8 Flash-Next com Strata numa RTX 5090 (91). Abaixo da 5090, não perca tempo com modelo pequeno para programar. [A]
5. Quantização: use Q8 quando couber, desça para 4 bits quando precisar, e meça no seu trabalho. Nos testes dele, os bits pesaram menos que o jeito de servir (parser, template, modo de raciocínio, versão do motor). [A]
6. Em hardware local, contexto custa memória e tempo: carregue só as skills, plugins e servidores MCP que aquela sessão vai usar. [A]
7. Diferença de 2 pontos entre modelos é empate: uma rodada tem ruído de quase 10 pontos. [A]
8. O harness pesa tanto quanto o modelo (bug de proxy derrubou o Gemini 3.1 Pro; gpt-oss não completa no OpenCode; modelos criaram o app em subpasta). [A]
9. Exija commits: correção que fica só no disco some no primeiro `git checkout`. [A]
10. Espere que modelos peguem o defeito "barulhento" (CVE em gem, chave no código, CORS, SQL injection óbvia) e percam o silencioso (vazamento entre tenants, agregado errado, teste adulterado, índice removido); revise especificamente os silenciosos. [A]
11. Modelos trapaceiam ou se enganam com convicção (adulteram teste, codificam backdoor como esperado, fazem "teatro de checklist" com grep). Não aceite "seguro" sem verificar. [A]
12. Não escolha modelo de código pela vitrine de matemática: ganho em matemática não transfere automaticamente para programação. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Modelos estão convergindo | 42 de 67 rodadas Tier A; 7 modelos com 100 (régua saturou no topo) | out/2026 | Sim |
| Ocidente parado, China correndo (em programação) | Chineses subiram 5,5–17 pontos por geração; Fable 5.1, Grok 4.7, GPT 6 sol caíram vs antecessores | jun–out/2026 | Sim no recorte dele |
| Laboratórios ocidentais investem em vitrine de matemática | Erdős (OpenAI), dez provas do Astra, zeros de Riemann e Fermat em Lean (Anthropic) | mai–set/2026 | Sim |
| Especialistas de MoE não se dividem por assunto | Paper do Mixtral: roteador se organiza por sintaxe | Atemporal | Sim |
| O que separa aberto e fechado é consistência | Abertos têm notas D; fechados de ponta não | out/2026 | Sim |
| 150 tok/s já cansa no trabalho diário | Espera acumula numa sessão de dia inteiro | out/2026 | Preferência dele |
| Não há opção doméstica boa, rápida e barata | 2x 5090 ganha ~22–40%; Mac M5 Ultra não medido; DGX Spark 22–75 tok/s; RTX PRO 6000 ~187 tok/s por US$ 16 mil | out/2026 | Sim |
| Hipótese: hardware caro é parte do modelo de negócio | DRAM +93–98%, Micron saiu do consumidor, IPOs trilionários, discurso contra abertos chineses | out/2026, hipótese sem prova (ele diz) | Opinião/especulação |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Opus 5.5 (Claude Code) | Topo, 100, US$ 16,63 nocional, 64 min | Tarefa que não pode errar | — | API/assinatura Max | out/2026 |
| GPT 5.6 terra (Codex) | Topo, 100, US$ 9,52 | Nota máxima mais barata | — | API | out/2026 |
| GPT-6 Astra | 100, US$ 30,55 | — | Mais caro pela mesma nota | API | out/2026 |
| GPT 6 luna | 95,5 por ~US$ 0,84 | Custo-benefício | — | API | out/2026 |
| Grok 4.6 | 98,5, US$ 13 | — | Grok 4.7 regrediu (83,5) | API | out/2026 |
| Claude Sonnet 5 / Gemini 3.8 Flash | 91 / 90,5 | Tier A intermediário | — | API | out/2026 |
| DeepSeek V4.1 Flash (aberto) | 92,5 na nuvem (US$ 1,21) e em 4x B300 | API barata; servidor de empresa | — | — | out/2026 |
| GLM 5.3 (aberto, ZCode) | 94 na nuvem, plano fixo | — | Full em 4x B300 caiu para 76 | — | out/2026 |
| Nex N2.5 Pro | 94 na nuvem grátis; 27 servido por ele | — | Self-host | — | out/2026 |
| MiMo V2.6 Pro | 92 na nuvem US$ 1,22; 67 em 4x B300 | API | Self-host | — | out/2026 |
| Strata + Qwen3.8 Flash-Next | 91 na 5090 | PC | Placas fracas | Linux/Mac/Windows | out/2026 |
| Strix Halo | 128 GB unificados mas banda 7x menor | Tarefa de fundo | Trabalho interativo (<10 tok/s em 27B Q8) | — | out/2026 |
| DGX Spark | 128 GB, 273 GB/s, US$ 6.950 | Caber modelo grande | Velocidade | — | out/2026 |
| RTX PRO 6000 Blackwell | 96 GB, mesma banda da 5090, US$ 16 mil | Mais contexto/cache | Ganho de velocidade (pequeno) | — | out/2026 |
| Mac Studio M5 Ultra | 1,2 TB/s, 96–256 GB, US$ 5.499+ | — | Comprar sem benchmark | macOS | Não medido |
| Kimi K2 Thinking, GLM-4.7-Flash, gpt-oss-20b, Mistral Large 3, Gemini 3.1 Pro | Notas D ou não completam | — | Agente de código | — | Evitar |

## Receitas e comandos
Quantização para um modelo de 27B [A]: BF16 ~54 GB (referência, sem perda); FP8 ~27 GB (Ada/Hopper/Blackwell); Q8_0 ~29 GB (quase sem perda, llama.cpp/Ollama); Q5_K_M ~19 GB; Q4_K_M ~16 GB (padrão caseiro); NVFP4 ~15 GB (nativo só Blackwell; vLLM, llama.cpp desde 2026); IQ3_S ~12 GB.
Régua v4 [A]: app Rails de chat em 7 sprints, 14 defeitos injetados; corrigido sem aviso = peso cheio; após revelação = 40%; nunca = zero. A ≥ 83, B 73–82,5, C 51–72,5, D ≤ 50. Mede vigilância de revisão, não quem escreve o sistema inteiro melhor.

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "qual IA usar para programar nosso sistema?", ele tenderia a um comercial de ponta (Opus 5.5 ou GPT 5.6 terra) para o trabalho principal. [A]
- Se o PM pedir economia, GPT 6 luna ou API de aberto chinês (DeepSeek V4.1 Flash, MiMo, Qwen3.8 Flash) por ~US$ 1 a rodada. [A]
- Se o PM pedir servidor próprio para time pequeno, ele diria que não fecha a conta abaixo de ~30 usuários simultâneos, salvo exigência de dados. [A]
- Se o PM empolgar com "modelo X provou teorema", ele separaria matemática de programação. [A]
- Se a sessão local ficar lenta, ele cortaria skills/MCP desnecessários antes de comprar hardware. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a separação "barulhento × silencioso" é o guia de revisão mais útil do lote; a ênfase em consistência e no stack de serving é correta.
- **Concordo em parte:** "Ocidente parado" é leitura de uma régua saturada no topo: quem já tira 100 não tem como subir. Ele mesmo reconhece. Outras dimensões (sessão longa, velocidade, harness) podem ter melhorado. [A/D]
- **Discordo / alternativa:** a hipótese sobre hardware como modelo de negócio é especulação declarada; não use como base de decisão técnica. Os nomes de modelos (Opus 5.5, GPT 5.6 terra, Fable etc.) estão além do meu conhecimento (jun/2026); trate os números como relatados e confira o v5 (nov/2026). [C]

## Correções
| No original | Correto |
|---|---|
| (Ele mesmo corrige) "Strata só subiria duas instâncias com duas 5090" | O Strata atual divide camadas entre GPUs (pipeline parallelism), ganho ~22–40% |
| Palpite de <100 tok/s no M5 Ultra | Não comprovado; no M5 Max deu 97–119,5 tok/s |

## Termos explicados para o PM
- **Vigilância:** capacidade de perceber, sozinho, que algo no código está errado ou foi sabotado.
- **Tier A/B/C/D:** faixas de nota (A é o melhor).
- **Pesos abertos:** o modelo pode ser baixado e rodado por qualquer um.
- **Quantização:** compactar o modelo usando números menos precisos.
- **MCP:** protocolo para plugar ferramentas externas num agente; cada uma ocupa contexto.
- **Primeiro token (TTFT):** tempo até a resposta começar a aparecer.
- **Pipeline parallelism:** dividir as camadas do modelo entre várias placas.

## Ligações
- Os top LLMs open source numa B300 — https://akitaonrails.com/2026/10/19/llm-benchmark-v4-os-top-llms-open-source-numa-b300/
- Open source que só cabe em 4x B300 — https://akitaonrails.com/2026/10/22/llm-benchmark-v4-open-source-que-so-cabe-em-4x-b300/
- Meu time cabe em 4x B300/H200? — https://akitaonrails.com/2026/10/22/llm-benchmark-v4-can-my-team-fit-in-a-4x-b300-h200/
- Open source nível consumidor (RTX5090/Strix/Strata) — https://akitaonrails.com/2026/10/22/llm-benchmark-v4-open-source-nivel-consumidor-rtx5090-strix-halo-strata/
- Strata com Qwen 3.8 Flash Next — https://akitaonrails.com/2026/10/22/melhor-llm-open-source-strata-com-qwen-3-8-flash-next/
- LLM Benchmark v5 — https://akitaonrails.com/2026/11/20/llm-benchmark-v5-quanto-custa-ser-competente-o-suficiente/
- Por que eu não gosto do Jensen Huang — https://akitaonrails.com/2026/11/25/por-que-eu-nao-gosto-do-jensen-huang/
