# Coherence e ExAdmin - Devise e ActiveAdmin para Phoenix

- **Fonte:** https://akitaonrails.com/2016/12/06/coherence-e-exadmin-devise-e-activeadmin-para-phoenix/
- **Data:** 06/12/2016 · **Tipo:** tutorial
- **Situação em 2026:** Superado · Coherence e ExAdmin pararam de ser mantidos; desde o Phoenix 1.6 (2021) o próprio framework gera autenticação (`mix phx.gen.auth`); a lição "autenticação ≠ autorização" e "não confunda facilidade inicial com simplicidade" é atemporal.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Bibliotecas que imitam Devise e ActiveAdmin tornam fácil começar um app em Phoenix, mas não apagam a curva de aprendizado do Elixir/OTP; e autorização (quem pode o quê) é separada de autenticação (quem é você).

## Quando a LLM deve consultar este cartão
- Começar um app web com login e painel administrativo.
- Avaliar Elixir/Phoenix como alternativa a Rails.
- Implementar área restrita só para administradores.

## Regras práticas
1. Para app web feito para humanos, use uma biblioteca completa de autenticação, não monte a sua a partir de peças de baixo nível; peças de baixo nível (Guardian, tokens) servem para APIs. [A]
2. Ponto de partida típico de um app pequeno: autenticação pronta + painel admin pronto para gerir o banco; o resto se constrói depois. [A]
3. Autenticação e autorização são coisas diferentes: depois do login, verifique se o usuário tem permissão (ex.: campo `admin` booleano) antes de liberar `/admin`. [A]
4. Em Phoenix, use pipelines diferentes no roteador para grupos de rotas com regras diferentes (público, protegido, admin). [A]
5. Comece pelo "fazer rodar" para ganhar motivação, depois estude o que acontece por baixo (OTP, supervisores). Não ache que é "tão simples quanto Rails". [A]
6. Não trate Phoenix como simples substituto do Rails; o forte do Elixir é sistema muito escalável, confiável e distribuído. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Puristas que mandam fazer autenticação do zero erram para apps web | Só faz sentido para APIs | 2016 | Sim [C: o próprio Phoenix passou a gerar auth completa] |
| Elixir exige mais conhecimento e paciência que Rails | OTP, supervisores, distribuição | 2016 | Sim |
| Phoenix é peça para sistemas distribuídos, não só "Rails mais rápido" | Potencial do BEAM | 2016 | Sim; LiveView ampliou o uso web [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Coherence | Autenticação estilo Devise | — | Hoje: abandonado | Elixir | Obsoleto; use `mix phx.gen.auth` [C] |
| ExAdmin | Painel admin estilo ActiveAdmin | — | Hoje: abandonado | Elixir | Obsoleto; alternativas: Backpex, Kaffy (conferir manutenção) [C] |
| Guardian | Tokens/JWT de baixo nível | APIs | App web com telas | Elixir | Ativo [C] |
| Bodyguard | Autorização estilo Pundit | Regras de permissão | — | Elixir | Conferir [C] |
| Plug | Middleware do Phoenix | Interceptar requisições | — | Elixir | Atual |
| Devise / ActiveAdmin | Equivalentes em Rails | Apps Rails | — | Ruby | Ativos; Rails 8 também gera auth básica [C] |

## Receitas e comandos
- Instalar com todas as opções (2016): `mix coherence.install --full --rememberable --invitable --trackable`. [A, obsoleto]
- Plug de autorização: se `conn.assigns.current_user.admin` for verdadeiro segue; senão `put_flash`, `redirect(to: "/")` e `halt`. [A]
- Pipeline `:protected_admin` = pipeline protegido + `plug YourApp.Plugs.Authorized`; escopo `/admin` usa `pipe_through :protected_admin`. [A]
- Recriar banco no exercício: `mix do ecto.drop, ecto.setup`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "login e painel admin", ele usaria as soluções prontas do framework e adicionaria um papel de admin simples. [A]
- Se o PM quiser trocar Rails por Elixir só por moda, ele alertaria para a curva de aprendizado e diria para escolher Elixir quando o problema for concorrência/distribuição. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** autenticação pronta, autorização explícita, cuidado com falsa simplicidade.
- **Discordo / alternativa:** não use as bibliotecas do post; use `mix phx.gen.auth` (código gerado dentro do seu projeto, mantido pelo time do Phoenix). [C]
- **Concordo em parte:** campo booleano `admin` serve para começar; com mais papéis, use uma tabela de papéis/permissões. [C]

## Termos explicados para o PM
- **Autenticação:** provar quem você é (login e senha).
- **Autorização:** o que você pode fazer depois de entrar.
- **Pipeline / Plug / middleware:** etapas pelas quais cada requisição passa, como catracas em sequência.
- **OTP:** conjunto de ferramentas do Erlang/Elixir para sistemas que se recuperam sozinhos de falhas.
- **DSL:** mini-linguagem feita para um assunto específico (ex.: descrever telas de admin).

## Ligações
- Ex Manga Downloadr - Parte 7 (Elixir, 2017): https://akitaonrails.com/2017/06/16/ex-manga-downloadr-parte-7-lidando-corretamente-com-grandes-colecoes/ (url conforme lote)
