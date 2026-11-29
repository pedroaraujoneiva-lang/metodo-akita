# [#IF] ActiveAdmin + Editor HTML 5

- **Fonte:** https://akitaonrails.com/2013/05/13/if-activeadmin-editor-html-5/
- **Data:** 13/05/2013 · **Tipo:** tutorial
- **Situação em 2026:** Datado · as extensões (wysihtml5, Dragonfly para ActiveAdmin) envelheceram; a tese de embutir funcionalidades de CMS no app Rails em vez de forçar um CMS pronto, e de preferir admin "quadrado" e explícito, continua válida.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Com ActiveAdmin e algumas extensões (editor WYSIWYG, uploads com Dragonfly, permissões com CanCan, versionamento com PaperTrail) dá para montar rapidamente um CMS dentro do próprio app Rails, o que é melhor do que "forçar" um CMS genérico além do que ele faz.

## Quando a LLM deve consultar este cartão
- PM pede área administrativa ou "um CMS" dentro do sistema.
- Escolher gem de painel administrativo para Rails.

## Regras práticas
1. Para CRUDs administrativos, use um admin pronto (ActiveAdmin) e estenda-o, em vez de escrever "mais um clone". [A]
2. É mais prático incorporar funções de CMS ao app do que adaptar um CMS limitado para fazer mais do que ele foi feito. [A]
3. Admin customizável e dinâmico demais sai do controle (ActiveScaffold, RailsAdmin); prefira algo mais simples e explícito. [A]
4. Combine peças: editor rico, upload de imagens, permissões e histórico de versões. [A]
5. Lembre de declarar os assets do admin para pré-compilação em produção. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| ActiveAdmin é a opção de admin que melhor se adaptou | Simples e explícito, ecossistema de extensões | 2013 | Ainda usado; hoje há Avo, Administrate, Madmin [C] |
| Não existe admin que satisfaça todos | — | 2013 | Sim |
| Formtastic × SimpleForm é questão de preferência | Prós e contras | 2013 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ActiveAdmin | Painel admin | CRUD interno | UI muito customizada | Rails | Ativo [C] |
| activeadmin-wysihtml5 / wysihtml5 | Editor rico | — | Hoje: Action Text (Trix/Lexical) [C] | Navegador | Obsoleto [C] |
| Dragonfly, CarrierWave, Paperclip | Uploads | — | Hoje: Active Storage [C] | Rails | Paperclip morto; outros nicho [C] |
| CanCan | Permissões | — | Hoje: CanCanCan ou Pundit [C] | Rails | CanCan abandonado [C] |
| PaperTrail | Histórico de versões de registros | Auditoria | — | Rails | Ativo [C] |
| MongoMapper/MongoDB | ODM | — | — | — | Pouco usado em Rails [C] |

## Receitas e comandos
```ruby
ActiveAdmin.register Page do
  permit_params :title, :body      # Rails 4+ [C]
  form do |f|
    f.inputs { f.input :title; f.input :body }
    f.actions                      # (no post: f.buttons, API antiga)
  end
end
```

## Como o Akita decidiria (heurísticas)
- PM pede "CMS para editar páginas": model `Page` + admin + editor rico, não WordPress acoplado. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** embutir CMS simples no app; admin explícito.
- **Concordo em parte:** para sites de conteúdo puro, um CMS dedicado pode ser melhor (ver cartão de Peter Cooper sobre WordPress).
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| `f.buttons` | `f.actions` nas versões atuais do ActiveAdmin/Formtastic [C] |

## Termos explicados para o PM
- **CMS:** sistema para editar conteúdo de site sem programar.
- **WYSIWYG:** editor "o que você vê é o que você tem", como um mini-Word.
- **CRUD:** criar, ler, atualizar, apagar.

## Ligações
- "ActiveAdmin + Best in Place" (2012), "I18n Mínima em Rails 3.2 - Parte 2" (mesmo lote).
