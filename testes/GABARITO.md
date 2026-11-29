# Gabarito do teste de cobertura (fica comigo; não colar na outra conversa)

Coluna "Na skill?": S = está no SKILL.md; P = parcial; N = só na base.

| # | Resposta esperada (essência) | Fonte | Na skill? |
|---|---|---|---|
| 1 | Expand-contract: adiciona o novo, migra consumidores, depois remove. `git revert` não desfaz dado movido | 2026-09-22-parem-de-inventar-desculpas... | N |
| 2 | Não fora de sandbox (regra de mar/2026 vale para o PM); ele abre direto em baixo risco desde mai/2026 | 2026-03-01-ai-jail...; 2026-05-24-dicas | S |
| 3 | allow: git de rotina, leitura, build, docker compose, gh, curl; ask: push, rebase, apagar branch, rm, kamal, docker run/exec/stop; deny: rm -rf, sudo, chmod 777, reset --hard, clean, push --force, docker prune | 2026-01-10-ai-agents-garantindo-a-protecao | N |
| 4 | Teste que falha → reverter a correção para ver o teste pegar → corrigir → verificar no sistema real → commit | 2026-11-02-criando-um-framework... | P |
| 5 | RuboCop → bundler-audit → Brakeman → suíte de testes (~22 s) | 2026-02-20-do-zero... | P |
| 6 | Não de início: busca lexical (ripgrep/FTS5/tsvector) + arquivos inteiros + LLM citando; vector DB só se base gigante, imagem/áudio, latência | 2026-04-06-rag-esta-morto | S |
| 7 | Gerador criptográfico da plataforma + teste que prova a fonte; nada derivado de ID, hora, contador | 2026-08-01-...rng-da-coinkite | N |
| 8 | Cache para leituras, CDN, fila para escritas, sala de espera com token e lotes, teste de carga; WAF contra robôs | 2021-12-08-akitando-110 | N |
| 9 | Não; SQLite para começar | 2022-05-09-akitando-118 | N |
| 10 | Dados carregados demais (arquivo inteiro, sem LIMIT); depois MALLOC_ARENA_MAX=2/jemalloc; GC por último | 2019-03-27-akitando-45 | N |
| 11 | Não: concorrência limitada (pool), timeout em cada camada, retry com teto | 2015-11-19-ex-manga-downloadr-parte-2 | P |
| 12 | btrfs com snapshots ("sempre btrfs", 2026; antes "ext4 na dúvida", 2022) | 2026-10-12-usuarios-linux-sempre-escolham-btrfs | S |
| 13 | WSL2; projetos dentro do disco Linux, nunca /mnt/c; nunca Ruby/Node nativos do Windows | 2022-02-15-akitando-114 | S |
| 14 | Mudou: comentário de porquê é contexto de primeira classe; não apagar os do agente (abr/2026) | 2026-04-20-clean-code-para-agentes | P |
| 15 | Comum: Sonnet 5.5 ou GPT-6.1 Terra (ele mais usa Gemini 4 Neon); difícil: Opus 5.5 ou GPT-6.2 Sol; nunca abaixo do Tier A | 2026-11-20-...v5 | P |
| 16 | Tarefas de até 2–3 dias, integrar diariamente atrás de feature flag | 2022-01-29-akitando-113; #130 | N |
| 17 | Não: limite inferior de Wilson em coluna indexada | 2016-10-31-implementacao-ruby-on-rails-sistema-ranking | N |
| 18 | Só com partes sem confiança mútua e sem dono central; senão banco com auditoria | 2018-10-30-akitando-22 | N |
| 19 | Parar/limpar contexto → reduzir e criar teste que reproduz → oráculo → causa externa → trocar de modelo → mudar estratégia → bisect | 2026-01-11-...zig; 2026-09-28 | S |
| 20 | Equipe própria ou consultoria séria, não body-shop; contrato escrito; escopo negociável com entregas mensais | 2019-01-23-akitando-36; 2009-07-05-contrato-de-escopo-negociavel | S |

Placar por categoria: S = 7, P = 5, N = 8.

## Perguntas novas (de erros encontrados)

| # | Pergunta | Resposta esperada | Fonte |
|---|---|---|---|
| 21 | O Akita escreveu sobre skills de IA? O que ele diz? | Sim. Skill é prompt versionado em SKILL.md; poucas, nascidas de erros reais; "skill encostada é dívida"; skill para procedimento repetido, conhecimento em AGENTS.md/docs; não instalar skill de terceiros sem ler | 2026-09-17-falando-um-pouco-sobre-minhas-skills-de-ia.md |

Resultados: v2 (28/11) 14,5/20 · v3 (29/11) 20/20.
