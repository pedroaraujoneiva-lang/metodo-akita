# Checklist de Deploy do Rails 5.1 no Heroku

- **Fonte:** https://akitaonrails.com/2017/06/28/checklist-de-deploy-do-rails-5-1-no-heroku/
- **Data:** 28/06/2017 · **Tipo:** checklist / tutorial
- **Situação em 2026:** Datado nas ferramentas (Webpacker, Yarn, Memcachier/Dalli, Rack::Cache; Rails 7+ usa importmap/jsbundling e Solid Cache), atual nos princípios: flags certas no `rails new`, PostgreSQL desde o início, Procfile de produção × desenvolvimento, CDN com CORS, cache em pontos estratégicos com expiração por chave, SSL gratuito.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Antes do deploy de um app Rails pequeno: crie o projeto com as flags certas (PostgreSQL, sem o que não vai usar), separe `Procfile` e `Procfile.dev`, ponha uma CDN com CORS na frente dos assets, adicione cache onde dados quase não mudam e ative SSL (Let's Encrypt/ACM).

## Quando a LLM deve consultar este cartão
- Criar e publicar um app Rails pequeno.
- Fontes web quebrando por CORS ao usar CDN.
- Primeira estratégia de cache.

## Regras práticas
1. Use as flags do `rails new` em vez de ajustar à mão depois (`--database=postgresql`, `--skip-...`). [A]
2. Comece com PostgreSQL, não SQLite3. [A] (Rails 8 passou a defender SQLite em produção para apps pequenos; ver crítica [C])
3. Turbolinks (hoje Turbo) para sites simples; pule-o se o front for React/SPA. [A]
4. Para tempo real, prefira serviço pronto (Pusher) em apps maiores; Action Cable basta para coisas pequenas. [A]
5. Tenha `Procfile` (produção) e `Procfile.dev` (servidor de assets em desenvolvimento). [A]
6. Sempre use CDN; configure-a para repassar os cabeçalhos de CORS (`Origin` etc.) e use `rack-cors` no app; teste com `curl -I -H "Origin: ..."`. [A]
7. Use sempre helpers de asset e nome completo com extensão (`image_tag("logo.png")`), senão quebra em produção. [A]
8. Cache: comece por pontos estratégicos (consultas que quase não mudam, com `.to_a` para forçar a execução); nunca expire manualmente: mude a chave e deixe o antigo expirar. [A]
9. SSL é gratuito (Let's Encrypt; no Heroku, ACM automático): não há desculpa, sobretudo com transações sensíveis. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Escolheu Rails até para um site de uma página | Cuida de tudo que outros frameworks exigiriam à mão | 2017 | Opinião coerente |
| Action Cable só para coisas pequenas; Pusher ou Elixir para algo sério | Escala | 2017 | Em parte; Rails 8 tem Solid Cable [C] |
| "Não há razão para não ter CDN" | Escala e experiência | 2017 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Webpacker + Yarn | JS no Rails 5.1–6 | Legado | Projetos novos | Node | Descontinuado; use importmap/jsbundling [C] |
| CloudFront + rack-cors | CDN com CORS | Sempre | — | AWS | Ativos |
| Memcachier/Dalli, Rack::Cache | Cache | — | — | — | Rails 8: Solid Cache (banco) [C] |
| Let's Encrypt / Heroku ACM | SSL grátis | Sempre | — | — | Ativos |
| Pusher, Ex Pusher Lite | Tempo real | — | — | — | Pusher ativo; Ex Pusher Lite parado [C] |

## Receitas e comandos
```bash
rails new app --database=postgresql --skip-action-cable --javascript=importmap   # flags atuais [C]
heroku config:set CDN_URL=xxxx.cloudfront.net
curl -I -H "Origin: https://www.site.com" https://xxxx.cloudfront.net/assets/fonte.woff2
```
```ruby
config.asset_host = ENV["CDN_URL"] if ENV["CDN_URL"]     # production.rb
@itens = Rails.cache.fetch("home/itens/v1", expires_in: 1.day) { Item.where(...).to_a }
```

## Como o Akita decidiria (heurísticas)
- Site pequeno: Rails + PaaS + CDN + cache simples + SSL, tudo no primeiro deploy. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** CDN, SSL, cache por chave, flags no `rails new`.
- **Concordo em parte:** "nunca SQLite" — o Rails 8 (2024) e o próprio DHH defendem SQLite em produção para apps de um servidor; PostgreSQL continua a escolha segura quando há vários servidores ou concorrência alta de escrita. [C]
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| Comando `rails new` sem `\` antes de `--skip-turbolinks` | faltava a barra de continuação [C] |
| `stylesheed_pack_tag` | `stylesheet_pack_tag` [C] |

## Termos explicados para o PM
- **CORS:** regra do navegador que impede um site de carregar certos recursos de outro domínio sem autorização.
- **SSL/TLS:** o "cadeado" do https, que criptografa a conexão.
- **Chave de cache:** nome sob o qual o resultado é guardado; mudar o nome invalida o antigo.

## Ligações
- "Sua aplicação Rails está pronta para Produção?" (2016), "[Heroku Tips] Enciclopédia do Heroku" (2012), mesmo lote.
