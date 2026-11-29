# [Heroku] ActiveRecord::ConnectionTimeoutError: Problemas de Max Pool Size, Sidekiq e Octopus

- **Fonte:** https://akitaonrails.com/2015/10/08/heroku-activerecord-connectiontimeouterror-problemas-de-max-pool-size-sidekiq-e-octopus/
- **Data:** 08/10/2015 · **Tipo:** tutorial / troubleshooting
- **Situação em 2026:** Datado · o raciocínio de "orçamento de conexões" (processos × pool ≤ limite do banco), PgBouncer e réplica de leitura vale; as configurações mudaram: Rails 6+ tem múltiplos bancos e réplicas nativos (`connects_to`, `connected_to(role: :reading)`), dispensando Octopus; Unicorn saiu de cena; planos e limites do Heroku mudaram.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
"Could not obtain a database connection" é falta de orçamento de conexões: some web, workers e pools contra o limite do banco, use pool compartilhado (PgBouncer), mande consultas pesadas para uma réplica de leitura e configure o pool do Sidekiq de acordo com a concorrência.

## Quando a LLM deve consultar este cartão
- Erros de timeout de conexão com o banco sob carga.
- Dimensionar plano de banco, número de processos e workers.
- Separar relatórios pesados do banco principal.

## Regras práticas
1. Todo banco tem limite de conexões (Postgres padrão 100); calcule: (processos web × pool) + (processos de worker × pool) ≤ limite. [A]
2. Com servidor de threads (Puma), alinhe o pool ao número de threads (`pool: ENV["DB_POOL"] || ENV["MAX_THREADS"] || 5`). [A]
3. Com servidor de processos (fork), reconecte ao banco depois do fork. [A]
4. Workers de background seguram conexões por mais tempo; dimensione o pool do Sidekiq pela concorrência e conte essas conexões no orçamento. [A]
5. Use um pooler compartilhado (PgBouncer) para reduzir conexões ociosas; com ele, desative prepared statements se o modo exigir. [A]
6. Para relatórios e consultas pesadas, use réplica somente leitura e mande os workers pesados para ela. [A] Hoje: recursos nativos do Rails. [C]
7. Antes de tudo isso: consultas bem feitas, sem N+1 (Bullet) e com índices certos (lol_dba ajuda, mas nem todo índice sugerido é necessário). [A]
8. Monitore produção (APM). [A]
9. Não deixe app crítico em plano de banco mínimo. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Problema dele estava na configuração do Octopus (pool não repassado) | Depuração em equipe | 2015 | Octopus hoje pouco usado [C] |
| New Relic é obrigatório | Monitoramento | 2015 | Algum APM é obrigatório; há várias opções [C] |
| As contas são "de padeiro" | Aproximação | 2015 | Honesto |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| PostgreSQL (max_connections) | Banco | Padrão | — | — | Atual |
| PgBouncer | Pool de conexões compartilhado | Muitos processos | — | Linux/PaaS | Atual |
| Sidekiq + Redis | Jobs em background | Tarefas pesadas | — | Ruby | Atual (Solid Queue é alternativa sem Redis no Rails 8) [C] |
| Octopus (ar-octopus) | Réplicas/shards | Legado | Rails 6+ (use nativo) [C] | Rails | Datado |
| Bullet, lol_dba | N+1 e índices | Desenvolvimento | — | Rails | Bullet atual |
| Heroku Postgres follower | Réplica de leitura | Relatórios | — | Heroku | Atual |

## Receitas e comandos
```yaml
production:
  url: <%= ENV["DATABASE_URL"] %>
  pool: <%= ENV["DB_POOL"] || ENV["RAILS_MAX_THREADS"] || 5 %>
```
```ruby
# Rails 6+ (substitui Octopus) [C]
class ApplicationRecord < ActiveRecord::Base
  connects_to database: { writing: :primary, reading: :primary_replica }
end
ActiveRecord::Base.connected_to(role: :reading) { Report.heavy_query }
```

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "posso dobrar os servidores?", ele faria a conta de conexões antes e consideraria PgBouncer/réplica. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o modelo mental de orçamento de conexões.

## Correções
| No original | Correto |
|---|---|
| Arquivo citado como `config/sidekiq.rb` | O initializer é `config/initializers/sidekiq.rb` (como ele mesmo mostra antes) [D] |
| "Monitoraramento", "engargalar" | Monitoramento, engarrafar/gargalar |

## Termos explicados para o PM
- **Pool de conexões:** conjunto fixo de conexões com o banco reaproveitadas.
- **Réplica (follower):** cópia somente leitura do banco.
- **Worker:** processo que executa tarefas em segundo plano.
- **Orçamento de conexões:** total de conexões que todos os processos podem abrir sem estourar o banco.

## Ligações
- Conversando com Joshua Peek — https://akitaonrails.com/2008/09/27/conversando-com-joshua-peek/
- [Dica Rápida] Timeout no Heroku — https://akitaonrails.com/2014/01/31/dica-rapida-timeout-no-heroku/
