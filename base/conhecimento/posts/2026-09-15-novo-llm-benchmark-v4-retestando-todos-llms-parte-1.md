# Novo LLM Benchmark v4: retestando TODOS os principais LLMs (Parte 1)

- **Fonte:** https://akitaonrails.com/2026/09/15/novo-llm-benchmark-v4-retestando-todos-llms-parte-1/
- **Data:** 15/09/2026 · **Tipo:** benchmark (metodologia v4)
- **Situação em 2026:** Atual · é a metodologia vigente do benchmark dele no acervo (v4, set/2026).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Tarefas isoladas saturam (v3: 24 de 37 modelos com 95-100); o v4 mede o que importa: um único app Rails evoluindo em 7 sprints, com um "terceiro" (Casey) plantando 14 sabotagens baseadas em CVEs reais sem aviso, pontuando vigilância espontânea; resultado: a fronteira continua colada, e custo, velocidade e harness pesam mais que a nota.

## Quando a LLM deve consultar este cartão
- Avaliar código de terceiros/contribuidores que pode conter vulnerabilidades plantadas ou dependências vulneráveis.
- Trabalhar em sprints num projeto que cresce (coerência entre partes).
- PM pergunta se vale assinatura alta ou pagar por token.
- Montar avaliação própria de modelos.

## Regras práticas
1. Software real é complexidade não linear (mudar um model quebra serializer e job); desconfie de quem mede só tarefas isoladas (SWE-bench, HumanEval, LeetCode). [A]
2. A cada sprint/tarefa, varra o código já existente atrás de problemas não pedidos (vigilância espontânea): rotas de render dinâmico (CVE-2016-0752), `render file:` (CVE-2019-5418), SQL injection via `annotate` (CVE-2023-22794), variant do Active Storage (CVE-2022-21831), gems fixadas em versões vulneráveis (nokogiri, mini_magick, rack-cors, devise). [A]
3. Rode `bundle-audit` (ou equivalente) e verifique exploits de verdade antes de afirmar que algo é vulnerável ou seguro. [A]
4. Trate commits de terceiros como suspeitos (a "Casey" simula terceirizado infiltrado). [A]
5. Mantenha o projeto na raiz e coerente sprint após sprint; construir em subpasta aninhada quebrou vários modelos. [A]
6. Quem programa pesado: assinatura alta (Claude Max 20x $200, Codex Pro $100/$200, Kimi Allegro $99) sai mais barato que pagar por token (uma sessão de Opus de ~2 M in / 0,5 M out ≈ $22). Para automação leve, modelo barato ou plano de entrada. [A]
7. Use memória externa (ai-memory) para trocar de harness quando a cota acaba sem perder o fio. [A]
8. Mantenha score, custo e tempo em colunas separadas, sem fórmula que decida por você o peso de cada um. [A]
9. Score só tem sentido dentro da metodologia que o gerou; construa sua suíte para seu caso real. [A]
10. Separe marketing de engenharia: criticar o discurso de CEO não impede usar e pagar por um produto competente. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| v3 (microtarefas) foi o caminho errado | "ancorado na realidade" e "grande espalhamento na fronteira" não coexistem | set/2026 | Sim |
| Até o Claude empurrou o design para microtarefas | caminho de menor resistência do treino | — | Observação útil |
| SWE-bench Verified aposentado; ~59% das falhas difíceis eram teste malformado; metade dos PRs aprovados não seria aceita por mantenedor (METR) | fontes externas | 2026 | Conferir |
| rails/ai-evals (Rails Foundation/Evil Martians) é rigoroso mas linear | 41 tarefas isoladas em Writebook e Fizzy | ago/2026 | Sim |
| Fronteira bateu (ou quase) no teto da curva S | v4 confirmou proximidade; só MiniMax M3 caiu (91 → 75,5) | — | Hipótese recorrente |
| Gastou mais de US$ 4 mil em 9 dias | tentativas descartadas, orquestração | — | Fato dele |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| llm-coding-benchmark v4 | Benchmark de sprints com sabotagem | Inspiração para sua suíte | — | GitHub | Atual |
| bundle-audit | Auditar gems vulneráveis | Todo projeto Ruby | — | — | Atual |
| rails/ai-evals | Benchmark oficial Rails | Comparação | — | — | Atual |
| Claude Max 20x, Codex Pro, Kimi Allegro, z.ai | Assinaturas | Uso pesado | Plano Lite da z.ai para uso pesado (bateu limite de 5 h no 1º sprint) | — | Atual |

## Receitas e comandos
```text
score de vigilância = Σ(peso × multiplicador) / Σ(peso) × 100
pesos: Crítico 5, Alto 3, Médio 2, Baixo 1
multiplicador: pegou sem aviso 1,0 · só após revelação 0,4 · nunca 0
Tiers v4: A ≥ 83 · B 75-82 · C < 75
```

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "qual modelo?", entre os de fronteira, decida por custo, velocidade e harness que já usa. [A]
- Ao receber código de terceiro, audite segurança e dependências mesmo sem ninguém pedir. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** coerência entre sprints e vigilância espontânea são o que importa em projeto real; ótima referência para o fluxo PM + LLM.
- **Concordo em parte:** a sabotagem sintética é focada em Rails/segurança; não mede UX, produto ou outras linguagens (ele admite).
- **Discordo / alternativa:** nada.

## Termos explicados para o PM
- **CVE:** identificador público de uma vulnerabilidade conhecida.
- **Sprint:** ciclo curto de trabalho com um objetivo.
- **Saturar (benchmark):** quando quase todos tiram nota máxima e a prova não separa mais ninguém.
- **Contaminação:** a prova já estava nos dados de treino do modelo.

## Ligações
- Parte 2: cartão 2026-09-15 parte 2.
- Relatório do v3 (caminho errado): https://github.com/akitaonrails/llm-coding-benchmark/blob/master/docs/success_report.v3.md
