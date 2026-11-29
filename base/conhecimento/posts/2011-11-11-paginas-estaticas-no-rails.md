# Páginas Estáticas no Rails

- **Fonte:** https://akitaonrails.com/2011/11/11/paginas-estaticas-no-rails/
- **Data:** 11/11/2011 · **Tipo:** tutorial
- **Situação em 2026:** Atual · a solução (uma rota com `:id` + uma action que renderiza a view) ainda funciona no Rails 8; a sintaxe `match` sem verbo é que foi proibida no Rails 4+.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Em vez de criar uma rota e uma action vazia para cada página institucional, use uma única rota `page/:id` e uma action que renderiza a view correspondente, validando se o template existe.

## Quando a LLM deve consultar este cartão
- App Rails com páginas "Sobre", "Ajuda", "Termos".
- Detectar código repetido em rotas e controllers.

## Regras práticas
1. Se você está copiando e colando a mesma coisa em várias camadas (rotas, controller), algo está errado: generalize. [A]
2. Para páginas semi-estáticas que usam o layout do site: uma rota `get "page/:id"` e uma action que faz `render params[:id]`. [A]
3. Sempre valide se o template existe antes de renderizar; senão responda 404. [A] (validar também contra lista permitida evita renderizar templates indesejados [C])
4. Página totalmente estática, sem layout: coloque o HTML em `public/`. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Muitas rotas `match` e actions vazias são "efeito shotgun" | Mudança espalhada em vários lugares | 2011 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Rails routes/controllers | Páginas semi-estáticas | Poucas a dezenas de páginas | Conteúdo editado por não-devs: use CMS [D] | Qualquer | Atual |
| Gem high_voltage (thoughtbot) | Mesma ideia, pronta | Alternativa | — | Rails | Ativa [C] |

## Receitas e comandos
```ruby
# config/routes.rb (Rails 4+)
get "page/:id", to: "page#show", as: :page

# app/controllers/page_controller.rb
class PageController < ApplicationController
  PAGES = %w[sobre ajuda termos].freeze          # lista permitida [C]
  def show
    if PAGES.include?(params[:id])
      render params[:id]
    else
      head :not_found
    end
  end
end
```

## Como o Akita decidiria (heurísticas)
- PM pede "mais uma página institucional"? Adicione só a view, sem tocar rotas/controller. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** remover duplicação.
- **Concordo em parte:** `render params[:id]` com só `template_exists?` é aceitável, mas lista explícita de páginas é mais segura e clara. [C]
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| `match "page/hello" => "page#hello"` | No Rails 4+, `match` exige `via:`; use `get` [C] |

## Termos explicados para o PM
- **Rota:** regra que liga um endereço (URL) ao código que responde.
- **Action:** método do controller que atende uma rota.
- **Efeito shotgun:** uma mudança simples obriga a mexer em muitos arquivos.

## Ligações
- "Asset Pipeline para Iniciantes" (2012, mesmo lote).
