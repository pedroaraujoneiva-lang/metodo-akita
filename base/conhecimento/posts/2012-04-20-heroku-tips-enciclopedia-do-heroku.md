# [Heroku Tips] Enciclopédia do Heroku

- **Fonte:** https://akitaonrails.com/2012/04/20/heroku-tips-enciclopedia-do-heroku/
- **Data:** 20/04/2012 (atualizado em 2013 e 2016) · **Tipo:** tutorial
- **Situação em 2026:** Datado · os conceitos (PaaS, disco efêmero, uploads no S3, filas em background, contar conexões, assets em CDN) seguem válidos; os detalhes (stack Cedar, Thin/Passenger/Unicorn, Redis To Go, asset_sync, plano grátis, add-on custom_domains) mudaram.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Para lançar Rails rápido sem sysadmin, use Heroku: entenda que o disco do dyno é volátil (uploads vão para S3), rode vários processos por dyno respeitando a memória, mande tarefas pesadas para filas (Resque/Sidekiq), sirva assets por S3/CDN e calcule as conexões de banco/Redis; custa menos que um sysadmin.

## Quando a LLM deve consultar este cartão
- Escolher onde hospedar um app Rails pequeno/médio.
- Configurar uploads, filas e workers em PaaS.
- Dimensionar processos, memória e conexões.

## Regras práticas
1. Em PaaS com disco efêmero, nunca grave uploads no disco local: mande para armazenamento de objetos (S3). [A]
2. Não confunda "execuções concorrentes" com "requisições por segundo": um processo atende várias por segundo se cada uma for rápida. [A]
3. Rode vários processos por dyno (3–4) desde que a soma de memória caiba no limite. Meça a memória com APM (New Relic). [A]
4. Tarefas pesadas (relatórios, e-mails, APIs externas) vão para fila em background com workers separados. [A]
5. Após `fork` (workers, servidores que forkam), reconecte banco e agentes (New Relic). [A]
6. Calcule conexões simultâneas: processos web + workers + agendador = conexões necessárias no Redis e no PostgreSQL. [A]
7. Tarefas agendadas que podem demorar mais que o intervalo precisam de trava para não rodar duplicadas. [A]
8. Use sempre helpers de asset (`image_tag`, `image-url` no Sass), nunca URLs fixas; assim produção pode servir de CDN. [A]
9. Mesma versão de Ruby em desenvolvimento e produção, declarada no Gemfile. [A]
10. Use buckets separados para assets, uploads e staging. [A]
11. PaaS é barato comparado ao salário de um sysadmin; se o negócio não paga ~US$ 700/mês de infraestrutura, repense o negócio. [A]
12. Prefira PaaS que não prende o código a API proprietária (Rails no Heroku roda igual em outro servidor, ao contrário do Google App Engine da época). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Não há melhor solução que Heroku para lançar Rails rápido | Automatiza tudo | 2012 | Em parte: há concorrentes (Render, Fly.io) e o Rails 8 trouxe Kamal para VPS próprio [C] |
| Heroku é barato perto de um sysadmin sênior | Salário 4–5× maior | 2012 | Argumento válido; preços mudaram [C] |
| Passenger é melhor que Thin no Heroku | Vários processos | 2013 | Hoje o padrão é Puma [C] |
| Resque é a fila mais simples | Redis | 2012 | Sidekiq dominou; Rails 8 tem Solid Queue (sem Redis) [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Heroku | PaaS | Time sem sysadmin, lançar rápido | Custo alto em escala; plano grátis acabou em 2022 [C] | Linux (dynos) | Ativo [C] |
| Amazon S3 / CloudFront | Uploads e assets | Sempre em PaaS | — | Nuvem | Atual |
| Thin, Unicorn, Passenger | Servidores Ruby | — | Projetos novos (use Puma) [C] | Linux | Thin/Unicorn obsoletos [C] |
| Resque (+scheduler, lock), Sidekiq | Filas em background | Tarefas pesadas | — | Redis | Sidekiq ativo; Solid Queue no Rails 8 [C] |
| Redis To Go | Redis gerenciado | — | — | — | Substituído por outros add-ons [C] |
| asset_sync, aws-s3, Compass, CoffeeScript | Assets | — | Hoje | — | Obsoletos (Propshaft, importmap, aws-sdk) [C] |
| CarrierWave, Paperclip | Uploads | — | Projetos novos | — | Paperclip morto; Active Storage é o padrão [C] |
| New Relic | APM | Medir memória/latência | — | — | Ativo |
| PostgreSQL | Banco | Padrão no Heroku | — | — | Atual |

## Receitas e comandos
```bash
# Procfile (conceito ainda válido)
web: bundle exec puma -C config/puma.rb          # hoje [C]
worker: bundle exec sidekiq                      # ou bin/jobs (Solid Queue) [C]
heroku ps:scale web=2 worker=1
heroku config:set AWS_ACCESS_KEY_ID=... AWS_SECRET_ACCESS_KEY=...
```
(No post: `heroku scale`, `heroku config:add`, `heroku addons:add` — sintaxe antiga.)

## Como o Akita decidiria (heurísticas)
- PM sem sysadmin e com pressa: PaaS. Quando crescer e o custo pesar, migrar para infraestrutura própria. [A]
- Qualquer tarefa que demore mais de algumas centenas de ms numa requisição: fila. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** princípios de disco efêmero, filas, conexões e helpers de assets.
- **Concordo em parte:** "Heroku é a melhor opção" — hoje há alternativas mais baratas; e o Rails 8 incentiva deploy em VPS com Kamal.
- **Discordo / alternativa:** para app pequeno em 2026, Render/Fly.io ou VPS + Kamal costumam custar menos; para não-dev, PaaS gerenciado continua mais seguro. [C]

## Correções
| No original | Correto |
|---|---|

| "Para que a dyno levante com Unicorn" seguido de comando do Passenger | Mistura das versões do post; o comando é do Passenger [C] |
| `passenger start p $PORT —max-pool-size 3` | `passenger start -p $PORT --max-pool-size 3` [C] |
| `app/uploads/stylesheets` | `app/assets/stylesheets` [C] |
| `config.manifest == ENV[...]` | `=` (atribuição) [C] |
| "16 requisições simultâneas → 160 simultâneas" | 160 requisições **por segundo** (o próprio post alerta para não confundir) [C] |
| "você mode mudar" | pode [C] |

## Termos explicados para o PM
- **PaaS:** você entrega o código e a plataforma cuida dos servidores.
- **Dyno:** "contêiner" de execução do Heroku.
- **Disco efêmero:** tudo gravado localmente some quando o servidor reinicia.
- **CDN:** rede de servidores que entrega arquivos estáticos perto do usuário.
- **Worker:** processo que pega tarefas da fila e executa em segundo plano.

## Ligações
- "[Heroku Tips] Problemas iniciais com Rails 4 no Heroku" (2013), "Checklist de Deploy do Rails 5.1 no Heroku" (2017), "Direct Upload para S3" (2014), mesmo lote.
