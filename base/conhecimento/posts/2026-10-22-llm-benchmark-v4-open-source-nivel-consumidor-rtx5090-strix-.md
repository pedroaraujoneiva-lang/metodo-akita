# LLM Benchmark v4: open source nível consumidor na RTX5090 ou Strix Halo. E o Strata?

- **Fonte:** https://akitaonrails.com/2026/10/22/llm-benchmark-v4-open-source-nivel-consumidor-rtx5090-strix-halo-strata/
- **Data:** 22/10/2026 · **Tipo:** benchmark
- **Situação em 2026:** Atual · primeiro modelo local Tier A do v4 (out/2026); traz regras duráveis sobre banda de memória, contexto como orçamento e VRAM compartilhada com o desktop.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Em PC, o abismo não é entre datacenter e consumidor, é entre o modelo certo e os outros: o Qwen3.8 Flash-Next (MoE 125B, 6B ativos) com Strata numa RTX 5090 fez 91 a 159 tok/s, enquanto na mesma placa a Ornith-35B fez 64,5 e o GLM-4.7-Flash 24; a Strix Halo cabe muito mas anda devagar.

## Quando a LLM deve consultar este cartão
- Escolher modelo local para PC/notebook do PM.
- Rodar llama.cpp/Ollama/Strata em placa NVIDIA ou AMD.
- Sessão de agente com contexto limitado (o que entra no contexto além da conversa).
- O desktop trava enquanto um modelo roda na mesma GPU.

## Regras práticas
1. Em máquina local, prefira MoE com poucos parâmetros ativos a modelo denso: a velocidade depende de quantos bytes cada token lê. O 27B denso em Q8 lê ~29 GB/token (≈9 tok/s teóricos na Strix); o Flash-Next lê ~1/10 disso. [A]
2. Não deixe um motor de inferência tomar 100% da GPU que desenha sua tela: reserve ~4 GiB, com retry e verificação, e reafirme a reserva periodicamente (a cada 30 s). Fire-and-forget que engole exceção derrubou o desktop dele. [A]
3. Trate contexto como orçamento desde o primeiro prompt num modelo local (256K vs ~1M dos Claude mais novos). [A]
4. Saiba o que entra no contexto além da conversa: system prompt, `AGENTS.md`/`CLAUDE.md`, catálogo de skills, schemas de ferramentas, MCPs, instruções de plugins, saídas de comandos, arquivos lidos e espaço para resposta. Plugin com 20 ferramentas manda 20 schemas antes de você pedir algo. [A]
5. Para usar modelo local no dia a dia: harness enxuto; plugins/MCP só quando o projeto precisar; skills pesadas sob demanda; compacte ou abra sessão nova antes do teto, registrando decisões em arquivos do projeto; reserve espaço para a saída. [A]
6. Para benchmark ou comparação justa, use configuração isolada do harness (sem plugins e MCPs globais) e o limite real de contexto do backend. [A]
7. Na RTX 5090, compile o llama.cpp para sm_120 (`-DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=120`, driver 570+); nunca `--ctx-size 0`; se der OOM no primeiro request, corte o contexto 25–50%. [A]
8. KV cache em q8_0 corta memória pela metade sem custo mensurável. Flash-attention ligado, exceto no GLM 4.7 Flash. [A]
9. Se um modelo com raciocínio entrar em loop, desligar o raciocínio (`--reasoning off`) pode destravar; memória extra não resolveu. [A]
10. Abaixo de 30 tok/s não é uso interativo; Strix Halo (Q4 12,6 / Q8 7,7 tok/s num 27B) serve para tarefa de fundo. [A]
11. Especulação só ajuda com aceitação alta e rascunhador feito para o modelo; n-gram genérico não ganhou nada no teste citado. [A]
12. Nota boa não paga produtividade: o 27B fez 80 mas em 706 minutos. [A]
13. Confira o projeto pelo autor/URL: há dois motores chamados "Strata" (o de Niko1221, C++/CUDA, é o testado; outro de Mihai Farcas, Rust/HIP). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Hardware de consumidor já serve, com o modelo e motor certos | 91 Tier A, 159 tok/s, zero nudges | out/2026 | Sim |
| Caixa para um dev hoje: 5090 + Strata + Flash-Next; Strix para fundo | Medições | out/2026 | Sim, se achar a placa |
| A fronteira comercial ainda ganha para quem precisa do máximo | 100 vs 91 | out/2026 | Sim |
| "Nem tente" o Qwen 3.8 27B local | Era o denso; o Flash-Next é outro modelo | Revisão da opinião de 19/10 | Ele mesmo esclarece |
| O problema agora é achar uma 5090 | US$ 9.300 na Newegg; ~R$ 35 mil no Brasil | out/2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| RTX 5090 (32 GB, ~1,8 TB/s) | GPU de consumidor para LLM local | Melhor opção doméstica | Preço inflado | Linux (Hyprland no caso dele) | Atual |
| Strix Halo (Ryzen AI Max+ 395, 128 GB, ~256 GB/s) | Caber modelo grande | Tarefa de fundo | Interativo | ROCm (`HSA_OVERRIDE_GFX_VERSION`, `GGML_HIP_NO_VMM`) | Atual |
| DGX Spark (128 GB, 273 GB/s) | Caixa compacta NVIDIA | — | Velocidade | — | Atual |
| Strata (Niko1221) | Expert-offload do Flash-Next; visão via `mmproj` + `--vision` | PC | — | NVIDIA/AMD/Intel/Apple | Atual |
| llama.cpp / Ollama / llama-swap | Inferência GGUF | Modelos densos/pequenos | Sem compilar para a placa | Qualquer | Atual |
| Qwen3.8 Flash-Next IQ3_S | 91 | Local | — | 5090 | Atual |
| Ornith-1.5-35B, Qwen3.8-27B, GLM-4.7-Flash | 64,5 / 80 (lento) / 24 | — | Programar | — | Evitar para código |

