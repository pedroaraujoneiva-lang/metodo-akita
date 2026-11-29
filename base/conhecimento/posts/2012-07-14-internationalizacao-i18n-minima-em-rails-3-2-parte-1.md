# Internationalização (I18n) Mínima em Rails 3.2 - Parte 1

- **Fonte:** https://akitaonrails.com/2012/07/14/internationalizacao-i18n-minima-em-rails-3-2-parte-1/ (código: github.com/akitaonrails/Rails-3-I18n-Demonstration)
- **Data:** 14/07/2012 · **Tipo:** tutorial
- **Situação em 2026:** Datado · os princípios (UTF-8 em tudo, textos em arquivos de locale separados por assunto, `rails-i18n`, `t(".chave")`, traduzir models e atributos, slugs em vez de IDs) valem; as gems e a sintaxe (`attr_accessible`, Globalize 3, Rails 3.2) mudaram.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Internacionalizar é mais que trocar textos: use UTF-8 no banco, no editor e no código, tire todo texto das views para arquivos YAML de locale (organizados por assunto), use as traduções prontas de `rails-i18n` e Devise, traduza nomes de models/atributos, conteúdo de banco com tabelas de tradução e esconda IDs atrás de slugs.

## Quando a LLM deve consultar este cartão
- App Rails que precisa de mais de um idioma ou só de português correto (datas, moeda).
- Criar banco de dados (codificação/collation).
- URLs amigáveis com slug.

## Regras práticas
1. Tudo em UTF-8: banco (MySQL `utf8` → hoje `utf8mb4`; PostgreSQL `ENCODING 'UTF8'`), editor e templates. Nunca Latin1 ou Windows-1252. [A, `utf8mb4` C]
2. Em app internacionalizado, nenhum texto fica no código ou nas views; vai para `config/locales/*.yml`. Comentário mágico de encoding no arquivo Ruby é sinal de texto no lugar errado. [A]
3. Separe as traduções em vários arquivos por assunto (`rails.pt-BR.yml`, `devise.pt-BR.yml`, `devise.views.pt-BR.yml`), não num `pt-BR.yml` gigante. Prefira YAML a Ruby. [A]
4. Use as traduções da comunidade (`rails-i18n` para helpers do Rails; `devise-i18n`). [A] (hoje: gems `rails-i18n` e `devise-i18n` [C])
5. Use a busca "preguiçosa" `t(".title")` nas views; o Rails monta o escopo pelo caminho da view. [A]
6. Traduza nomes de models e atributos em `activerecord.models` e `activerecord.attributes`; os formulários usam isso. [A]
7. Desenvolva o código (nomes de classes, tabelas) em inglês; português como segundo idioma das telas. Não adicione regras de plural em português no `inflections.rb`. [A]
8. Configure `time_zone`, `available_locales` e `default_locale` no `application.rb`. [A]
9. Para conteúdo traduzível no banco, use tabela de traduções por model (Globalize). [A] (hoje: `globalize` ou `mobility` [C])
10. Não exponha IDs numéricos nas URLs; use slug único com índice no banco (FriendlyId) e não regenere o slug a cada edição do título. [A]
11. Autenticação: não reinvente, use Devise. [A] (Rails 8 traz gerador de autenticação próprio [C])

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Não pense duas vezes: adicione o Devise" | Login, confirmação, reset prontos | 2012 | Em parte: Devise ainda é comum, mas o Rails 8 tem `bin/rails generate authentication` [C] |
| Abomina app em Latin1/Windows-1252 | Corrompe texto | 2012 | Sim |
| Editores no Windows muitas vezes não salvam em UTF-8 | — | 2012 | Melhorou (VS Code usa UTF-8) [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Rails I18n API | Traduções e formatos | Sempre que houver texto de interface | — | Qualquer | Atual |
| rails-i18n, devise-i18n | Traduções prontas | Sempre | — | Qualquer | Ativas [C] |
| Devise | Autenticação | Apps com login | Quando o gerador nativo do Rails 8 basta [C] | Qualquer | Ativo |
| Globalize 3 | Atributos traduzidos | — | Use `globalize` atual ou `mobility` [C] | Qualquer | Globalize 3 obsoleto [C] |
| FriendlyId | Slugs | URLs amigáveis | — | Qualquer | Ativo [C] |
| RSpec, Guard, Pry | Testes, automação, console | Dev | — | Qualquer | Ativos (Guard menos usado) [C] |
| MySQL, PostgreSQL | Bancos | — | — | Qualquer | Atuais |

## Receitas e comandos
```sql
CREATE DATABASE app ENCODING 'UTF8' LC_COLLATE 'pt_BR.UTF-8' LC_CTYPE 'pt_BR.UTF-8' TEMPLATE template0;  -- PostgreSQL [C ajuste]
```
```ruby
# config/application.rb
config.time_zone = "Brasilia"
config.i18n.available_locales = [:en, :"pt-BR"]
config.i18n.default_locale = :"pt-BR"
```
```erb
<h1><%= t(".title") %></h1>   <%# busca devise.confirmations.new.title %>
```

## Como o Akita decidiria (heurísticas)
- App brasileiro mesmo de um idioma só: configure `pt-BR` e `rails-i18n` desde o início (datas, moeda, mensagens de erro). [D]
- PM pede URL bonita: slug com índice único. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** UTF-8, separação de textos, slugs.
- **Concordo em parte:** "nunca expor ID" — para muitos apps internos IDs são aceitáveis; para públicos, slugs ou UUIDs ajudam SEO e evitam enumeração. [C]
- **Discordo / alternativa:** `utf8` do MySQL não guarda emojis; use `utf8mb4`. [C]

## Correções
| No original | Correto |
|---|---|
| `curl .../pt-BR.yml > config/locales/rails.en.yaml` | deveria baixar `en.yml` [C] |
| `rails g controller welcome_index` | `rails g controller welcome index` [C] |
| `Rails.root.join('my', 'locales', ...)` | `'config', 'locales'` [C] |
| `rm public/index.HTML` | `index.html` [C] |
| Migration com `def down_drop_table :articles` corrompida | `def down; drop_table :articles; Article.drop_translation_table!; end` [C] |
| `attr_accessible` | Removido no Rails 4; use strong parameters no controller [C] |

## Termos explicados para o PM
- **I18n / L10n:** preparar o sistema para vários idiomas / adaptar para um idioma e região (datas, moeda).
- **Locale:** código de idioma e região, como `pt-BR`.
- **Slug:** pedaço legível da URL, como `/artigos/ola-mundo`.
- **Collation:** regra de ordenação e comparação de texto no banco.

## Ligações
- "Internationalização (I18n) Mínima em Rails 3.2 - Parte 2", "[English] I18n Mínimo com Rails 3.2 no RubyLearning" (mesmo lote).
