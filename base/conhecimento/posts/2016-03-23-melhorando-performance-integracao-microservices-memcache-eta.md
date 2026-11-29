# Melhorando a Performance de Integração entre Microservices com Memcache e ETAGs

- **Fonte:** https://akitaonrails.com/2016/03/23/melhorando-performance-integracao-microservices-memcache-etags/
- **Data:** 23/03/2016 · **Tipo:** tutorial + benchmark simples
- **Situação em 2026:** Atual (a técnica) · Datado (as peças) · ETag/If-None-Match/304 continuam padrão HTTP; Rack::Cache saiu de moda, `:dalli_store` virou `:mem_cache_store`, e o código tem um bug de montagem de URL visível nos próprios logs.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Em cadeias de APIs, use o que o HTTP já oferece: a API devolve ETag e responde 304 quando o conteúdo não mudou; o consumidor guarda ETag + corpo em cache e reaproveita; no exemplo, as respostas caíram de 26 ms para 12 ms e de 62 ms para 24 ms.

## Quando a LLM deve consultar este cartão
- Um sistema consome outra API (interna ou externa) e a cadeia ficou lenta.
- Projetar APIs JSON que outros serviços ou front-ends consomem.
- Decidir estratégia de cache (como gerar chave, quando expirar).
- Dados que mudam pouco (catálogo, CEP, pedidos antigos).

## Regras práticas
1. Em cache, não tente expirar entradas; aprenda a gerar a chave certa (que muda quando o conteúdo muda). Com chave certa, a maioria dos problemas some. [A]
2. Use o protocolo HTTP ao máximo antes de reinventar: ETag, If-None-Match, 304, Cache-Control, CORS. [A]
3. Na API: calcule um ETag barato (ex.: a partir de `updated_at`) sem renderizar a view; se o cliente mandou o mesmo ETag, responda 304 sem corpo (`stale?`/`fresh_when` no Rails). [A]
4. No consumidor: guarde `url → etag` e `etag → corpo`; mande `If-None-Match`; se vier 304, use o cache; se vier 200, atualize o cache. [A]
5. Em API agregadora ("porcelain"), combine os ETags dos serviços de origem num ETag único. [A]
6. O ganho é maior em dados que mudam raramente e em respostas grandes; em dados que mudam a cada segundo, quase nenhum. [A]
7. Gerar o ETag nem sempre é barato ou trivial; é aí que mora o cuidado. [A]
8. Não deixe hostnames fixos no código; use variáveis de ambiente/credentials. [A]
9. Inclua no ETag de uma coleção algo além da soma de datas (contagem, IDs, máximo `updated_at`, página): somar timestamps pode colidir e não detecta exclusões de forma confiável. Em Rails, `fresh_when(@products)` usa a `cache_key_with_version` da relação. [C]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Todo mundo está embarcando em microservices; não tem como fugir" | Moda de 2016 | 2016 | Em parte; em 2026 há refluxo para monólitos modulares [C] |
| Técnica dá "pelo menos 100% mais rápido" com poucos ajustes | Medição local | 2016 | Depende do caso; mediu só localhost |
| Ajax do navegador deve tratar ETag/304 automaticamente | "Acredita", não testou | 2016 | Sim: o cache HTTP do navegador faz isso de forma transparente para `fetch`/XHR [C] |
| Não é bala de prata, mas tem efeito colateral quase nulo | Opcional dos dois lados | 2016 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `ActionController::ConditionalGet` (`stale?`, `fresh_when`) | ETag/304 no Rails | Toda API GET | — | Rails | Atual |
| Memcached + Dalli | Cache | Cache compartilhado | — | Linux | Atual (`:mem_cache_store`; ou Redis, Solid Cache no Rails 8) [C] |
| Rack::Cache | Cache HTTP dentro do app | — | Hoje | Rack | Pouco usado; prefira CDN/Varnish/proxy [C] |
| Varnish | Cache HTTP na frente | Alto tráfego | — | Linux | Atual |
| Net::HTTP | Cliente HTTP | Simples | — | Ruby | Atual (Faraday + faraday-http-cache automatiza o consumidor) [C] |
| rack-cors | CORS | APIs consumidas pelo navegador | — | Rack | Atual |
| Kaminari (`page`, `num_pages`) | Paginação | — | — | Rails | Atual (`total_pages`) [C] |

## Receitas e comandos
Produtor (Rails 4/5):
```ruby
if stale?(etag: etag_calculado, last_modified: dates.last, public: true)
  render json: ...
end
```
Consumidor:
```ruby
req['If-None-Match'] = etag if etag
res.is_a?(Net::HTTPNotModified) ? Rails.cache.read(etag) : (cache_write; res.body)
```

## Como o Akita decidiria (heurísticas)
- Se o PM disser "a tela que junta dados de três sistemas está lenta", ele colocaria ETag nos serviços e cache no agregador antes de reescrever qualquer coisa. [A]
- Se o PM pedir "limpar o cache quando o produto mudar", ele mudaria a chave do cache em vez de expirar manualmente. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** usar HTTP direito; chave de cache baseada em versão; medir.
- **Concordo em parte:** "nunca expire": vale para cache por chave versionada; para dados externos sem versão, TTL ainda é necessário. [C]
- **Discordo / alternativa:** em vez de código manual no consumidor, use middleware de cache HTTP (faraday-http-cache) ou um proxy; ganha menos código e corretude, perde controle fino. [C]

## Correções
| No original | Correto |
|---|---|
| `"http://localhost:3001/api/products?page=?" % page` | `%` só substitui `%s`; o `?` não é trocado. O log da 1ª app mostra `page=?` literal. Use `"...page=%s" % page` ou interpolação `#{page}` [C] |
| Server mostra `Content-Length: 0` com status 200 no `curl -I` | Normal para HEAD; não indica erro [C] |
| ETag como soma de `updated_at` | Pode colidir; prefira digest de (página, contagem, máx. updated_at, IDs) [C] |

## Termos explicados para o PM
- **ETag:** "impressão digital" de uma resposta; se não mudou, o servidor só diz "igual ao que você tem".
- **304 Not Modified:** resposta curta que manda usar a cópia guardada.
- **Cache key:** nome da gaveta onde se guarda um resultado; muda quando o conteúdo muda.
- **Microservice / API porcelain:** serviço pequeno / serviço que junta vários outros numa resposta só.

## Ligações
- [Heroku Tips] Usando Followers do Heroku Postgresql: https://akitaonrails.com/2014/11/10/heroku-tips-usando-followers-do-heroku-postgresql/
- "Yocto Services"! E o Meu Primeiro Mês com Elixir! (microsserviços como RPC): https://akitaonrails.com/2015/11/25/yocto-services-e-meu-primeiro-mes-com-elixir/
- Conversando com Blaine Cook (Twitter) (cache não basta sozinho): https://akitaonrails.com/2008/06/17/conversando-com-blaine-cook-twitter/
