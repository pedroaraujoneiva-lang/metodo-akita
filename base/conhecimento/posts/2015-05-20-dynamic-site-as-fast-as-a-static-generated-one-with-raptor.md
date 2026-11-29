# Dynamic Site as fast as a Static Generated One with Raptor

- **Fonte:** https://akitaonrails.com/2015/05/20/dynamic-site-as-fast-as-a-static-generated-one-with-raptor/
- **Data:** 20/05/2015 · **Tipo:** tutorial / benchmark (em inglês; código em github.com/akitaonrails/static_site_demo)
- **Situação em 2026:** Atual (técnica) · ETag + cache público + invalidação global por deploy continua o jeito de deixar conteúdo dinâmico quase tão rápido quanto estático; hoje o cache de borda costuma ser uma CDN (Cloudflare, Fastly) em vez do cache interno do Passenger. Ferramentas citadas envelheceram (Bourbon, Redcarpet, Heroku free).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Com ETags bem gerados, `Cache-Control: public`, um cache HTTP na frente e o banco protegido por Memcached, um site Rails com painel administrativo responde tão rápido quanto um site estático (≈20 ms vs 12 ms no teste dele).

## Quando a LLM deve consultar este cartão
- Escolher entre gerador de site estático e app dinâmico para conteúdo.
- Site de conteúdo que precisa aguentar picos.
- Invalidar cache depois de mudar layout.

## Regras práticas
1. Site pessoal, hotsite, conteúdo que muda pouco e editado por devs: gerador estático (ex.: Jekyll) é o caminho mais simples. [A]
2. Se precisa de painel de edição ou misturar com app dinâmico, use o framework com ETag (`stale?`/`fresh_when`) e `Cache-Control: public`. [A]
3. Ponha um cache HTTP na frente que respeite esses cabeçalhos, para que só a primeira requisição gere a página. [A] (Hoje: CDN.) [C]
4. Evite ir ao banco para checar frescor: cache as consultas (Memcached/Redis) com expiração adequada à frequência de mudança. [A]
5. Inclua um "deploy_id" na ETag/chave de cache para invalidar tudo de uma vez quando mudar layout/CSS. [A]
6. Nunca cache publicamente páginas autenticadas ou personalizadas; use cache de fragmento ou carregue os pedaços pessoais via JavaScript. [A]
7. Teste carga com ferramenta (ele usou Blitz.io) e observe se o tempo de resposta fica estável ao subir usuários simultâneos. [A]
8. Não reinvente: use bibliotecas consagradas (slugs, Markdown, realce de código, painel admin). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Yes, Rails can Scale!" | Tempo estável até 250 usuários num dyno | 2015 | Para conteúdo cacheável, sim |
| Puma + Rack::Cache estourou no teste; Raptor sem Rack::Cache foi muito melhor | Teste dele | 2015 | Resultado específico; hoje Puma + CDN resolve [C] |
| ActiveAdmin é o melhor painel; evite Bootstrap; Bourbon é a melhor opção de CSS | Preferências | 2015 | ActiveAdmin ainda existe; Bourbon descontinuado [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Jekyll | Site estático | Blog, docs | Conteúdo editado por não-devs | Ruby | Atual (Hugo/Astro populares) [C] |
| Passenger 5 (Raptor) | Servidor com cache HTTP | — | — | Linux | Atual, nicho |
| Memcached Cloud | Cache gerenciado | — | — | — | Existe |
| ActiveAdmin | Painel admin Rails | Admin rápido | — | Rails | Atual |
| FriendlyId | Slugs | URLs amigáveis | — | Rails | Atual |
| Redcarpet / Rouge | Markdown / realce de código | — | Redcarpet pouco mantido; Rouge atual [C] | Ruby | — |
| Bourbon/Neat/Bitters | CSS | — | Descontinuados [C] | — | Obsoletos |
| Blitz.io | Teste de carga | — | Extinto; hoje k6, wrk [C] | Web | Obsoleto |

## Receitas e comandos
```ruby
def show
  @page = fetch_resource(params[:id])   # Rails.cache.fetch("#{deploy_id}/page/#{id}", expires_in: 1.hour) { ... }
  fresh_when last_modified: @page.updated_at.utc, etag: "#{deploy_id}/#{@page.cache_key}", public: true
end
```

## Como o Akita decidiria (heurísticas)
- Se o PM quiser um site institucional com notícias editáveis por não-programadores, ele faria app dinâmico simples com cache HTTP agressivo, em vez de gerador estático. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a técnica e a regra de não cachear conteúdo pessoal.
- **Cuidado:** cachear objetos ActiveRecord inteiros (`Page.recent.limit(10)`) no Memcached pode guardar relações não carregadas; prefira cachear dados prontos ou HTML (fragment caching). [C]

## Correções
| No original | Correto |
|---|---|
| "speficic" | specific |

## Termos explicados para o PM
- **Site estático:** páginas prontas, servidas como arquivos.
- **Cache público:** cópia que proxies/CDNs podem guardar e entregar a qualquer visitante.
- **Invalidação de cache:** forçar a geração de novas cópias.

## Ligações
- Você já está usando ETAGs, certo? — https://akitaonrails.com/2010/05/25/voce-ja-esta-usando-etags-certo/
- Usando ETAG e Memcached — https://akitaonrails.com/2010/07/06/usando-etag-e-memcached/
- O Novo Garoto da Pesada para Servidores Ruby: Raptor! — https://akitaonrails.com/2014/10/19/the-new-kid-on-the-block-for-ruby-servers-raptor/
