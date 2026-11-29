# Compartilhando models entre apps Rails - Parte 2

- **Fonte:** https://akitaonrails.com/2016/10/03/compartilhando-models-entre-apps-rails-parte-2/
- **Data:** 03/10/2016 · **Tipo:** tutorial
- **Situação em 2026:** Superado nos detalhes · desde o Rails 6 há suporte nativo a múltiplos bancos (`connects_to`, entradas extras no `database.yml`, tasks `db:migrate:<nome>`), o que dispensa o hack de tasks Rake; os princípios (uma app dona das migrations, réplica só leitura) seguem valendo.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Uma app secundária pode ter seu próprio banco e ler o banco da principal por uma conexão separada travada como só leitura, de preferência apontando para uma réplica; a evolução das tabelas compartilhadas fica num único dono.

## Quando a LLM deve consultar este cartão
- App que precisa ler dados de outro banco (relatórios, painel, bot interno).
- Configurar réplica de leitura.
- Decidir quem controla as migrations quando há código compartilhado.

## Regras práticas
1. Só um lugar controla a evolução das tabelas compartilhadas: aqui, a gem gera as migrations (`central:install`) e cada app as copia e roda. [A]
2. Se a app secundária lê o mesmo banco, desligue nela o `db:migrate` (tasks vazias com o mesmo nome) para não alterar o banco alheio. [A]
3. Centralize a conexão secundária numa classe abstrata única (`RemoteApplicationRecord` com `establish_connection` e `abstract_class = true`) e faça os models herdarem dela. [A]
4. Trave os models remotos como só leitura em produção (`default_scope -> { readonly }`), liberando apenas nos testes para as factories criarem dados. [A]
5. Testes nunca tocam o banco de produção: crie e carregue os dois bancos de teste isolados, no CI e localmente. [A]
6. Endereços de banco vêm de variável de ambiente (`DATABASE_CENTRAL_URL`), não do código. [A]
7. Para leitura em produção, conecte numa réplica (no Heroku, "follower database"), não no banco principal. [A]
8. Para cenários mais complexos (várias apps escrevendo), use uma camada de API HTTP para que só uma app gerencie as migrations. [A]
9. Separar em Concerns é o primeiro passo para uma camada anticorrupção: quem não consegue separar em módulos também não vai conseguir separar em APIs. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Gem é "boa o suficiente" para muitos casos | Barato; vira API depois se precisar | 2016 | Sim |
| Réplica de leitura é a abordagem recomendada para app só leitura | Não pesa no banco principal | Heroku 2016 | Sim |
| Muitas apps escrevendo exigem API | Um dono das migrations | Atemporal | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `establish_connection` + classe abstrata | Segundo pool de conexões | Rails < 6 | — | Rails | Hoje: `connects_to database: { reading: ... }` [C] |
| Rails generator (`migration_template`) | Distribuir migrations a partir de uma gem | Gem que mapeia tabelas | — | Rails | Atual |
| Rake tasks customizadas `central:db:*` | Criar/migrar o segundo banco | Rails 5 | Rails 6+ (nativo) | Rails | Superado [C] |
| Heroku Postgres follower | Réplica só leitura | Leitura pesada/relatório | — | Heroku | Existe; outras nuvens: "read replica" [C] |
| `chainable_methods` | Gem do Akita para encadear chamadas | Curiosidade | Código de produção comum [D] | Ruby | Nicho |
| GitLab CI com 2 bancos | Testes | — | — | CI | Atual |

## Receitas e comandos
- Atualizar e instalar migrations da gem: `bundle update central-support`, `bin/rails g central:install`, `bin/rails db:migrate`. [A]
- CI: definir `DATABASE_URL` e `DATABASE_CENTRAL_URL`; copiar os `.sample`; rodar `central:db:create central:db:schema:load` e `db:create db:schema:load`. [A]
- Model remoto: `module Central; class Team < RemoteApplicationRecord; self.table_name = 'teams'; include ...; end; end` e depois `Central::Team.not_archived.limit(5)`. [A]
- Equivalente moderno [C]: no `database.yml`, ambiente com `primary:` e `central:` (com `database_tasks: false` se não for dono) e `class RemoteApplicationRecord < ApplicationRecord; self.abstract_class = true; connects_to database: { writing: :central, reading: :central }; end`.

## Como o Akita decidiria (heurísticas)
- Se o PM quiser um app de relatórios, ele leria de uma réplica, só leitura, sem migrations. [A]
- Se surgir a necessidade de duas apps escreverem, ele passaria a uma API com um único dono. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** dono único das migrations; réplica para leitura; travar só leitura; config por variável de ambiente.
- **Discordo / alternativa:** não reproduza o hack de Rake hoje; use o suporte nativo de múltiplos bancos do Rails (ganha manutenção, perde nada). [C]
- **Concordo em parte:** ler do arquivo `.sample` em produção funciona, mas mistura exemplo com configuração real; prefira um `database.yml` versionado que só use variáveis de ambiente. [C]

## Termos explicados para o PM
- **Migration:** script que cria ou altera tabelas do banco, em ordem, como um histórico de obras.
- **Réplica / follower:** cópia do banco que se atualiza sozinha, usada só para leitura.
- **Variável de ambiente:** configuração passada ao programa pelo servidor (ex.: senha do banco), fora do código.
- **Camada anticorrupção:** um "tradutor" entre dois sistemas para um não contaminar o modelo do outro.

## Ligações
- Parte 1: https://akitaonrails.com/2016/10/03/compartilhando-models-entre-aplicacoes-rails-parte-1/
- Migrando para o GitLab (CI usado): https://akitaonrails.com/2016/08/03/migrando-para-o-gitlab-sim-vale-a-pena/
