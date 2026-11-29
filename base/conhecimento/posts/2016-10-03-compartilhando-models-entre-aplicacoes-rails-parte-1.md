# Compartilhando models entre aplicações Rails - Parte 1

- **Fonte:** https://akitaonrails.com/2016/10/03/compartilhando-models-entre-aplicacoes-rails-parte-1/
- **Data:** 03/10/2016 · **Tipo:** tutorial
- **Situação em 2026:** Datado nos detalhes (Rails 5, Factory Girl, `foreigner`); a estratégia "extrair lógica estável em módulos + gem, com os testes junto, antes de pensar em microserviço" continua válida.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para duas apps Rails usarem a mesma lógica de negócio, nem sempre precisa de microserviço: organize os models em Concerns, mova-os com os testes para uma gem, e só exponha o que já está estável.

## Quando a LLM deve consultar este cartão
- O PM quer um segundo sistema (painel admin, relatórios) que lê os dados do primeiro.
- Alguém sugere "vamos criar um microserviço/API" para compartilhar regras.
- Extrair código de um projeto para uma biblioteca reutilizável sem reescrever.

## Regras práticas
1. Antes de criar microserviço e API HTTP, pergunte se basta compartilhar código (módulos numa gem). Microserviço "deixa a desejar em vários casos". [A]
2. Compartilhe só lógica estável (que muda de semana em semana, no máximo). Dependência instável, seja gem ou API, gera quebra em cascata. [A]
3. Extraia em passos que não mudam comportamento: primeiro reorganize em Concerns dentro do app, rode os testes; depois mova pedaço por pedaço para a gem, rodando a suíte principal a cada passo. [A]
4. Leve os testes junto, sem reescrever. Reescrever teria tornado a tarefa cara a ponto de adiar. [A]
5. Para testar módulos de model fora do app, monte uma app Rails mínima dentro de `spec/support/rails_app` com models falsos que incluem os módulos. [A]
6. Só uma app escreve no banco; as outras apenas leem. Duas apps escrevendo no mesmo banco geram conflitos. [A]
7. Ao mudar a gem, atualize em todos os projetos (`bundle update <gem>`), senão alguém roda models desatualizados. [A]
8. Compartilhar model é para lógica de negócio; para compartilhar telas e controllers é preciso uma Rails Engine. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Cria um microservice" é resposta rápida demais | Muitas vezes só se quer reaproveitar regra | 2016, auge do hype de microserviços | Sim |
| Gem com Concerns serve bem para app secundária só leitura | Barato, sem reescrever | Admin, dashboards, análise de dados | Sim |
| Exponha só o que é estável | Evita quebras em cascata | Atemporal | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ActiveSupport::Concern / módulos Ruby | Agrupar associações, validações, scopes | Reaproveitar lógica de model | Lógica instável | Rails | Atual |
| Rubygem privada (via git) | Distribuir código entre apps | 2+ apps com mesma regra | — | Ruby | Atual |
| Rails Engine | Compartilhar models + controllers + views | Quando a interface também é compartilhada | — | Rails | Atual |
| RSpec, Factory Girl, shoulda-matchers, DatabaseCleaner | Testes | — | — | Ruby | Factory Girl virou `factory_bot` (2017) [C]; DatabaseCleaner muitas vezes dispensável com transações do Rails [C] |

## Receitas e comandos
- No model do app: `include Central::Support::TeamConcern::Associations` (e Validations, Scopes...). [A]
- Gemfile do app: `gem 'central-support', github: '...', branch: 'master', require: 'central/support'`. [A]
- Na gem: `Gemfile` principal faz `eval_gemfile` do Gemfile da app de teste interna; o `rails_helper.rb` recria o banco de teste (`db:drop db:create db:schema:load`) da app interna antes de carregar o ambiente. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "um painel separado que mostra dados do sistema principal", ele faria uma app só leitura usando os mesmos módulos via gem, não uma API. [A]
- Se a lógica ainda muda toda hora, ele não extrairia ainda; esperaria estabilizar. [A]
- Se extrair exigir reescrever muito, ele adiaria e priorizaria funcionalidades de valor. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** desconfiar de microserviço por reflexo; extrair só o estável; mover com testes.
- **Concordo em parte:** para um time pequeno, um único app Rails (monólito) com área admin dentro (ex.: namespace `/admin`) costuma ser ainda mais simples que duas apps + gem. [C]
- **Alternativa:** em 2026, um "monólito modular" (engines internas ou `packwerk`) resolve fronteiras sem gem separada. [C]

## Termos explicados para o PM
- **Model:** a parte do código que representa os dados e regras de negócio (ex.: "Time", "Projeto").
- **Concern:** um bloco de código reutilizável que se "encaixa" em vários models.
- **Gem:** pacote de código Ruby que outros projetos instalam, como uma peça pronta.
- **Microserviço:** dividir o sistema em vários programas pequenos que conversam pela rede.
- **Read-only:** só pode ler, não pode alterar.

## Ligações
- Parte 2: https://akitaonrails.com/2016/10/03/compartilhando-models-entre-apps-rails-parte-2/
- Saindo do Pivotal Tracker para o Fulcrum (origem do Central): https://akitaonrails.com/2016/08/10/saindo-do-pivotal-tracker-para-o-fulcrum-bom-o-suficiente/