## Receitas e comandos
- llama.cpp na 5090: `cmake -DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=120`, driver 570+, contexto com teto explícito, KV `q8_0`. [A]
- Strix (ROCm): `HSA_OVERRIDE_GFX_VERSION`, `GGML_HIP_NO_VMM`, `-dio`. [A]
- Visão no Strata: conferir sha256 do `mmproj`, flag `--vision` e seção `vision` na config; carregamento preguiçoso fica desligado. [A]
- Reserva de VRAM para o desktop: 4.096 MiB, retry por minutos, verificação, log, reafirmação a cada 30 s; custo: cache de especialistas 11.700 → 9.700 slots, ~200 → ~150 tok/s. Alternativa: mover o compositor para a GPU integrada. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "qual modelo rodar no meu PC?", ele perguntaria primeiro a banda de memória e a placa; sem 5090 (ou equivalente), use nuvem. [A/D]
- Se o PM instalar muitos plugins/MCPs, ele cortaria para o mínimo da sessão. [A]
- Se a sessão local estiver para encher, ele registraria decisões em arquivo e abriria sessão nova. [A]
- Se o desktop travar, ele reservaria VRAM no motor em vez de aceitar travamentos. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a lista do que ocupa contexto e a disciplina de "harness enxuto" valem para qualquer agente, local ou na nuvem.
- **Concordo em parte:** "consumidor já tem Tier A" é verdade para um único modelo + motor + placa rara; é uma janela estreita.
- **Discordo / alternativa:** para o PM sem 5090, nuvem segue sendo a recomendação; o ganho de privacidade raramente compensa o custo do hardware. [C]

## Termos explicados para o PM
- **Denso × MoE:** denso usa todos os parâmetros por palavra; MoE usa só uma fração.
- **Expert-offload:** deixar parte do modelo na RAM e só o mais usado na placa.
- **KV cache:** memória da conversa que o modelo consulta a cada nova palavra.
- **ROCm:** plataforma da AMD equivalente ao CUDA da NVIDIA.
- **OOM:** "sem memória", o programa não conseguiu alocar.
- **Hyprland/Wayland:** o ambiente gráfico do Linux que ele usa.

## Ligações
- Strata com Qwen 3.8 Flash Next — https://akitaonrails.com/2026/10/22/melhor-llm-open-source-strata-com-qwen-3-8-flash-next/
- Os top LLMs open source numa B300 — https://akitaonrails.com/2026/10/19/llm-benchmark-v4-os-top-llms-open-source-numa-b300/
- Benchmark v4 parte 2 — https://akitaonrails.com/2026/09/15/novo-llm-benchmark-v4-retestando-todos-llms-parte-2/
- Melhores LLMs open source pra hardware caseiro — https://akitaonrails.com/2026/10/27/llm-benchmark-melhores-llms-open-source-hardware-caseiro/
