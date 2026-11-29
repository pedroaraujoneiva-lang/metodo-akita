# Phoenix "15 Minute Blog": comparação com Ruby on Rails

- **Fonte:** https://akitaonrails.com/2015/11/20/phoenix-15-minute-blog-comparacao-com-ruby-on-rails/ (código: github.com/akitaonrails/pxblog_phoenix_exercise e pxblog_rails_exercise)
- **Data:** 20/11/2015 · **Tipo:** tutorial comparativo
- **Situação em 2026:** Datado · a estrutura do Phoenix mudou (contexts, `lib/app_web`, LiveView, `mix phx.gen.auth` resolve autenticação); a conclusão permanece: Phoenix para alta concorrência e confiabilidade, Rails como ecossistema completo.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Fazendo o mesmo blog em Phoenix e em Rails, o Akita mostra que o Phoenix copia bem o vocabulário do Rails mas é mais explícito (pipelines de plugs, actions com parâmetros por pattern matching, Ecto com padrão Repository/Data Mapper e changesets, schema declarado), e conclui: Phoenix já é produção para microsserviços concorrentes ao lado do Rails, mas ainda não substitui o ecossistema Rails.

## Quando a LLM deve consultar este cartão
- **Rails ou Phoenix?** para um novo projeto ou serviço.
- Traduzir código entre Rails e Phoenix.
- Discussão Active Record × Repository/Data Mapper.

## Regras práticas
1. Use Phoenix como "plataforma companheira" do Rails para microsserviços de alta concorrência e confiabilidade (ex.: WebSockets em massa; benchmark de 2 milhões de conexões). [A]
2. Para um produto completo com muitas necessidades prontas (auth, admin, uploads, forms, e-commerce), Rails tem ecossistema muito mais maduro. [A] (em 2026 a distância diminuiu, mas persiste [C])
3. Explícito × mágico: Phoenix deixa um rastro mais fácil de seguir; Rails esconde mais e é mais rápido para começar. Escolha consciente. [A]
4. Separe pipelines por tipo de cliente (browser × API). [A]
5. Ao criar autenticação do zero em Rails, use `has_secure_password` (BCrypt). [A]
6. No Phoenix, interrompa o pipeline explicitamente (`halt`) após redirecionar num plug. [A]
7. Mapa: `mix` faz tudo (tarefas, deps, geradores); config por ambiente em `dev/test/prod.exs`; segredos em `prod.secret.exs` fora do Git; views do Phoenix ≈ helpers do Rails; EEx ≈ ERB; ExUnit ≈ Minitest. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Rails segue sendo a melhor DSL web e "vai continuar sendo uma potência" | Vocabulário reconhecível, 10 anos de ecossistema | 2015 | Sim [C] |
| Phoenix parece o Rails 1.2: bibliotecas jovens | Faltam Devise, ActiveAdmin, Simple Form etc. | 2015 | Superado em parte: phx.gen.auth, Ash, Backpex [C] |
| Trunfo do Elixir é o núcleo Erlang com décadas de uso | Ninguém mais tem | 2015 | Sim |
| Tarefas e pacotes resolvidos no Elixir (Mix, Hex); sem guerra de promises/require como no Node | Ambiente prazeroso | 2015 | Sim |
| Ecto (Data Mapper) responde a críticas ao Active Record (mágica, persistência misturada à lógica) | Debate antigo | 2015 | Debate segue; Active Record continua dominante em Rails [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Phoenix + Ecto + Plug + EEx | Web em Elixir | Tempo real, alta concorrência | Quando precisa de muitas gems prontas [D] | Linux/macOS | Ativos (1.7+) [C] |
| Rails + Active Record + Minitest + fixtures | Web em Ruby | Produtos web completos | — | Linux/macOS | Ativos |
| Comeonin/Bcrypt, ExMachina | Senhas, factories em Elixir | — | — | — | bcrypt_elixir, ExMachina ativos [C] |
| Rails Responders | Simplificar controllers | — | — | — | Gem separada [C] |

## Receitas e comandos
```bash
mix phx.new pxblog
mix phx.gen.html Blog Post posts title:string body:text   # sintaxe atual com contexto [C]
mix ecto.create && mix ecto.migrate && mix test
iex -S mix phx.server            # console + servidor, para IEx.pry
```

## Como o Akita decidiria (heurísticas)
- Já tem app Rails e precisa de um serviço com milhares de conexões simultâneas: serviço Phoenix ao lado. [A]
- App novo, CRUD e muitas integrações prontas: Rails. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** posicionamento de cada framework.
- **Concordo em parte:** microsserviços em outra linguagem trazem custo operacional e de equipe; para muitos casos, Action Cable/Solid Cable em Rails basta. [C]
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "ActiveSupport#has_secure_password" | `ActiveModel::SecurePassword#has_secure_password` [C] |
| "app/helpers/application.rb" | `app/helpers/application_helper.rb` [C] |

## Termos explicados para o PM
- **Microsserviço:** sistema pequeno e separado que faz uma parte do trabalho e conversa com os outros por rede.
- **Repository / Data Mapper:** padrão em que um objeto separado cuida de salvar e buscar dados, deixando o modelo só com regras.
- **Guard:** condição extra que decide se uma versão da função se aplica.

## Ligações
- "[Primeiros Passos] Elixir 1.0 + Phoenix" (mesmo lote), "Rails Venceu: O Elefante na Sala" (2016).
