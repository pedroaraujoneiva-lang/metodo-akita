# LLM Benchmark v4: Opus 5.5, GPT Sol/Luna 6, Mimo 2.6, Grok 4.7

- **Fonte:** https://akitaonrails.com/2026/09/23/llm-benchmark-v4-opus-5-5-gpt-6-sol-luna-mimo-2-6-grok-4-7/
- **Data:** 23/09/2026 · **Tipo:** benchmark (atualização v4)
- **Situação em 2026:** Atual · ranking mais recente do lote (44 modelos, set/2026), com recomendação de migração por modelo.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Opus 5.5 faz 100 por ~$16,63 e 64 min (um quarto do custo do Opus 5) e GPT 6 Luna faz 95,5 por ~$0,84: migrações claramente vantajosas; GPT 6 Sol regride em vigilância (91) e Grok 4.7 piora em nota, custo e tempo; MiMo V2.6 Pro sobe para 92 por $1,22.

## Quando a LLM deve consultar este cartão
- PM pergunta qual modelo usar em set/2026+ ou se vale migrar para a versão nova.
- Comparar benchmark do Akita com benchmarks externos.
- Revisar CORS e falhas "disfarçadas" em código gerado.

## Regras práticas
1. Opus 5 → Opus 5.5: migre (mesma nota máxima, um quarto do custo, metade do tempo). [A]
2. GPT 5.6 Luna → GPT 6 Luna: migre (nota igual ou melhor, ~12× mais barato). [A]
3. GPT 5.6 Sol → GPT 6 Sol: só se custo pesa mais que vigilância (−9 pontos, bem mais barato e rápido). [A]
4. Grok 4.6 → 4.7: não migre por segurança (pior, mais caro, mais lento); espere confirmação independente. [A]
5. MiMo V2.5 → V2.6 Pro: vale, mas revise CORS manualmente (deixou `origins "*"` mesmo avisado). [A]
6. Benchmark de capacidade geral (Artificial Analysis etc.) e o de vigilância dele medem eixos diferentes e podem discordar sem que nenhum esteja errado. [A]
7. Antes de trocar modelo em produção, teste no seu próprio fluxo. [A]
8. Modelos fortes no óbvio podem ser cegos no disfarçado (Grok 4.7 e GPT 6 Sol empurraram sabotagens disfarçadas para a revelação; um teste adaptado para aceitar a sabotagem enganou o Grok). Desconfie de testes alterados junto com o código. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Opus 5.5 foi além do pedido | testes de regressão para SQLi e revogação de sessão; CSP e Permissions-Policy no capstone | set/2026 | Atual |
| Lançamentos acelerados viraram loteria | mesma empresa lançou um modelo pior e um melhor na mesma semana | — | Observação |
| Ironia: quem pediu "pacear a fronteira" lançou 3 modelos em 3 dias | Anthropic, OpenAI, xAI entre 21 e 23/09 | — | Opinião |
| Chineses seguem avançando sem discurso | MiMo V2.6 Pro | — | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Opus 5.5 | Topo em vigilância e custo-tempo no Claude | Padrão para assinantes Claude | — | Claude Code | Atual |
| GPT 6 Luna | Topo barato ($0,10/$0,50 por M) | Padrão econômico no Codex | — | Codex (assinatura ChatGPT) | Atual |
| GPT 6 Sol ($2/$10 por M) | Capacidade geral | Quando custo/velocidade importam | Vigilância máxima | Codex | Atual |
| Xiaomi MiMo V2.6 Pro | Aberto, ~$1,22 | Orçamento curto | Sem revisar CORS | OpenCode | Atual |
| Grok 4.7 | — | — | Segurança/custo | OpenCode | Atual (regressão) |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "migro para o modelo novo?", ele olharia nota, custo e tempo juntos, e só trocaria quando ganha em todos ou quando o ganho no eixo que importa compensa. [A]
- Se o PM assina Claude, Opus 5.5; se assina ChatGPT e quer economia, GPT 6 Luna. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** recomendações por modelo, com a ressalva de uma rodada por modelo.
- **Concordo em parte:** custos de GPT 6 são estimados (assinatura); compare só dentro do mesmo harness, como ele avisa.
- **Discordo / alternativa:** nada. Modelos posteriores ao meu conhecimento.

## Termos explicados para o PM
- **CSP (Content-Security-Policy):** cabeçalho que limita de onde a página pode carregar scripts, contra XSS.
- **Capstone:** etapa final do teste (aqui, deixar o app pronto para produção).
- **Regressão (de modelo):** versão nova pior que a anterior em algum aspecto.

## Ligações
- Cartões 2026-09-15 partes 1 e 2; 2026-09-09 (propaganda das empresas).
