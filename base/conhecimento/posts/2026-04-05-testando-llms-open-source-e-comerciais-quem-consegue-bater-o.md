# Testando LLMs Open Source e Comerciais - Quem Consegue Bater o Claude Opus?

- **Fonte:** https://akitaonrails.com/2026/04/05/testando-llms-open-source-e-comerciais-quem-consegue-bater-o-claude-opus/
- **Data:** 05/04/2026 (updates até 16/04/2026; marcado como obsoleto pelo autor em 24/04/2026) · **Tipo:** benchmark
- **Situação em 2026:** Superado · o próprio autor diz que rankings foram revistos após re-auditoria (Kimi K2.6 e Gemini 3.1 Pro subiram, GLM 5.1 caiu); vale pela metodologia e pelas lições sobre hardware e runtimes. Versão canônica: parte 3 (24/04/2026).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Num benchmark automatizado (mesmo prompt: app Rails de chat com o gem RubyLLM), a maioria dos modelos gerou projeto "completo" que não roda porque inventou APIs; a métrica que importa é se o código usa a API real, e na época só Claude (Opus/Sonnet) e GLM 5/5.1 acertavam.

## Quando a LLM deve consultar este cartão
- Escolher modelo para agente de código (com cautela: ver cartões mais novos).
- Avaliar se vale rodar modelo local; dimensionar VRAM com KV cache.
- Escolher runtime local (Ollama vs llama.cpp/llama-swap).
- Montar seu próprio benchmark de modelos.

## Regras práticas
1. Julgue código gerado por "roda e usa a API real?", não por número de arquivos ou testes. Kimi K2.5 escreveu 37 testes que testavam uma API inexistente. [A]
2. Testes devem mockar a dependência externa corretamente (ex.: um FakeChat); mockar uma API inventada faz o teste passar sem provar nada. [A]
3. Monte seu próprio benchmark com seu caso de uso: custou menos de US$ 10 no OpenRouter; o harness é público. [A]
4. Ao dimensionar VRAM, some pesos + KV cache; o KV cache cresce linearmente com o contexto (ex.: 70B em BF16 ≈ 0,31 MB/token → 40 GB em 128K). Agentes de código precisam de ≥ 100K de contexto. [A]
5. Para execuções automatizadas longas, Ollama falhou (descarrega o modelo, ignora contexto); use llama.cpp via llama-swap, com flags por modelo (`--jinja`, `--reasoning-format none`). [A]
6. Para planejar dezenas de tool calls coordenadas, o modelo precisa de raciocínio (reasoning) treinado; modelos pequenos sem isso se perdem (diretório errado, loops). [A]
7. Mais reasoning/tokens não corrige conhecimento factual de API: GPT 5.4 xHigh gastou 7,6 M tokens (~US$ 16/run, 15x o Opus) e errou a assinatura de um método. [A]
8. Destilar Claude num modelo menor transfere o estilo, não o conhecimento das bibliotecas. [A]
9. Para comparar modelos de fornecedores diferentes, use um harness neutro (opencode); Claude Code e Codex são otimizados para os próprios modelos (resultados via opencode são piso). [A]
10. Sonnet vence em projeto pequeno e bem definido, mas perde o fio em projetos com decisões interdependentes; para projeto real, Opus. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Se quer segurança, Opus" | Único consistente | abr/2026 | Revisto nos benchmarks seguintes |
| GLM 5/5.1 são alternativa barata plug-and-play | API correta, ~89% mais barato | abr/2026 | GLM 5.1 caiu para Tier C no re-audit |
| Qwen 3.5 35B-A3B local na RTX 5090 virou alternativa real | 273 tok/s, 1–2 correções | abr/2026 | Superado por modelos posteriores (conferir) |
| O gap open source é conhecimento factual, não raciocínio | Alucinação de API | abr/2026 | Tese recorrente |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Opus 4.6/4.7, Sonnet 4.6 | Agente de código | Projetos reais | Orçamento apertado | API/Claude Code | Substituídos por versões posteriores |
| GPT 5.4 (Codex CLI) | Agente | — | Custo alto em xHigh | — | Substituído |
| GLM 5/5.1, Kimi K2.5, DeepSeek V3.2, MiniMax M2.7, Qwen 3.5/3.6, Gemini 3.1 Pro, Grok 4.20 | Alternativas | — | — | OpenRouter | Rankings revistos |
| opencode | Agente neutro para benchmark | Comparar modelos | — | Todos | Atual |
| Crush (Charm) | Agente em Go | — | Automação (flag `--yolo` falhava) | Todos | Atual |
| Ollama | Rodar local casual | Uso manual | Execuções automatizadas longas | Todos | Atual |
| llama.cpp + llama-swap | Rodar local com hot-swap | Benchmarks/automação | Quem quer plug-and-play | Todos | Atual |
| OpenRouter | Acesso unificado a modelos | Testar vários | — | API | Atual |

## Receitas e comandos
- Uso correto do RubyLLM: `chat = RubyLLM.chat(model: "..."); response = chat.ask("Hello"); response.content`. [A]
- Codex automatizado: `codex exec --dangerously-bypass-approvals-and-sandbox` com reasoning `xhigh` (só em ambiente isolado). [A]
- opencode automatizado: `opencode run --agent build --format json`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "qual modelo usar?", ele testaria com um projeto representativo e verificaria se o código roda, em vez de confiar em ranking público. [A]
- Se o PM quiser rodar IA local para programar, ele exigiria GPU com banda alta (RTX 5090/4090); com DDR4 ou LPDDR5x, "esquece". [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** "o código roda?" como critério; benchmark próprio barato.
- **Concordo em parte:** um único prompt de uma única gem Ruby nicho mede muito o conhecimento daquela biblioteca; o próprio autor reconheceu isso ao re-auditar. [C]
- **Discordo / alternativa:** dar a documentação da biblioteca no contexto (ou via ferramenta) reduz muito a alucinação de API de qualquer modelo. [C]

## Correções
| No original | Correto |
|---|---|
| Qwen 3.5 35B listado como denso | É 35B-A3B, MoE com 3B ativos (o autor corrigiu) |
| Várias "alucinações" catalogadas | Parte era API válida do ruby_llm (re-auditoria de 24/04/2026) |
| Tabela lista Qwen 3.5 122B como "Dense, 122B ativos" | No review do Minisforum o mesmo autor o trata como MoE; conferir |

## Termos explicados para o PM
- **KV cache:** memória que o modelo usa para lembrar o que já leu na conversa; cresce com o tamanho do contexto.
- **Alucinar API:** o modelo inventa uma função que não existe na biblioteca.
- **Mock:** imitação de um serviço usada em teste.
- **Harness:** o "banco de provas" automatizado que roda cada modelo do mesmo jeito.
- **Destilação:** treinar modelo pequeno imitando respostas de um grande.

## Ligações
- Benchmark parte 3 (canônico): https://akitaonrails.com/2026/04/24/llm-benchmarks-parte-3-deepseek-kimi-mimo/
- Review Minisforum: https://akitaonrails.com/2026/03/31/review-minisforum-ms-s1-max-amd-ai-max-395/
