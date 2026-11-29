# Internationalização (I18n) Mínima em Rails 3.2 - Parte 2

- **Fonte:** https://akitaonrails.com/2012/07/14/internationalizacao-i18n-minima-em-rails-3-2-parte-2/
- **Data:** 14/07/2012 · **Tipo:** tutorial
- **Situação em 2026:** Datado · gems da época (RDiscount, twitter-bootstrap-rails com LESS, ActiveAdmin-Globalize3-inputs, rails-translate-routes) ficaram velhas; continuam valendo: gravar o HTML gerado do Markdown em vez de converter a cada requisição, usar rotas nomeadas, escolher locale por URL/Accept-Language e links de troca de idioma.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Converta Markdown para HTML ao salvar (não a cada visita), use painel administrativo pronto (ActiveAdmin) com abas por idioma, traduza também as URLs para SEO e defina o idioma pela URL ou pelo cabeçalho do navegador, sempre usando rotas nomeadas.

## Quando a LLM deve consultar este cartão
- Conteúdo em Markdown num app (CMS, blog).
- Rotas por idioma (`/en/...`, `/pt-BR/...`).
- Painel administrativo com conteúdo multilíngue.

## Regras práticas
1. Não processe conteúdo pesado a cada requisição (ex.: Markdown → HTML no controller); gere e grave a versão processada ao salvar (callback `before_save`). [A]
2. Ao exibir HTML vindo do banco, o Rails escapa por padrão; marcar como seguro (`raw`/`html_safe`) só se o HTML for confiável. [A base · C alerta de XSS: sanitize se vier de usuário]
3. Sempre use rotas nomeadas (`new_article_path`), nunca URLs digitadas: assim elas se adaptam a idioma e mudanças. [A]
4. Defina o idioma por: parâmetro da URL, depois cabeçalho `Accept-Language`, depois padrão. [A]
5. Ofereça links para trocar de idioma usando `url_for(locale: ...)` na página atual. [A]
6. Para protótipos sem designer, use um framework CSS (Bootstrap); não deixe `require_tree .` sem saber o que carrega. [A]
7. Menus devem marcar a página atual. [A]
8. Painel administrativo de CRUD: use pronto (ActiveAdmin) em vez de construir. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| URLs traduzidas ajudam SEO | `/pt-BR/usuarios/login` | 2012 | Em parte; prefixo de idioma basta na maioria dos casos [C] |
| ActiveAdmin é excelente para admin rápido | CRUD com validações | 2012 | Ainda existe; alternativas: Avo, Administrate, Madmin [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| RDiscount, Tilt | Markdown → HTML | — | Hoje use Redcarpet/Commonmarker/Kramdown [C] | Qualquer | Pouco usado [C] |
| twitter-bootstrap-rails + LESS + therubyracer | Bootstrap no Rails | — | Hoje: gem `bootstrap`/cssbundling ou Tailwind [C] | — | Obsoleto [C] |
| ActiveAdmin (+ Globalize3 inputs, Formtastic) | Admin CRUD | Admin interno rápido | — | Rails | ActiveAdmin ativo; plugin obsoleto [C] |
| rails-translate-routes, i18n_routing, translate_routes | Rotas traduzidas | — | — | — | Obsoletos; `route_translator` é a opção atual [C] |
| jQuery UI tabs | Abas por idioma | — | — | Navegador | Legado [C] |

## Receitas e comandos
```ruby
class ApplicationController < ActionController::Base
  around_action :switch_locale                       # Rails 5+ [C]
  def switch_locale(&action)
    locale = params[:locale] || request.env["HTTP_ACCEPT_LANGUAGE"].to_s[/^[a-z]{2}/]
    locale = :"pt-BR" if locale == "pt"
    locale = I18n.default_locale unless I18n.available_locales.map(&:to_s).include?(locale.to_s)
    I18n.with_locale(locale, &action)
  end
  def default_url_options = { locale: I18n.locale }
end
```

## Como o Akita decidiria (heurísticas)
- Conteúdo que é transformado (Markdown, imagens): processar uma vez e guardar, não a cada acesso. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** cache do HTML, rotas nomeadas, escolha de locale.
- **Concordo em parte:** `raw @article.body_html` sem sanitizar é risco de XSS se o Markdown vier de usuários. [C]
- **Discordo / alternativa:** o exemplo usa `I18n.locale =` global em `before_filter`; hoje `I18n.with_locale` evita vazamento de idioma entre requisições. [C]

## Correções
| No original | Correto |
|---|---|
| `before_filter` | `before_action` (Rails 4+) [C] |
| `RDiscount.new(\`article.body)` | crase solta; `RDiscount.new(article.body)` [C] |
| `app/uploads/stylesheets/active_admin.css` | `app/assets/...` [C] |
| Trecho de `set_locale` com `if` mal formatado | ver receita acima [C] |

## Termos explicados para o PM
- **SEO:** técnicas para aparecer melhor no Google.
- **Accept-Language:** cabeçalho que o navegador envia dizendo os idiomas preferidos do usuário.
- **XSS:** ataque em que alguém injeta código na página de outros usuários.

## Ligações
- Parte 1 (mesmo lote); "ActiveAdmin + Best in Place", "[#IF] ActiveAdmin + Editor HTML 5" (mesmo lote).
