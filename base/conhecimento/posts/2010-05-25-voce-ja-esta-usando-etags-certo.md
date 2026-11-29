# Você já está usando ETAGs, certo?

- **Fonte:** https://akitaonrails.com/2010/05/25/voce-ja-esta-usando-etags-certo/
- **Data:** 25/05/2010 · **Tipo:** tutorial
- **Situação em 2026:** Atual · cache HTTP condicional (ETag, 304 Not Modified) continua uma otimização barata; a sintaxe do Rails ficou mais simples (`stale?(@posts)`, `fresh_when(@post)`), e o jeito de calcular a ETag do exemplo tem falha.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Use ETag para o navegador (ou cliente de API) receber "304 Not Modified" quando nada mudou: evita renderizar a página e enviar bytes, com quase nenhum código.

## Quando a LLM deve consultar este cartão
- Página ou API lenta que serve o mesmo conteúdo muitas vezes.
- Escolher entre cache de página estático e cache HTTP.
- Escrever cliente de API que consome outro serviço.

## Regras práticas
1. Em ações que leem dados e mudam pouco, use `stale?`/`fresh_when` para responder 304 quando a ETag bater. [A]
2. Coloque o trabalho caro (consultas extras, renderização) dentro do bloco `if stale?` para economizar também banco e CPU. [A]
3. Com `fresh_when`, não chame `render` de novo sem checar o status (evita "double render"). [A]
4. Lembre que o banco ainda é consultado para calcular a ETag; o cálculo precisa ser barato. [A]
5. ETag pode substituir page caching estático, eliminando código de expiração de cache. [A]
6. Clientes de web service devem respeitar ETag, Last-Modified e Cache-Control (enviar If-None-Match, usar cache local): seja um "bom cidadão" do HTTP. [A]
7. Meça o ganho: no teste dele, 9 ms → 5 ms (cerca de 40%) num exemplo mínimo em desenvolvimento. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| ETag "sai praticamente de graça, sem efeitos colaterais" | Simples de adicionar | 2010 | Quase; cuidado com conteúdo personalizado e `public: true` [C] |
| ActiveResource parecia não respeitar ETag | Teste dele | 2010 | ActiveResource caiu em desuso [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ETag / If-None-Match / 304 | Cache HTTP condicional | Leituras repetidas | Respostas sempre diferentes | HTTP | Atual |
| `stale?` / `fresh_when` (Rails) | ETag no controller | Apps Rails | — | Rails | Atual (sintaxe simplificada) [C] |
| Page caching | HTML estático | — | Hoje removido do core do Rails; use cache HTTP/CDN [C] | Rails | Datado |
| ActiveResource | Cliente REST | — | Hoje Faraday/HTTP puro [C] | Ruby | Datado |

## Receitas e comandos
Versão de 2026 (Rails 7/8) [C]:
```ruby
def index
  @posts = Post.all
  fresh_when(@posts, public: true)      # ETag baseada em cache_key (count + max updated_at)
end

def show
  @post = Post.find(params[:id])
  if stale?(@post, public: true)
    @comments = @post.comments.where(spam: false).order(updated_at: :desc)
  end
end
```

## Como o Akita decidiria (heurísticas)
- Se o PM reclamar de páginas lentas que mudam pouco, ele começaria por ETag/cache HTTP antes de soluções complexas. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** técnica barata e eficaz.
- **Cuidado:** `public: true` permite que proxies e CDNs guardem a resposta; nunca use em páginas com dados do usuário logado. [C]

## Correções
| No original | Correto |
|---|---|
| ETag = soma dos `updated_at` | Somar pode colidir (registros diferentes, mesma soma) e não detecta exclusões; use `cache_key_with_version` / `fresh_when(@posts)` (contagem + maior `updated_at`) [C] |
| `Post.comments.all(...)` | `@post.comments` (comentários do post específico) [D] |
| `:conditions`, `:order` em `all` | Sintaxe removida no Rails 4; use `where`/`order` [C] |

## Termos explicados para o PM
- **ETag:** "impressão digital" de uma página; se não mudou, o servidor responde "nada novo".
- **304 Not Modified:** resposta curta dizendo "use a cópia que você já tem".
- **CDN:** rede de servidores que guarda cópias perto do usuário.

## Ligações
- Usando ETAG e Memcached — https://akitaonrails.com/2010/07/06/usando-etag-e-memcached/
