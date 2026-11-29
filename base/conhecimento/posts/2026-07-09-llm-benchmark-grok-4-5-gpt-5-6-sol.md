# LLM Benchmarks: Grok 4.5 e GPT 5.6 Sol

- **Fonte:** https://akitaonrails.com/2026/07/09/llm-benchmark-grok-4-5-gpt-5-6-sol/
- **Data:** 09/07/2026 · **Tipo:** benchmark
- **Situação em 2026:** Superado · ranking refeito no v4; a lógica de preço (cache-read, fronteira de valor, assinatura vs API, piso Tier A) segue válida e é das mais úteis do acervo.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Grok 4.5 chega ao Tier A (87) e GPT 5.6 Sol estreia com 92; uma reauditoria derruba o GPT 5.5 para 85, e a correção dos custos (cache-read) mostra que Opus custa ~$6-7 por run, não $1,10; a regra vira "Tier A como piso; na assinatura use o melhor modelo do plano; na API siga a fronteira de valor".

## Quando a LLM deve consultar este cartão
- PM pergunta quanto vai custar usar IA para programar, ou se vale assinatura vs API.
- Escolher modelo para automação/CI/pipeline (paga por token).
- Revisar Dockerfile gerado por agente.
- Revisar app de chat (mensagem duplicada no histórico, XSS).

## Regras práticas
1. Tier A é o piso: abaixo dele o modelo não é mais barato, só transfere o custo da fatura para a agenda do engenheiro (economizar $6 custa $60-100 em conserto). [A]
2. Em assinatura (Claude Max, ChatGPT Pro) dentro dos limites, o custo por token colapsa: use o melhor modelo que o plano oferece. [A]
3. Em API por token (automação, CI, pipelines, que não podem rodar em plano de consumidor), siga a fronteira de valor: maior nota por faixa de preço. Modelo fora da fronteira é escolha irracional. [A]
4. Ao estimar custo de agente, conte os tokens de cache-read (5 a 15 milhões por run); ignorá-los subestima o custo em até 6×. [A]
5. Revise o Dockerfile: imagem de produção não pode ter `RAILS_ENV=development`, rodar como root ou `CMD ./bin/dev`. [A]
6. Teste os caminhos de erro; sem eles a nota real cai (GPT 5.5: de 96 para 85). [A]
7. Chame o modelo antes de anexar a mensagem do usuário ao histórico, ou filtre-a do replay; senão cada turno vai duas vezes ("double-send"). O teste precisa usar a mesma precondição da produção. [A]
8. Escape HTML antes de formatar e tenha teste de regressão de `<script>` (XSS); não vaze detalhe de erro ao usuário; turnos que falharam ficam fora do histórico. [A]
9. Use juiz cego independente (cross-audit) e releia na mão: auditorias erram, inclusive as dele. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Opus 4.8 é o ponto doce de qualidade/preço na API | 95 por ~$6,40 | jul/2026 | Superado por Opus 5.x |
| Gemini 3.5 Flash: melhor 90+ com orçamento apertado | 93 por ~$3,55 | jul/2026 | Datado |
| Grok 4.5 e GPT 5.4 estão fora da fronteira | Grok = nota do Kimi a 5× o preço; GPT 5.4 = nota do Opus a 2,5× | — | Datado |
| GPT 5.6 Sol só compensa dentro de assinatura | na API é dominado pelo Opus 4.8 | — | Datado |
| Ele corrige números publicamente | erro de cache-read admitido | — | Postura atemporal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Opus 4.7/4.8 | Código | API e assinatura | — | Claude Code | Superado |
| GPT 5.6 Sol (Codex CLI, plano ChatGPT) | Código | Dentro de assinatura | Na API pura | — | Datado |
| Grok 4.5 | Código | — | Custo-benefício ruim | — | Datado |
| Kimi K2.6, Nex-N2-Pro | Tier A barato | Orçamento mínimo | — | OpenRouter | Datado |
| Claude Max / ChatGPT Pro | Assinaturas | Uso pessoal | Automação/CI (termos de consumidor) | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser economizar escolhendo modelo Tier B para produto, ele recusaria (ROI negativo de 10 a 15×). [A]
- Se o projeto for automação paga por token, escolheria pela fronteira de valor; se for trabalho interativo numa assinatura, o topo do plano. [A]
- Se o CI estiver verde, ainda assim olharia Dockerfile e caminhos de erro. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** piso Tier A, fronteira de valor, contar cache-read.
- **Concordo em parte:** "custo marginal zero" na assinatura ignora os limites de uso do plano, que ele próprio menciona.
- **Discordo / alternativa:** nada.

## Correções
| No original | Correto |
|---|---|
| Posts anteriores (até 01/07/2026): Opus ~$1,10 por run | ~$6,40-7,00 por run (cache-read não contado) — correção do próprio Akita |
| Gemini 3.1 Pro ~$0,40 | ~$3,10 |

## Termos explicados para o PM
- **Cache-read:** tokens que o modelo relê de um cache (mais baratos, mas em enorme quantidade num agente).
- **Fronteira de valor:** para cada preço, a melhor qualidade disponível; o que fica abaixo da linha é desperdício.
- **Assinatura vs API:** mensalidade fixa com limite vs pagar por uso.
- **XSS:** ataque que injeta script na página por texto não escapado.
- **Cross-audit cego:** um juiz avalia sem saber quem fez.

## Ligações
- Cartão anterior: 2026-07-01. Seguinte: 2026-07-17 (Kimi K3), 2026-07-19 (devo usar o que tem nota maior?).
