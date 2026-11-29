# [Primeiros Passos] Elixir 1.0 + Phoenix Framework 0.13

- **Fonte:** https://akitaonrails.com/2015/06/02/primeiros-passos-elixir-1-0-phoenix-framework-0-13/
- **Data:** 02/06/2015 · **Tipo:** tutorial (primeiras impressões)
- **Situação em 2026:** Datado · o código do Phoenix 0.13 mudou muito (hoje Phoenix 1.7+/LiveView, contexts, `lib/app_web`, esbuild no lugar do Brunch); o mapa conceitual Rails ↔ Phoenix e a indicação de uso (tempo real e APIs de alta concorrência) continuam valendo.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Elixir (de José Valim) dá à VM do Erlang (leve, concorrente, tolerante a falhas) uma sintaxe com traços de Ruby, e o Phoenix é um "Rails mais simples" quase espelhado (migrations, controllers REST, scaffold, EEx), com ideias próprias boas (pipelines de plugs por escopo, changesets, operador pipe `|>`); bom para microsserviços, APIs concorrentes e tempo real (WebSockets).

## Quando a LLM deve consultar este cartão
- **Escolher Elixir/Phoenix** para um projeto (chat, notificações, APIs com muitas conexões).
- Traduzir conceitos de Rails para Phoenix.

## Regras práticas
1. Considere Elixir/Phoenix para casos de tempo real (chat, push, WebSockets) e APIs simples de alta concorrência. [A]
2. Phoenix ainda jovem (0.13): só use em produção com compromisso de manutenção frequente. [A] (hoje maduro: 1.x desde 2015 [C])
3. Elixir parece Ruby mas não é: aprenda os paradigmas do Erlang/OTP (processos, supervisão), usando Phoenix como porta de entrada, como Rails foi para Ruby. [A]
4. Separe pipelines de middlewares por tipo de rota (browser × API); APIs não precisam de sessão e flash. [A]
5. Validações como transformações encadeadas (changeset) ficam explícitas e testáveis. [A]
6. Mapa: Mix ≈ Rake + Bundler; Hex ≈ RubyGems; `mix.lock` ≈ `Gemfile.lock`; Ecto (Repository) ≈ Active Record; EEx ≈ ERB; Cowboy ≈ Puma; Plug ≈ Rack. [A]
7. Bootstrap no scaffold: use com cuidado. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Phoenix é "um Rails mais simples" | Estrutura quase igual | 2015 | Hoje Phoenix tem identidade própria (LiveView) [C] |
| Escopo de middlewares poderia vir ao Rails | Pipelines de plugs | 2015 | Rails tem `--api` e constraints, mas não pipelines iguais [C] |
| Usar Elixir é como usar Edge Rails | Imaturidade do Phoenix | 2015 | Superado [C] |
| Faltam ferramentas de segurança (equivalente ao Brakeman) | — | 2015 | Hoje existe Sobelow [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Elixir | Linguagem funcional na BEAM | Concorrência, tolerância a falhas, tempo real | Scripts rápidos; time sem tempo de aprender FP [D] | Linux/macOS (`brew`/`apt`); Windows com instalador | Ativo (1.18+) [C] |
| Erlang/OTP (BEAM) | VM e bibliotecas | Base do Elixir | — | Qualquer | Ativo |
| Phoenix (+ Channels, LiveView) | Web framework | Web com tempo real | — | — | Ativo (1.7+) [C] |
| Ecto | Banco (Repository) | Phoenix | — | — | Ativo |
| Cowboy, Plug | Servidor, middlewares | — | — | — | Ativos (Bandit como alternativa) [C] |
| Brunch | Assets | — | Sempre | Node | Substituído por esbuild/Tailwind [C] |
| Heroku buildpack Elixir | Deploy | — | — | Heroku | Hoje releases + Fly.io/Gigalixir [C] |

## Receitas e comandos
```bash
mix phx.new app && cd app          # hoje (no post: mix phoenix.new)
mix ecto.create && mix ecto.migrate
mix phx.gen.html Accounts User users name:string email:string
mix phx.server                      # porta 4000
```
```elixir
baz |> bar() |> foo(options)        # o mesmo que foo(bar(baz), options)
```

## Como o Akita decidiria (heurísticas)
- PM pede sistema com muitas conexões simultâneas ou chat: considerar Phoenix. [A]
- CRUD comum com prazo curto e time Ruby: Rails. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** indicação de uso e o mapa de conceitos.
- **Concordo em parte:** Rails hoje também tem tempo real razoável (Action Cable, Turbo Streams); Elixir ganha em escala de conexões e resiliência.
- **Discordo / alternativa:** contratar dev Elixir é mais difícil que Ruby/JS; pese isso. [C]

## Correções
| No original | Correto |
|---|---|
| "neste instance" | neste instante [C] |
| Migration gerada sem o campo `bio` e model com `number_of_pets` | inconsistências do exemplo [C] |
| `validate_length(:age, min: 18)` | Para números use `validate_number(:age, greater_than_or_equal_to: 18)` [C] |

## Termos explicados para o PM
- **BEAM:** a máquina virtual do Erlang, feita para milhões de processos leves.
- **OTP:** bibliotecas e padrões do Erlang para sistemas que se recuperam sozinhos de falhas.
- **WebSocket:** conexão aberta entre navegador e servidor para mensagens em tempo real.
- **Changeset:** objeto que reúne os dados recebidos, as validações e os erros antes de gravar.

## Ligações
- "Personal Thoughts on the Current Functional Programming Bandwagon", "Phoenix '15 Minute Blog'", "Ex Manga Downloadr", "Operador Pipe do Elixir para Ruby" (mesmo lote).
