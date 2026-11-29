# Ex Pusher Lite - Parte 2 - O Primeiro Core Funcional!

- **Fonte:** https://akitaonrails.com/2015/12/14/ex-pusher-lite-parte-2-o-primeiro-core-funcional/
- **Data:** 14/12/2015 · **Tipo:** tutorial
- **Situação em 2026:** Datado · o desenho multi-tenant (apps com key/secret, API admin, broadcast por app e por canal) é reaproveitável; a sintaxe Phoenix 1.0/Ecto antigo, o deploy no Heroku com dyno grátis e a segurança "provisória" não servem para produção.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O clone do Pusher vira um core multi-aplicação: cada "App" tem slug, key e secret aleatórios; uma API administrativa cria apps; eventos são publicados por app (broadcast) ou por canal dentro do app; tudo com Basic Auth provisório e deploy no Heroku.

## Quando a LLM deve consultar este cartão
- Construir um serviço que atende vários clientes isolados (multi-tenant) com chaves de API.
- Criar API JSON CRUD em Phoenix e entender Repo/Changeset/Schema vindo do Rails.
- Configurar WebSocket entre domínios diferentes (check_origin).
- Fazer deploy de Phoenix no Heroku com variáveis de ambiente.

## Regras práticas
1. Isole clientes por "aplicação": cada uma recebe par key/secret gerado aleatoriamente, e eventos ficam restritos à fronteira dela. [A]
2. Em Phoenix, o Repo grava; o Changeset (map validado) carrega as mudanças; o Schema/model dá contexto e valida via `changeset/2`. Isso separa o que no Rails fica num "model gordo". [A]
3. No Ecto, campos novos na migration precisam ser declarados no bloco `schema` do model; ele não lê o banco sozinho. [A]
4. Use versões com `!` (levanta exceção) ou sem `!` (retorna `{:ok, _}`/`{:error, _}`) conforme quiser tratar o erro. [A]
5. Gere key/secret só se vazios e slug só se o nome mudar (filtros no changeset). [A]
6. Coloque segredos de produção em variáveis de ambiente (12-factor); gere com `mix phx.gen.secret`. [A]
7. Basic Auth com key/secret é "segurança pela obscuridade": serve só em ambiente controlado; planeje OAuth2/JWT. [A]
8. Não desative a checagem de origem do WebSocket por padrão: ela protege contra Cross-Site WebSocket Hijacking. Se precisar de vários domínios, liste os hosts permitidos (idealmente por app, vindos do banco). [A] O post usa `check_origin: false` como atalho. [A]
9. Trate ausência do cabeçalho `Authorization` com 401, não com crash (o plug usa `hd/1`, que falha com lista vazia). [C]
10. Não guarde secret em texto puro; guarde hash e compare. UUID não é a melhor fonte de segredo; use `:crypto.strong_rand_bytes/1`. [C]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Phoenix já entrega um core funcional "out-of-the-box" | Pouco código adicionado | 2015 | Sim |
| O próprio Phoenix é seguro por padrão (ex.: bloqueia WS de outra origem) | Feito por devs experientes | 2015 | Sim |
| Tempos: Rails ~2 ms, job ~30 ms, broadcast Phoenix < 6 ms em dynos grátis | Medido | 2015 | Retrato; dynos grátis não existem mais (fim em 2022) [C] |
| Próximos passos: Guardian para canais privados, auditoria, histórico curto de mensagens | Plano | 2015 | Concluído na Parte 3 (2016) [D] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `mix phoenix.gen.json` | Scaffold de API JSON | APIs CRUD | — | Phoenix 1.0 | Hoje `mix phx.gen.json` [C] |
| Ecto (Repo, Changeset, Schema) | Persistência e validação | Toda app Phoenix | — | Elixir | Atual |
| Plug | Middleware encadeável | Autenticação, filtros | — | Elixir | Atual |
| Slugger, SecureRandom (Elixir) | Slug e valores aleatórios | — | — | Elixir | Use `:crypto` para segredos [C] |
| Heroku + buildpack Elixir | Deploy | Projetos pequenos | — | Heroku | Heroku pago; Fly.io e Gigalixir populares para Elixir [C] |
| Puma + gem 12factor (Rails) | Servidor e config para Heroku | Rails no Heroku | — | Rails | Puma atual; rails_12factor desnecessário desde Rails 5 [C] |

## Receitas e comandos
```bash
mix phoenix.gen.json App apps name:string slug:string key:string secret:string active:boolean
mix ecto.migrate      # e mix ecto.rollback para desfazer
mix run priv/repo/seeds.exs
heroku run mix ecto.migrate
```
```elixir
transport :websocket, Phoenix.Transports.WebSocket, check_origin: false  # atalho do post; evite
```
Moderno [C]: `socket "/socket", MyAppWeb.UserSocket, websocket: [check_origin: ["https://app1.com"]]`.

## Como o Akita decidiria (heurísticas)
- Se o PM quiser um serviço interno usado por vários sistemas, ele criaria o conceito de "aplicação cliente" com credenciais próprias e uma API de administração. [A]
- Se o PM perguntar se Basic Auth é seguro, ele diria que não, só em ambiente controlado, e planejaria tokens. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** isolamento por app; segredos em variáveis de ambiente; respeitar os padrões seguros do framework.
- **Concordo em parte:** Basic Auth sobre HTTPS é aceitável para servidor-a-servidor se as credenciais forem fortes, rotacionáveis e guardadas como hash. [C]
- **Discordo / alternativa:** em vez de `check_origin: false`, valide origem por app desde o início; o custo é pequeno e evita uma falha clássica. [C]

## Correções
| No original | Correto |
|---|---|
| "username concatenado com o password com uma vírgula" | Basic Auth usa dois-pontos (`user:pass`), e o código do post usa dois-pontos [C] |
| "SSL só criptografa o body do HTTP mas a URL fica aberta" | HTTPS cifra URL (caminho e query), cabeçalhos e corpo; só o nome do host fica visível (SNI). O risco de credencial na URL é aparecer em logs, histórico e proxies [C] |
| Credenciais de admin mostradas no `curl` de produção | Não publique; revogue [C] |

## Termos explicados para o PM
- **Multi-tenant:** um sistema que atende vários clientes separados, cada um vendo só o que é seu.
- **Key/secret:** "usuário e senha" de uma aplicação para usar uma API.
- **Changeset:** pacote de mudanças validado antes de ir ao banco.
- **Plug:** etapa da linha de montagem que processa cada requisição.
- **Cross-Site WebSocket Hijacking:** outro site abre um WebSocket em seu nome usando seus cookies.
- **12-factor:** conjunto de boas práticas para apps na nuvem (ex.: configuração por variáveis de ambiente).

## Ligações
- Ex Pusher Lite - Parte 1: https://akitaonrails.com/2015/12/09/ex-pusher-lite-parte-1-phoenix-channels-e-aplicacoes-rails/
- Ex Pusher Lite - Parte 3: https://akitaonrails.com/2016/12/30/ex-pusher-lite-parte-3-uma-solucao-completa/
- Aplicativo Elixir Phoenix em Deploy num Setup com Balanceamento de Carga no DigitalOcean: https://akitaonrails.com/2016/12/23/aplicativo-elixir-phoenix-deploy-balanceamento-carga-digitalocean/
