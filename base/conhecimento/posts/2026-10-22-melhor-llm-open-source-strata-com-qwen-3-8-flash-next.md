# Melhor LLM Open Source: Strata com Qwen 3.8 Flash Next

- **Fonte:** https://akitaonrails.com/2026/10/22/melhor-llm-open-source-strata-com-qwen-3-8-flash-next/
- **Data:** 22/10/2026 · **Tipo:** tutorial + análise de hardware
- **Situação em 2026:** Atual · a receita de LLM local Tier A em casa recomendada por ele em out/2026; depende de hardware caro e de um motor novo.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O motor Strata faz o Qwen3.8 Flash-Next (MoE de 125B, 6B ativos) rodar numa RTX 5090 usando a VRAM como cache de especialistas e a RAM como estoque, e fez 91 (Tier A) a ~159 tok/s; para ele é a primeira vez que LLM local para programar fica "quase bom o suficiente", mas exige no mínimo uma 5090 + 96 GB de RAM + CPU forte.

## Quando a LLM deve consultar este cartão
- O PM quer rodar um modelo de IA de código no próprio PC (sem nuvem, código sem sair da máquina).
- Avaliar se o computador do PM aguenta LLM local.
- Configurar OpenCode ou Claude Code apontando para um servidor local.
- Escrever serviço que sobe/derruba um processo pesado sob demanda (proxy, systemd).

## Regras práticas
1. Para LLM local servir trabalho de programação de verdade, o mínimo é RTX 5090 (32 GB) + 96 GB de RAM + CPU forte; com menos, conte com velocidade menor, contexto mais curto e o PC sofrendo. "PC batata não roda." [A]
2. Em máquina local, o gargalo da geração é a banda de memória, não o cálculo: GDDR7 da 5090 ~1,8 TB/s; Strix Halo ~256 GB/s (7x mais lenta); DDR5 ~60–100 GB/s; PCIe 5.0 x16 ~64 GB/s. Compare banda antes de comparar memória total. [A]
3. Antes de olhar tokens/s, veja quanto contexto o servidor aguenta sem desabar: para ele, 256 mil tokens é o mínimo para trabalho longo com agente; com 128 mil o agente compacta toda hora e perde detalhe. [A]
4. Não deixe um modelo pesado ocupando RAM e GPU o dia todo: um proxy que sobe o motor na primeira requisição e derruba após 10 min sem tráfego devolve a máquina. [A]
5. Num vigilante de inatividade para modelos que raciocinam, conte requisições em voo e zere o relógio a cada byte do stream: o modelo pode ficar mais de 10 min "pensando" sem emitir nada. Ponha um teto (1 h) para requisição vazada não prender a GPU. [A]
6. Quando um processo intermediário (proxy) perde o upstream no meio do stream, emita um erro explícito em vez de fechar calado; senão o agente vê um turno vazio e parece travado. [A]
7. Instalador `curl | sh`: baixe, leia (`less`) e só então rode. [A]
8. Se o desktop ficar instável com VRAM no limite, devolva um pouco de VRAM ao sistema (`--vram-elastic`) aceitando cache menor. [A]
9. O Strata atende uma requisição por vez por padrão: subagentes em paralelo entram em fila. [A]
10. A primeira mensagem de cada sessão é lenta (lê o prompt inteiro; README: ~60 s por 30 mil tokens em placa menor; na 5090 ~100 mil em 16–20 s). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Strata é a única resposta séria para modelo bom em casa | 91 Tier A numa 5090, a 1,5 ponto da B300 | out/2026 | Sim, no momento |
| Sua máquina (7950X3D, 96 GB, 5090) é o mínimo | Mesmo nela ocupa 88/92 GB de RAM, swap, <800 MB de VRAM livre | out/2026 | Sim |
| No dia a dia não sente muita diferença para Claude Code ou OpenCode com GLM/Kimi na nuvem | >150 tok/s, ferramentas sólidas; nuvem anda mais lenta por demanda | out/2026 | Opinião pessoal, ainda um pouco menos responsivo |
| Memória virou artigo de luxo | DRAM quase dobrou num trimestre; Micron saiu do consumidor; 5090 a 2,5–5x o preço sugerido | 2026 | Sim (conforme fontes dele) |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Strata (MIT, C++/CUDA, base llama.cpp/ggml) | Servir Qwen3.8 Flash-Next em PC com cache de especialistas | LLM local Tier A em casa | PC sem GPU dedicada, <32 GB RAM+VRAM, sem SSD | NVIDIA, AMD (inclui Strix Halo), Intel Arc, Mac; API OpenAI e Anthropic em localhost | Atual (novo) |
| Qwen3.8 Flash-Next IQ3_S | Modelo aberto, 91 no v4 via Strata | Local | — | ~84 GB em disco + 7 GB MTP; ~64 GB RAM | Atual |
| OpenCode | Harness; provider `@ai-sdk/openai-compatible` | Usar modelo local | — | Terminal | Atual |
| Claude Code | Também funciona via `ANTHROPIC_BASE_URL` | — | — | Terminal | Atual |
| systemd (serviço de usuário) | Manter proxy de pé desde o login | Linux | — | Linux | Atual |
| btop | Monitorar CPU/RAM/GPU | — | — | Linux | Atual |
| RTX 5070 12 GB | Strata a ~53 tok/s (dado do autor) | Entrada | — | — | Atual |

