# Asset Pipeline para Iniciantes

- **Fonte:** https://akitaonrails.com/2012/07/01/asset-pipeline-para-iniciantes/
- **Data:** 01/07/2012 · **Tipo:** tutorial
- **Situação em 2026:** Datado · os problemas que o pipeline resolve (concatenar, minificar, impressão digital no nome para cache longo, pré-compilar em produção) continuam reais, mas o Rails 7/8 trocou Sprockets por Propshaft + importmap/jsbundling, e HTTP/2 reduziu a necessidade de concatenar.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
O Asset Pipeline (Rails 3.1+) junta e minifica CSS/JS a partir de arquivos de manifesto, gera nomes com hash do conteúdo para permitir cache de um ano e precisa de `assets:precompile` antes de ir para produção.

## Quando a LLM deve consultar este cartão
- Entender um projeto Rails antigo (3.x–6.x) com Sprockets.
- Explicar ao PM por que arquivos estáticos têm nomes com "códigos" e por que o deploy pré-compila.
- Configurar cache de arquivos estáticos.

## Regras práticas
1. Menos arquivos e menores carregam mais rápido: concatene e minifique CSS/JS em produção; em desenvolvimento, mantenha separados para depurar. [A] (com HTTP/2, concatenar pesa menos [C])
2. Use nomes com impressão digital (hash do conteúdo) e cache longo (1 ano); quando o conteúdo muda, o nome muda e o navegador baixa de novo. [A]
3. Sempre pré-compile os assets no deploy; sem isso, produção dá erro 500. [A]
4. Nunca escreva caminhos de assets à mão; use helpers (`image_tag`, `stylesheet_link_tag`). [A]
5. Declare dependências em ordem explícita no manifesto quando a ordem importar (plugins jQuery); `require_tree .` só se não houver dependência de ordem. [A]
6. Não coloque `public/assets` no Git. [A]
7. Use Sass (SCSS) se você sabe CSS. [A]; não comece por CoffeeScript se é iniciante. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Compass é indiscutível para quem usa Sass | Mixins úteis | 2012 | Não: Compass morreu; prefixos via Autoprefixer [C] |
| Iniciante deve esquecer CoffeeScript por enquanto | Não complicar | 2012 | CoffeeScript está morto; use JS moderno [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Sprockets (Asset Pipeline) | Compilar/concatenar assets | Projetos legados | Projetos novos (Rails 8 usa Propshaft) [C] | Qualquer | Legado [C] |
| Sass/SCSS | CSS com variáveis e mixins | Quando ajuda | — | Qualquer | Ativo (dart-sass); CSS nativo tem variáveis e nesting [C] |
| Compass, CoffeeScript, therubyracer, Uglifier | — | — | Projetos novos | — | Obsoletos [C] |
| jQuery / jquery_ujs | JS | Legado | Novos (Hotwire/Stimulus no Rails 7+) [C] | Navegador | Legado [C] |

## Receitas e comandos
```bash
RAILS_ENV=production bin/rails assets:precompile   # ainda existe com Propshaft [C]
```

## Como o Akita decidiria (heurísticas)
- Projeto Rails com CSS/JS: siga a convenção do framework para assets em vez de inventar estrutura própria. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** princípios de cache por impressão digital e helpers.
- **Concordo em parte:** as ferramentas mudaram por completo.
- **Discordo / alternativa:** num Rails 8 novo, use Propshaft + importmap (sem Node) ou jsbundling/cssbundling se precisar de build. [C]

## Correções
| No original | Correto |
|---|---|
| Vários caminhos aparecem como `app/uploads/...` e `public/uploads` | São `app/assets/...` e `public/assets` (substituição indevida no arquivo do blog) [C] |
| `rails s e production` | `rails s -e production` [C] |
| `app/stylesheets/application.css` | `app/assets/stylesheets/application.css` [C] |

## Termos explicados para o PM
- **Asset:** arquivo estático (imagem, CSS, JavaScript).
- **Minificar:** tirar espaços e encurtar nomes para o arquivo ficar menor.
- **Impressão digital (fingerprint):** código no nome do arquivo calculado a partir do conteúdo.

## Ligações
- "Asset Pipeline para Iniciantes - Parte 2", "Em defesa do Asset Pipeline" (2014), "Rails Assets" (2013), mesmo lote.
