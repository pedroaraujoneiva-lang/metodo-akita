# Novo LLM Benchmark: refiz todos os testes!

- **Fonte:** https://akitaonrails.com/2026/07/30/novo-llm-benchmark-refiz-todos-os-testes/
- **Data:** 30/07/2026 · **Tipo:** benchmark (v2, nova metodologia)
- **Situação em 2026:** Superado · o v2 foi substituído pelo v4 (set/2026); permanecem úteis a especificação da prova (lista do que um app com LLM precisa ter), os tiers A.1/A.2/B/C/D e a fase de auto-revisão honesta.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O v1 saturou; o v2 tem três fases (construir, validar ao vivo, auto-revisar com honestidade), cada família roda no seu harness nativo, e 24 modelos passam do piso (Tier A); Fable 5 lidera (96), Sonnet 5/Opus 5/Kimi K3 empatam em 95, e Terra é o GPT mais racional.

## Quando a LLM deve consultar este cartão
- Especificar requisitos de um app com chat/LLM (streaming, tools, persistência, orçamento).
- Escolher harness para um modelo (Claude Code, Codex, Kimi CLI, grok CLI, Antigravity, OpenCode).
- Pedir auto-revisão ao agente ao fim de uma tarefa.
- PM pergunta se modelos chineses ou "tier menor" servem.

## Regras práticas
1. Rode cada modelo no harness nativo dele quando existir (Claude → Claude Code; GPT → Codex; Kimi → Kimi CLI); OpenCode isolado como fallback. [A]
2. Ao fim da tarefa, peça ao agente uma auto-revisão objetivo a objetivo como PASS/PARTIAL/FAIL, citando arquivo, linha, teste ou comando, e o que ainda está quebrado. Um FAIL honesto vale mais que um PASS otimista. [A]
3. Saber programar e saber revisar o que programou são capacidades diferentes; confira a auto-revisão contra o código. [A]
4. Checklist de app com LLM (requisitos do v2): streaming real por token; payload multi-turn sem duplicar a mensagem atual, com teste da array exata enviada; persistência que sobrevive a restart e a 2 workers, com TTL e limites de quantidade e bytes; tools com a API real; structured output; orçamento de tokens por conversa; system prompt; preflight de credencial; estados degradados; turnos falhos fora do histórico; RuboCop/Brakeman/bundle-audit limpos; Docker de produção non-root; nenhum segredo. [A]
5. Validação ao vivo, não README: subir, ver tokens chegando, forçar chamadas de tools, conversa com dois workers, reiniciar e conferir histórico, rodar testes e gates, `docker build`, mensagem real dentro do Compose. [A]
6. Não escolha o tier "maior" por reflexo: Sonnet 5 empatou com Opus 5, mais rápido; Terra empatou com Sol custando um terço. [A]
7. Leitura de tiers: A.1 (90+) fronteira; A.2 (83-89) recomendável com revisão mais atenta; B (73-82) não para trabalho autônomo; C (51-72) só tradução/resumo/classificação/agentes simples; D (≤50) inconsistente. [A]
8. Custo: primeira pergunta é qual assinatura você já paga e quanto limite resta; em API/automação o custo por execução volta ao centro. Conte cache hits (Terra: 21 de 21,7 milhões de tokens eram cache). [A]
9. Modelos locais não servem para agente de código autônomo em 2026; servem para tradução, classificação, resumo e privacidade/offline. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Fable 5: melhor pacote qualidade + tempo | 96 em 46 min | jul/2026 | Superado pelo v4 |
| Kimi K3: melhor custo-benefício entre os líderes | 95 por ~$6 | jul/2026 | Ver v4 |
| Opus 5 caro e lento nesta prova | 78 min, $38,91, 56,8 M tokens | — | Ver v4 |
| GPT 5.6 Terra: melhor equilíbrio no Codex | 93, Redis WATCH/MULTI + lock distribuído | — | Ver v4 |
| "Modelo chinês só como alternativa barata" ficou velho | Kimi, GLM, MiniMax no A.1 | — | Sim (tendência) |
| DeepSeek V4 ainda Tier B | 82/80 | — | Ver v4 |
| Grok 4.5 é campeão de velocidade | 91 em 25 min | — | Datado |
| Escolha pessoal: Claude Code e Codex | harnesses que usa todo dia | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code | Harness nativo Claude | Modelos Anthropic | — | — | Atual |
| Codex CLI | Harness nativo GPT | Modelos OpenAI | — | — | Atual |
| Kimi CLI, grok CLI, Antigravity | Harnesses nativos | Kimi, Grok, Gemini | — | — | Atual |
| OpenCode | Harness genérico | Fallback | Quando há nativo melhor | — | Atual |
| Redis `WATCH`/`MULTI` + lock distribuído | Concorrência em conversa | Vários workers | — | — | Atual |
| GLM 5.2, MiniMax M3 | Tier A lento | Se tempo não importa | Ciclos curtos (2-2,5 h) | — | Datado |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "Opus ou Sonnet?", ele olharia os dados da tarefa, não o nome do tier. [A]
- Ao entregar uma funcionalidade, ele exigiria validação ao vivo e uma auto-revisão honesta. [A]
- Se o PM quiser IA local para programar, ele diria que ainda não vale. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** harness nativo, auto-revisão, checklist de requisitos.
- **Concordo em parte:** o checklist do v2 é rico para app de produção; para um protótipo do PM, metade disso é excesso (KISS do próprio Akita). [C]
- **Discordo / alternativa:** nada.

## Correções
| No original | Correto |
|---|---|
| v1: Sonnet 5 = 58 (API alucinada) | No v2, com Claude Code e requisitos explícitos, 95; o v1 representava mal o modelo (o próprio Akita diz que os números não são comparáveis) |

## Termos explicados para o PM
- **Structured output:** pedir ao modelo uma resposta num formato fixo (ex.: JSON com campos definidos).
- **Tool (ferramenta):** função que o modelo pode chamar (ex.: calculadora, hora do servidor).
- **Wall clock:** tempo real decorrido, do início ao fim.
- **Blended:** custo médio misturando tokens normais e de cache.

## Ligações
- Relatório v2: https://github.com/akitaonrails/llm-coding-benchmark/blob/master/docs/success_report.v2.md
- Cartões 2026-07-25 (Opus 5), 2026-08-15, 2026-09-15 (v4).