## Receitas e comandos
Instalação (Linux/Mac) [A]:
```bash
curl -fsSL https://github.com/Niko1221/Strata/releases/latest/download/install.sh -o install.sh
less install.sh
sh install.sh
strata launch                 # guiado
strata launch --status / --stop
strata monitor --url http://127.0.0.1:8080
strata connect opencode --write   # escreve config do OpenCode com backup
```
Argumentos principais da config dele [A]: `--expert-cache auto`, `--prefill auto`, `--spec 4 --spec-min-p 0.5`, `--mtp <dir>`, `--max-context 262144`, `--kv int8`, `--kv-resident 32768`, `--vram-elastic`. Subir de 128k para 256k custou ~10% de velocidade (190 → 175 tok/s); qualidade com 256k não re-testada.

OpenCode (trecho) [A]: provider `openai-compatible` com `baseURL http://127.0.0.1:8080/v1`, `apiKey "local"`, modelo com `"reasoning": true`, `"tool_call": true`, `limit: {context: 262144, input: 229376, output: 32768}` (OpenCode precisa de `limit.input`).
Claude Code [A]: `ANTHROPIC_BASE_URL=http://127.0.0.1:8080` e `CLAUDE_CODE_MAX_CONTEXT_TOKENS` igual ao contexto.

Proxy sob demanda [A]: Python puro na porta 8080; responde `/v1/models` sem acordar o motor; primeira requisição de chat sobe o Strata numa porta interna (~40 s); repassa streaming; derruba após 600 s ociosos, nunca com requisição em voo (teto 1 h); serviço `~/.config/systemd/user/qwen-strata.service` com `systemctl --user enable --now`.

## Como o Akita decidiria (heurísticas)
- Se o PM quiser IA de código local num notebook comum, ele diria que não vai funcionar bem; use nuvem. [A/D]
- Se o PM já tem 5090 + 96 GB e quer privacidade/custo zero, ele recomendaria Strata + Qwen3.8 Flash-Next + OpenCode com 256k de contexto. [A]
- Se um processo caro fica ocioso, ele faria subir sob demanda e desligar sozinho. [A]
- Se algo "para do nada", ele procuraria um timeout que confunde silêncio com inatividade. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** banda de memória como métrica principal; contexto antes de tok/s; o desenho do proxy (contador em voo, relógio por byte, erro honesto) é boa engenharia geral.
- **Concordo em parte:** "quase bom o suficiente para substituir a nuvem" vale para quem já tem o hardware; comprar o hardware hoje (preços inflados) raramente compensa contra API. [D, a partir dos próprios números dele]
- **Discordo / alternativa:** para o PM, que não é dev e provavelmente não tem 5090, o caminho racional é API (comercial ou modelo aberto barato) e deixar local como experimento. [C] Strata é projeto novo de um autor; avaliar maturidade e segurança antes de adotar em empresa. [C]

## Termos explicados para o PM
- **VRAM:** memória da placa de vídeo, muito rápida.
- **Banda de memória:** quantos dados por segundo a memória entrega; define a velocidade da IA local.
- **Cache de especialistas:** guardar na placa as partes do modelo mais usadas, e o resto na RAM.
- **Contexto:** quanto texto o modelo "lembra" de uma vez na conversa.
- **Compactação:** quando o agente resume a conversa para caber no contexto, perdendo detalhes.
- **Proxy:** programa intermediário que recebe os pedidos e repassa.
- **systemd:** gerenciador de serviços do Linux que mantém programas rodando.
- **Swap:** usar o disco como RAM extra; muito mais lento.

## Ligações
- LLM Benchmark v4: open source nível consumidor (RTX5090/Strix Halo/Strata) — https://akitaonrails.com/2026/10/22/llm-benchmark-v4-open-source-nivel-consumidor-rtx5090-strix-halo-strata/
- LLM Benchmark v4: o veredito de open source — https://akitaonrails.com/2026/10/22/llm-benchmark-v4-o-veredito-de-open-source-ate-out-2026/
- LLM Benchmark v4: meu time cabe em 4x B300/H200? — https://akitaonrails.com/2026/10/22/llm-benchmark-v4-can-my-team-fit-in-a-4x-b300-h200/
- LLM Benchmark: melhores LLMs open source pra hardware caseiro — https://akitaonrails.com/2026/10/27/llm-benchmark-melhores-llms-open-source-hardware-caseiro/
