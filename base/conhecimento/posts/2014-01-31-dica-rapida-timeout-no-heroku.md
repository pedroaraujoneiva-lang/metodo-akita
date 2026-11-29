# [Dica Rápida] Timeout no Heroku

- **Fonte:** https://akitaonrails.com/2014/01/31/dica-rapida-timeout-no-heroku/
- **Data:** 31/01/2014 · **Tipo:** tutorial curto
- **Situação em 2026:** Datado · o princípio (camadas de timeout em ordem decrescente para gerar erro com stacktrace antes do corte do proxy) vale; Unicorn foi substituído por Puma, a API do rack-timeout mudou (variáveis `RACK_TIMEOUT_SERVICE_TIMEOUT`), Heroku perdeu o plano gratuito e o "99% cabe no Heroku" envelheceu.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Configure timeouts em camadas — aplicação (ex.: 10 s) < servidor de app (25 s) < roteador da plataforma (30 s) — para que a requisição lenta gere uma exceção com stacktrace que mostra o gargalo.

## Quando a LLM deve consultar este cartão
- Requisições lentas ou erros genéricos de timeout em produção.
- Configurar servidor de aplicação atrás de proxy/PaaS.

## Regras práticas
1. Coloque o timeout da aplicação menor que o do servidor de app, e este menor que o do proxy/plataforma. [A]
2. Garanta que o erro de timeout gere stacktrace e chegue a você (e-mail de exceção ou serviço de monitoramento). [A]
3. Com o stacktrace, otimize: consulta lenta, índice faltando (gem Bullet), cache, tarefa em background (Sidekiq). [A]
4. Meta: bom < 1 s; ótimo < 100 ms. Requisição de 15 s é código mal feito; culpe o código antes do framework. [A]
5. Informação antes de agir. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Na dúvida, vá de Heroku; 99% dos casos cabem | Simplicidade | 2014 | Datado: custo subiu; hoje alternativas (Render, Fly.io, VPS com Kamal) [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| rack-timeout | Timeout na aplicação | Atrás de proxy com corte | — | Ruby | Atual (API nova) [C] |
| Unicorn | Servidor de app | — | Hoje Puma [C] | Linux | Datado |
| Exception Notification, Honeybadger | Alertas de erro | Sempre ter algum | — | Rails | Ambos existem |
| Bullet | Detectar N+1 | Desenvolvimento | — | Rails | Atual |
| Sidekiq | Jobs em background | Tarefas demoradas | — | Ruby | Atual |
| Passenger (OOB GC) | Servidor de app | — | — | Linux | Atual, nicho |

## Receitas e comandos
```ruby
# Gemfile: gem "rack-timeout"
# 2026: configure por ENV, ex. RACK_TIMEOUT_SERVICE_TIMEOUT=10 (API antiga: Rack::Timeout.timeout = 10) [C]
```

## Como o Akita decidiria (heurísticas)
- Se o app dá timeout sem explicação, ele primeiro faria o erro aparecer com stacktrace, depois otimizaria o ponto exato. [A]

## Leitura crítica (perspectiva de 2026)
- **Cuidado:** rack-timeout interrompe threads de forma abrupta e pode deixar estado inconsistente; o próprio projeto alerta para isso. Use como diagnóstico e corrija a causa. [C]

## Termos explicados para o PM
- **Timeout:** tempo máximo de espera antes de desistir.
- **Stacktrace:** "rastro" mostrando em que linha o programa estava quando deu erro.
- **Dyno:** contêiner de execução no Heroku.

## Ligações
- Off-Topic: Google App Engine e Cloud Computing — https://akitaonrails.com/2008/04/13/off-topic-google-app-engine-e-cloud-computing/
- [Heroku] ActiveRecord::ConnectionTimeoutError — https://akitaonrails.com/2015/10/08/heroku-activerecord-connectiontimeouterror-problemas-de-max-pool-size-sidekiq-e-octopus/
