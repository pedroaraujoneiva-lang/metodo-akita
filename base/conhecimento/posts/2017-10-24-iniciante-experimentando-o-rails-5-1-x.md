# Iniciante Experimentando o Rails 5.1.x

- **Fonte:** https://akitaonrails.com/2017/10/24/iniciante-experimentando-o-rails-5-1-x/
- **Data:** 24/10/2017 · **Tipo:** tutorial
- **Situação em 2026:** Datado nas ferramentas (Webpacker, que foi descontinuado; jQuery/CoffeeScript), atual no método de upgrade e na recomendação de considerar Turbolinks (hoje Turbo/Hotwire) antes de um SPA completo.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Para atualizar Rails, tenha testes nas partes críticas e suba uma versão de cada vez lendo o guia de upgrade e as release notes; o Rails 5.1 abraçou Yarn e Webpack (fim do vendor manual de JS), mas antes de um React/Redux completo considere Turbolinks.

## Quando a LLM deve consultar este cartão
- **Atualizar a versão do Rails** de um projeto.
- Decidir entre SPA (React) e HTML do servidor com Turbo.

## Regras práticas
1. Upgrade de framework: só com cobertura de testes razoável (pelo menos testes de funcionalidade nas partes críticas). [A]
2. Suba uma versão de cada vez (4.1 → 4.2 → 5.0 → 5.1), resolvendo deprecações e mudanças de configuração a cada passo. [A]
3. Leia o "Guide for Upgrading Ruby on Rails" e as release notes antes de perguntar; quase tudo está no Rails Guides. [A]
4. Desligue no `rails new` o que não vai usar (`--skip-action-mailer` etc.). [A]
5. Use um gerenciador de processos (Foreman) com `Procfile.dev` para subir app e servidor de assets juntos. [A] (hoje `bin/dev` [C])
6. Considere Turbolinks/Turbo antes de adicionar React/Redux completos. [A]
7. Não brigue com as convenções do framework. [A]
8. Não despreze ferramentas antigas (jQuery, CoffeeScript, Sprockets): resolveram problemas reais antes de ES6/HTML5 existirem. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| A maioria dos projetos estava no Rails 4.2 | Clientes demoram a atualizar | 2017 | Padrão se repete com versões novas [C] |
| Rails 5.1 suporta "tudo que o ecossistema JS oferece" | Yarn + Webpacker | 2017 | Rails 7+ mudou de rumo: importmap por padrão, Webpacker aposentado [C] |
| Sass nasceu na comunidade Rails; Less foi a cópia usada pelo Bootstrap | História | 2017 | Simplificação; Bootstrap 4+ voltou ao Sass [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Webpacker, webpack-dev-server, Yarn | JS no Rails 5.1–6 | Legado | Novos | Node | Webpacker aposentado (Shakapacker é o fork) [C] |
| Foreman / Procfile.dev | Subir vários processos | Dev | — | Linux/macOS | `bin/dev` (foreman/overmind) [C] |
| Turbolinks | Navegação rápida sem SPA | Sites "normais" | SPA complexo | Navegador | Virou Turbo (Hotwire) [C] |
| React, Angular | SPA | Interfaces muito interativas | Quando Turbo resolve | Navegador | React ativo [C] |
| jQuery, CoffeeScript | JS antigo | Legado | Novos | — | Legado |

## Receitas e comandos
```bash
bin/rails app:update     # após mudar a versão no Gemfile, revisar diffs de config [C]
bin/dev                  # Rails 7+: sobe app e assets [C]
```

## Como o Akita decidiria (heurísticas)
- Projeto parado em versão antiga: testes primeiro, depois upgrade incremental. [A]
- PM quer "app moderno em React": validar se Turbo não resolve com menos complexidade. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** método de upgrade; Turbo antes de SPA.
- **Concordo em parte:** a aposta no Webpacker foi revertida pelo próprio Rails.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "diretório `app/javascripts/packs`" | `app/javascript/packs` (singular) [C] |
| Flag citada como `--webpack-react` | `--webpack=react` [C] |
| "Javascript 5" | ECMAScript 5 [C] |

## Termos explicados para o PM
- **Deprecação:** aviso de que algo vai deixar de existir numa versão futura.
- **SPA:** aplicação de página única, renderizada pelo JavaScript no navegador.
- **Turbo:** técnica do Rails que troca só partes da página, dando sensação de app sem SPA.

## Ligações
- "Checklist de Deploy do Rails 5.1 no Heroku" (2017), "[Small-Bites] Em defesa do Asset Pipeline" (2014), "[Akitando] #39 - A História do Front-End" (2019), mesmo lote.
