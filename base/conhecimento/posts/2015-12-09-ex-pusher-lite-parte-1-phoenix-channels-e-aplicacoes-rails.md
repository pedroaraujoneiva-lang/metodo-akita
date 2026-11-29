# Ex Pusher Lite - Parte 1: Phoenix Channels e aplicações Rails

- **Fonte:** https://akitaonrails.com/2015/12/09/ex-pusher-lite-parte-1-phoenix-channels-e-aplicacoes-rails/
- **Data:** 09/12/2015 · **Tipo:** tutorial
- **Situação em 2026:** Datado · a arquitetura (Rails publica via HTTP autenticado; Phoenix faz broadcast por WebSocket) ainda é válida; as ferramentas (Sprockets + Babel + Almond, Guardian 0.7, Phoenix 1.0, SuckerPunch) mudaram e o código tem falhas de segurança para produção.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Primeiro passo para trocar o serviço pago Pusher por um servidor Phoenix próprio: o Rails continua renderizando a página e dispara eventos por um POST autenticado; o Phoenix recebe e faz broadcast aos navegadores inscritos via Channels/WebSocket.

## Quando a LLM deve consultar este cartão
- Adicionar chat/notificações em tempo real a um app Rails.
- Decidir entre Pusher (serviço), Action Cable (Rails) e um servidor Phoenix separado.
- Autenticar comunicação servidor-a-servidor simples.
- Rodar jobs assíncronos simples sem infraestrutura extra.

## Regras práticas
1. Para tempo real sem esforço, comece com um serviço (Pusher): zero fricção. [A] Quando quiser controle/custo, troque por servidor próprio. [D]
2. Separe papéis: o app Rails gera HTML e publica eventos; o servidor de tempo real só distribui mensagens para os inscritos. [A]
3. Dispare a publicação do evento em job assíncrono, não dentro da requisição. [A]
4. Para jobs pequenos, use um executor dentro do mesmo processo (SuckerPunch); migre para Sidekiq quando filas crescerem ou jobs demorarem. Com ActiveJob, a troca é uma linha de configuração. [A] Em Rails 8, o padrão é Solid Queue. [C]
5. Autentique o POST servidor-a-servidor (Basic Auth) e compare segredos com comparação em tempo constante (`secure_compare`) para evitar timing attack. [A] Só use Basic Auth sobre HTTPS. [C]
6. Use prefixos de tópico (ex.: `public:`) e pattern matching para separar canais públicos de privados com regras de permissão. [A]
7. Não coloque credenciais reais em `.env` publicado ou em posts/repos; carregue de variáveis de ambiente. [A parcialmente: comentário no secrets.yml] O post expõe chaves do Pusher; trate como vazadas. [C]
8. Não desligue proteção CSRF no pipeline de navegador para aceitar POST de outro servidor; crie um pipeline `:api` sem sessão para esse endpoint. [C]
9. Escape dados do usuário antes de inserir no HTML (o exemplo concatena `data.name` direto, abrindo XSS). [C]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Há coisas que "simplesmente não dá" para fazer em Rails, como mensageria em tempo real | Modelo de processos do Rails | 2015 | Em parte: Action Cable (Rails 5, 2016) e AnyCable resolvem muitos casos [C] |
| Action Cable "talvez seja bom o suficiente para a maioria" | — | 2015 | Sim [C] |
| Pusher: recomendação "sem fricção" | Serviço pronto | 2015 | Sim, para começar |
| SuckerPunch é ótimo para começar | Sem infraestrutura extra | 2015 | Sim para casos pequenos; perde jobs se o processo morrer [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Pusher | Tempo real como serviço | MVP | Volume alto (custo) | SaaS | Atual |
| Phoenix Channels | Pub/sub por WebSocket | Tempo real próprio | — | BEAM | Atual |
| Guardian + Joken (JWT) | Autenticação por token | Canais privados | — | Elixir | Guardian ativo (versões novas) [C] |
| SuckerPunch | Jobs no mesmo processo | Jobs leves | Jobs críticos | Ruby | Mantido, pouco usado [C] |
| ActiveJob | Interface comum de jobs | Sempre no Rails | — | Rails | Atual |
| dotenv-rails | Variáveis de ambiente locais | Dev | Commitar `.env` | Ruby | Atual (Rails credentials também) [C] |
| Babel no Sprockets + Almond | ES6 no asset pipeline | — | Hoje | Rails 4 | Obsoleto: importmap, jsbundling, esbuild [C] |
| Faye / EventMachine | WebSocket em Ruby | — | Hoje | Ruby | Superados [C] |

## Receitas e comandos
Fluxo (2015):
```ruby
# Rails: publica no Phoenix
Net::HTTP.post_form(URI("#{pusher_url}/events"),
  "topic" => "public:test_chat_channel", "event" => "msg",
  "payload" => {name: name, message: message}.to_json)
```
```elixir
# Phoenix: recebe e distribui
ExPusherLite.Endpoint.broadcast!(topic, event, message)
Plug.Crypto.secure_compare(auth_token, Base.encode64(secret))
```

## Como o Akita decidiria (heurísticas)
- Se o PM quiser tempo real rápido num app Rails, ele começaria com Pusher; se quiser independência, montaria um Phoenix ao lado do Rails. [A]
- Se o PM quiser um serviço de tempo real compartilhado por vários apps, ele planejaria um Phoenix central com "apps" autenticados e painel administrativo (próximas partes). [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** separar publicação (servidor) de distribuição (tempo real); jobs assíncronos; secure_compare.
- **Concordo em parte:** em 2026, para um único app Rails, Action Cable/Turbo Streams (ou AnyCable para escala) evita manter dois stacks; o Phoenix ao lado compensa quando há vários apps ou muito volume. [C]
- **Discordo / alternativa:** o código é didático; para produção, corrigir CSRF/pipeline, HTTPS, XSS e segredos. [C]

## Correções
| No original | Correto |
|---|---|
| Template JS `<strong>${data.name}<strong>` | Falta fechar: `</strong>` [C] |
| Action Cable "usa o Faye" | Na versão lançada usa faye-websocket/websocket-driver com nio4r, não o servidor Faye [C] |
| Credenciais do Pusher no `.env` mostrado | Não publique credenciais; revogue-as [C] |

## Termos explicados para o PM
- **WebSocket:** conexão aberta e contínua entre navegador e servidor.
- **Broadcast:** enviar a mesma mensagem a todos os inscritos num tópico.
- **JWT:** token assinado que carrega quem é o usuário e o que ele pode fazer.
- **CSRF:** ataque em que outro site faz seu navegador enviar um pedido sem você saber.
- **XSS:** injetar código JavaScript malicioso numa página através de dados não escapados.
- **Timing attack:** descobrir um segredo medindo quanto tempo a comparação demora.

## Ligações
- Ex Pusher Lite - Parte 2 - O Primeiro Core Funcional!: https://akitaonrails.com/2015/12/14/ex-pusher-lite-parte-2-o-primeiro-core-funcional/
- Ex Pusher Lite - Parte 3 - Uma Solução Completa: https://akitaonrails.com/2016/12/30/ex-pusher-lite-parte-3-uma-solucao-completa/
- Consertando o Demo de Chat do DHH no Rails 5: https://akitaonrails.com/2015/12/28/consertando-o-demo-de-chat-do-dhh-no-rails-5/
- Soluções para um Mundo Assíncrono/Concorrente: https://akitaonrails.com/2013/12/23/solucoes-para-um-mundo-assincrono-concorrente/
