# Usando ETAG e Memcached

- **Fonte:** https://akitaonrails.com/2010/07/06/usando-etag-e-memcached/
- **Data:** 06/07/2010 · **Tipo:** tutorial (relato de otimização do próprio blog)
- **Situação em 2026:** Datado · a ideia (guardar a ETag em cache para nem ir ao banco; invalidar ao editar) vale; a configuração (config.gem, gem memcached, after_filter, Observers) foi substituída por `Rails.cache` com Solid Cache/Redis/Memcached, `after_action` e touch/cache keys automáticas.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Guardar a ETag no Memcached evita até a consulta ao banco em cada requisição; o difícil não é ler/gravar no cache, é saber quando invalidar.

## Quando a LLM deve consultar este cartão
- Site com picos de acesso em que até consultas rápidas viram gargalo.
- Implementar cache de aplicação e invalidação.
- Chaves de cache longas ou com caracteres especiais.

## Regras práticas
1. Sob muitas requisições simultâneas, até uma consulta rápida vira ponto de contenção; cache na frente do banco ajuda. [A]
2. Use a API única de cache (`Rails.cache.read/write/delete`) e troque o armazenamento por configuração (memória em dev, Memcached em produção). [A]
3. Invalide o cache nos pontos de escrita (create/update/destroy); se houver muitos pontos, centralize a invalidação. [A]
4. Quando não souber exatamente o que uma mudança afeta (ex.: homepage com lista de posts), invalide de forma ampla, se escritas forem raras. [A]
5. Chaves de Memcached têm limite de 250 caracteres; gere um digest (SHA1) de chaves longas. [A]
6. Monitore exceções em produção (ele descobriu o limite de chave por notificação de erro). [A]
7. Meça: tempo médio caiu de ~50 ms para 1–7 ms no blog dele. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Rails vira "quase só um roteador" com ETag + cache | Menos banco, menos ERB | 2010 | Sim como resultado |
| Aumentar RAM/swap junto | 512→768 MB | 2010 | Contexto de VPS pequena |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Memcached | Cache em memória | Cache distribuído simples | Quando precisa persistir dados | Linux (`apt`), macOS (`brew`) | Atual |
| gem `memcached` / `config.gem` | Cliente e dependências (Rails 2) | — | Hoje `dalli` + Bundler [C] | Ruby | Obsoleto |
| `Rails.cache` | API de cache | Sempre em Rails | — | Rails | Atual (Solid Cache padrão no Rails 8) [C] |
| exception_notifier | E-mails de exceção | — | Hoje Sentry, Honeybadger, AppSignal [C] | Rails | Datado |
| Observers | Centralizar callbacks | — | Removidos do core no Rails 4 [C] | Rails | Obsoleto |
| Enki | Motor de blog em Rails | — | — | — | Obsoleto |

## Receitas e comandos
Versão atual equivalente (ideia, não código do autor) [C]:
```ruby
# config/environments/production.rb
config.cache_store = :mem_cache_store   # ou :solid_cache_store (padrão Rails 8)

def show
  key = "post_etag/#{Digest::SHA1.hexdigest(params.values_at(:year, :month, :day, :slug).join('_'))}"
  etag = Rails.cache.fetch(key, expires_in: 1.day) { find_post.cache_key_with_version }
  fresh_when(etag: etag, public: true)
end
# no admin: after_action -> Rails.cache.delete(key)
```

## Como o Akita decidiria (heurísticas)
- Se o site cai num pico, ele mediria, colocaria cache na frente do banco e ajustaria recursos do servidor, sem reescrever o app. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a técnica e a ênfase na invalidação.
- **Alternativa:** hoje uma CDN (Cloudflare, Fastly) na frente com cache HTTP resolve picos de blog/site de conteúdo sem código de aplicação. [C]

## Correções
| No original | Correto |
|---|---|
| `@page.updated_at.utc` | `@post.updated_at.utc` (variável inexistente; erro de digitação) [D] |
| `ruby config.gem 'memcached'` | `config.gem 'memcached'` (palavra "ruby" colada por formatação) [D] |
| Atualização datada de 02/07/2010 num post de 06/07/2010 | Provavelmente 07/07 ou posterior; data invertida [D] |

## Termos explicados para o PM
- **Memcached:** "post-it" gigante em memória para guardar respostas prontas.
- **Invalidar cache:** jogar fora a cópia guardada quando o original muda.
- **Contenção:** muitas requisições disputando o mesmo recurso.

## Ligações
- Você já está usando ETAGs, certo? — https://akitaonrails.com/2010/05/25/voce-ja-esta-usando-etags-certo/
