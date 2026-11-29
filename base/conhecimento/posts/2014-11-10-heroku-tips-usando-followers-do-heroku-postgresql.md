# [Heroku Tips] Usando Followers do Heroku Postgresql

- **Fonte:** https://akitaonrails.com/2014/11/10/heroku-tips-usando-followers-do-heroku-postgresql/
- **Data:** 10/11/2014 · **Tipo:** tutorial
- **Situação em 2026:** Datado · a ideia (réplica de leitura para queries pesadas, medir antes e depois) vale; a gem Octopus foi abandonada porque o Rails 6+ tem múltiplos bancos e troca de papel leitura/escrita nativamente, e os planos do Heroku mudaram.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Quando queries pesadas (relatórios, pré-cálculos em workers) disputam o banco principal com o site, mova só essas leituras para réplicas (followers), lembrando que a réplica sempre está um pouco atrasada, e meça antes e depois.

## Quando a LLM deve consultar este cartão
- O site fica lento quando relatórios ou jobs pesados rodam.
- O banco atinge limite de conexões ao escalar servidores web/workers.
- Decidir se vale criar réplica de leitura.
- Configurar Rails com mais de um banco.

## Regras práticas
1. Ao aumentar servidores (dynos), confira o limite de conexões do banco: ele é o teto real. Some web + workers × tamanho do pool. [A]
2. Acompanhe as queries mais lentas no painel do banco; o ideal é cada uma na faixa de dezenas de milissegundos. Quanto mais lenta e mais memória usa, menos cabem em paralelo. [A]
3. Tarefas pesadas vão para workers (Sidekiq), mas lembre que eles usam o mesmo banco que o site: uma query absurda no worker degrada o usuário. [A]
4. Toda escrita vai para o banco principal (master/primário); leituras podem ser divididas entre réplicas. [A]
5. Nunca dependa de ler numa réplica um dado que você acabou de gravar: ela está alguns milissegundos (ou mais) atrasada. [A]
6. Não mande todos os models para a réplica indiscriminadamente; escolha as queries pesadas e, se preciso, dedique uma réplica só para elas. [A]
7. Comandos de escrita escondidos (ex.: `UPDATE` dentro de `find_by_sql`) devem ser forçados no primário. [A]
8. Performance não se codifica sem medir: meça antes, meça depois, repita. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Plano Standard 2 (400 conexões, 3,5 GB) para app médio | Limite de conexões | Heroku 2014 | Datado: planos e preços mudaram; confira [C] |
| Octopus é excelente para dividir leituras | Documentada pelo Heroku | Rails 4 | Superado pelo multi-db nativo (Rails 6+) [C] |
| Escrita no master é gargalo em volumes enormes | Fora do escopo | Geral | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Heroku Postgres followers | Réplica de leitura | Leituras pesadas | Dados que precisam estar 100% atualizados | Heroku | Atual (como recurso) |
| ar-octopus | Dividir leituras entre réplicas | — | Rails 6+ | Ruby/Rails | Abandonada [C] |
| Rails multi-db (`connects_to`, `connected_to(role: :reading)`) | Mesmo propósito, nativo | Rails 6+ | — | Rails | Atual [C] |
| Sidekiq | Jobs | Trabalho pesado fora da requisição | — | Ruby + Redis | Atual |
| New Relic | Monitorar performance | Medir antes/depois | — | SaaS | Atual |

## Receitas e comandos
Original (Rails 4 + Octopus), só como registro:
```ruby
gem 'ar-octopus', require: 'octopus'
class User; replicated_model; end
ModelPesado.using(Octopus.random_follower).scope_pesado.find_each { ... }
Octopus.using(:master) { Model.find_by_sql("UPDATE ...") }
```
Equivalente em Rails 6+ [C]:
```ruby
# config/database.yml: primary e primary_replica (replica: true)
class ApplicationRecord < ActiveRecord::Base
  connects_to database: { writing: :primary, reading: :primary_replica }
end
ActiveRecord::Base.connected_to(role: :reading) { Relatorio.gerar }
```

## Como o Akita decidiria (heurísticas)
- Se o PM disser "o sistema trava quando o financeiro gera relatório", ele moveria o relatório para um worker que lê de uma réplica, depois de confirmar no painel qual query pesa. [A]
- Se o PM quiser "escalar" aumentando servidores, ele checaria primeiro o limite de conexões do banco. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** separar leitura pesada; atraso de réplica; medir sempre.
- **Concordo em parte:** antes da réplica, veja se um índice, uma view materializada ou cache resolve; réplica custa dinheiro. [C]
- **Discordo / alternativa:** use o recurso nativo do Rails em vez de gem externa; e um pooler de conexões (PgBouncer) resolve limite de conexões sem plano maior. [C]

## Termos explicados para o PM
- **Réplica / follower:** cópia do banco que recebe as alterações do principal com pequeno atraso; serve para leitura.
- **Primário / master:** o banco onde se grava.
- **Pool de conexões:** quantas conexões cada servidor mantém abertas com o banco.
- **Dyno:** um contêiner de aplicação no Heroku.

## Ligações
- Soluções para um Mundo Assíncrono/Concorrente: https://akitaonrails.com/2013/12/23/solucoes-para-um-mundo-assincrono-concorrente/
- Melhorando a Performance de Integração entre Microservices com Memcache e ETAGs: https://akitaonrails.com/2016/03/23/melhorando-performance-integracao-microservices-memcache-etags/
