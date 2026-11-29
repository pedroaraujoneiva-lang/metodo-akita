# LLM Benchmark: Opus 5 é bom?

- **Fonte:** https://akitaonrails.com/2026/07/25/llm-benchmark-opus-5-e-bom/
- **Data:** 25/07/2026 · **Tipo:** benchmark
- **Situação em 2026:** Superado · números refeitos no v4 (set/2026, onde Opus 5.5 aparece); continua valendo como retrato do que é "engenharia defensiva" num app gerado por agente.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Opus 5 fez 95/A com o projeto mais defensivo até então (121 testes, cliente isolado, teste de guarda da API da gem), custa metade do Fable na API e vira a primeira opção; e a reauditoria derrubou o Opus 4.7 de 97 para 87 por um double-send.

## Quando a LLM deve consultar este cartão
- Escolher modelo Anthropic em jul/2026+ (Opus vs Fable).
- Projetar a integração com uma API de LLM num app (isolamento, testes, erros).
- Revisar código de chat com histórico (alternância user/assistant, falhas).

## Regras práticas
1. Isole todo acesso a uma biblioteca externa num único cliente (ex.: `Assistant::Client`) e injete a factory para testes. [A]
2. Além de mocks, escreva um teste de guarda que confirma que os métodos usados ainda existem na versão instalada da biblioteca; se a interface mudar, o CI quebra antes da produção. [A]
3. Antes de mandar histórico ao provedor: normalize a alternância user/assistant, remova respostas que falharam, não comece a janela com mensagem do assistente, limite o replay (ex.: 40 mensagens) e use repositório com TTL (`Rails.cache`). [A]
4. Separe mensagens de erro por causa: chave inválida, rate limit, falta de crédito, contexto estourado, provedor fora. [A]
5. Escape Markdown antes de gerar HTML; Dockerfile multi-stage, produção, non-root; RuboCop, Brakeman, bundler-audit, importmap audit, GitHub Actions. [A]
6. Não comite lixo (`log/`, `coverage/`); fixe o modelo mais atual. [A]
7. Preço por milhão de tokens não é custo por tarefa: o Opus 5 (metade da tarifa do Fable) custou mais no run por fazer 201 turnos e 22 milhões de cache reads em outro harness. [A]
8. Na API, comece no Opus 5 e só suba para Fable ($10/$50) com evidência de que a tarefa precisa. Na assinatura Pro/Max, Opus 5 é a escolha óbvia. [A]
9. Teste controller e service no mesmo arranjo da produção; testes separados em arranjos diferentes esconderam o double-send do Opus 4.7. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Opus 5 é muito bom e deve ser primeira opção | 95, projeto mais cuidadoso, mesma tarifa do 4.8 | jul/2026 | Superado por Opus 5.5 (set/2026) |
| 95 > 94 não prova Opus 5 > Fable | Fable pode brilhar em tarefas longas; app pequeno não mostra | — | Sim |
| Opus 4.7: 97 → 87 | double-send, erros no contexto, cookie sem limite de bytes | auditoria dele estava incompleta | Correção válida |
| Opus 5 vs GPT 5.6 Sol (92) vs Kimi K3 (89) | Sol sem system prompt e histórico no cliente; Kimi com I/O no model | — | Datado |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Opus 5 ($5/$25) | Código | Primeira opção | — | Claude Code headless, `--dangerously-skip-permissions`, assinatura Max | Superado por 5.5 |
| Claude Fable 5 ($10/$50) | Tarefas longas/complexas | Com evidência de necessidade | Por padrão | — | Datado |
| Brakeman, bundler-audit, importmap audit, RuboCop | Segurança e estilo em Rails | Sempre | — | Ruby | Atual |
| Turbo Streams com broadcast assinado e limitado | Streaming na UI | Apps Hotwire | — | Rails | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "Opus ou o modelo top mais caro?", começa no Opus e sobe só com dados. [A]
- Se o código integra com biblioteca externa, ele exigiria cliente isolado + teste de guarda da interface. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a lista de engenharia defensiva é um ótimo checklist para apps com LLM.
- **Concordo em parte:** 121 testes num app pequeno pode ser excesso; o valor está nos testes que pegam bugs reais, não na quantidade. [C]
- **Discordo / alternativa:** nada. Nomes de modelo (Opus 5, Fable 5) são posteriores ao meu conhecimento; confio no acervo.

## Correções
| No original | Correto |
|---|---|
| Rankings anteriores: Opus 4.7 = 97, líder | Reauditado para 87 (correção do próprio Akita, 25/07/2026) |

## Termos explicados para o PM
- **Engenharia defensiva:** prever falhas e tratá-las antes que cheguem ao usuário.
- **Factory:** função que cria objetos; injetá-la permite trocar por falsos nos testes.
- **TTL:** tempo de vida de um dado no cache.
- **Headless:** rodando sem interface interativa.

## Ligações
- Cartões 2026-07-19 (nota maior?), 2026-07-30 (refiz todos os testes), 2026-09-15 (v4).
