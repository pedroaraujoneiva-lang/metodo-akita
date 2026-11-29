# LLM Benchmark: Kimi K3 chegou no nível do Claude Opus?

- **Fonte:** https://akitaonrails.com/2026/07/17/llm-benchmarks-kimi-k3/
- **Data:** 17/07/2026 · **Tipo:** benchmark
- **Situação em 2026:** Superado · ranking refeito no v4; valem a lição sobre harness (encaixe ferramenta ↔ provedor), a análise de planos de assinatura e o "mapa" de uso por tipo de tarefa.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Kimi K3 fez 89/A, supera o Opus 4.6 e é alternativa mais barata ao Opus 4.8, mas perde em hardening, arquitetura e testes; Opus 4.8 continua a escolha quando correção importa, e assinatura barata (Moderato $19) é pequena demais para trabalho sério.

## Quando a LLM deve consultar este cartão
- Escolher plano/assinatura de IA para o PM (quanto uso cabe).
- Decidir entre assinatura e API para automação/CI.
- Erro estranho de "modelo não suporta tools" com uma ferramenta.
- Revisar app Rails gerado (estado, race condition, configuração insegura).

## Regras práticas
1. "Modelo não suporta tools" pode ser bug de encaixe entre harness e provedor (OpenCode ↔ validador de schema da Moonshot), não do modelo; teste com um probe limpo antes de concluir. [A]
2. O mesmo modelo varia muito por harness/snapshot (K2.7: 86 no OpenCode, ~68 no CLI). Compare sempre no mesmo canal. [A]
3. Para automação, CI e batch: API paga por uso (contabilidade explícita, sem quota semanal). Assinatura de consumidor não tem SLA; um 403 no meio joga trabalho fora. [A]
4. Se ficar na assinatura e o trabalho não pode parar, ative uso extra com teto de gasto. [A]
5. Plano de entrada (~$19) aguenta uma ou duas sessões pesadas por janela de 5h; para 5h/dia de coding, use um plano intermediário-alto. [A]
6. Mapa de uso dele (jul/2026): Opus 4.8 para refactor complexo, concorrência, segurança e mudança autônoma em que correção importa; K3 para trabalho interativo solo mais barato; K2.6 para automação de volume com revisão humana; GLM 5.2 como default de assinatura para rotina revisada. [A]
7. Na revisão Rails, procure: chamada de LLM dentro do model de domínio, falta de preflight da chave, mensagem sem teto de tamanho, sem rate limit, cache de produção efêmero, race em read-modify-write, erro cru do provider na UI, `config.hosts.clear`, secret gerado a cada boot (invalida sessões), `npm ci || npm install` (lockfile vira sugestão). [A]
8. Anexe a mensagem do usuário ao histórico só depois da resposta; se o provider falha, o turno não fica gravado. [A]
9. Trate ranking como evidência limitada: uma rodada por modelo, um tipo de tarefa (sem migrations, jobs, tool calls de produto). "Leia o código, rode os testes." [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Kimi deixou de ser pechincha absurda | K3 custa 3-4× o K2.6 na API | jul/2026 | Datado |
| K3 custa 40% menos que Opus 4.8 e 70% menos que Fable | tarifas oficiais | — | Datado |
| Fable é economicamente dominado | 94/93 a $10/$50 | — | Datado |
| Allegro ($99) é o primeiro plano Kimi para uso profissional | Moderato bateu cooldown no 3º run | — | Datado |
| GLM 5.2 é 43 min vs 17 min do Opus | tempo de resposta importa | — | Datado |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Kimi K3 (Kimi Code CLI) | Código interativo barato | Solo, revisado | Automação em plano pequeno | `kimi -p ... --output-format stream-json -m <model>` | Datado |
| Opus 4.8 | Código sensível | Patches críticos | — | Claude Code | Superado por Opus 5.x |
| GLM 5.2 (Z.ai, planos $18/$72/$160) | Rotina revisada | Se já paga Z.ai | Quando prazo importa | — | Datado |
| OpenCode | Harness | Modelos variados | Com Moonshot K3 (schema) | — | Atual |
| `Rails.cache` com TTL | Persistência de conversa | Apps pequenos | Cache efêmero em produção | Rails | Atual |

## Receitas e comandos
```bash
kimi -p "<prompt>" --output-format stream-json -m <model>   # fase 1
kimi -S <session_id> ...                                    # retoma a sessão (fase 2)
```
Padrão correto de turno (Ruby):
```ruby
response = build_llm_chat.ask(content)
append(Message.new(role: "user", content: content))
append(Message.new(role: "assistant", content: response.content.to_s))
```

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "qual plano assino?", ele olharia horas/dia de uso: leve → plano intermediário; 5h/dia → plano alto; automação → API. [A]
- Se a mudança for de segurança/concorrência, ele usaria o melhor modelo (Opus) mesmo custando mais. [A]
- Se uma ferramenta falhar com um modelo, ele investiga o encaixe antes de culpar o modelo. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** separar canal (API vs assinatura), mapa por tipo de tarefa, ler o código.
- **Concordo em parte:** os limites de plano observados são de um uso; ele mesmo diz que os logs de 403 não foram publicados.
- **Discordo / alternativa:** nada.

## Termos explicados para o PM
- **Harness:** programa que dá ao modelo ferramentas (ler arquivos, rodar comandos).
- **Schema de tools:** descrição formal das ferramentas que o modelo pode chamar.
- **Quota / cooldown:** cota de uso / espera até a cota voltar.
- **SLA:** garantia contratual de disponibilidade.
- **Lockfile:** arquivo que fixa as versões exatas das dependências.
- **Rate limit:** limite de pedidos por tempo.

## Ligações
- Cartões 2026-07-09 e 2026-07-19.
