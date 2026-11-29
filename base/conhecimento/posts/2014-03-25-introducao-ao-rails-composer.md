# Introdução ao Rails Composer

- **Fonte:** https://akitaonrails.com/2014/03/25/introducao-ao-rails-composer/
- **Data:** 25/03/2014 · **Tipo:** tutorial
- **Situação em 2026:** Datado · o Rails Composer perdeu relevância (o `rails new` ficou mais completo e há templates próprios); mas as escolhas que o Akita explica são das mais claras do lote: RSpec, PostgreSQL em vez de NoSQL, Slim, Puma em produção, sem Guard, CSS próprio em projeto sério.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Use um gerador de projetos (Rails Composer ou templates) em vez do esqueleto espartano do `rails new`, e nas escolhas: RSpec, PostgreSQL (fuja de NoSQL se tiver dúvida), Slim, Puma/Unicorn em produção medindo com New Relic, Bootstrap só para protótipo.

## Quando a LLM deve consultar este cartão
- Iniciar um projeto Rails novo e escolher a pilha padrão.
- PM pergunta "SQL ou NoSQL?" ou "qual framework de testes?".

## Regras práticas
1. Automatize a criação de projetos (template do `rails new` ou gerador) em vez de repetir configuração manual. [A]
2. Testes: use RSpec; "não nade contra a maré". [A]
3. Banco: se tem qualquer dúvida sobre NoSQL, não use NoSQL; em 99,99% dos casos um SQL decente (PostgreSQL) é melhor. [A]
4. Gems úteis de partida: simple_form, friendly_id, high_voltage (páginas estáticas), kaminari (paginação), better_errors. [A]
5. Servidor em produção: teste opções (Puma, Unicorn, Passenger) com monitoramento (New Relic) e ajuste; Puma "tem se provado excelente". [A]
6. Templates: Slim (performance perto de ERB e mais legível); evite HAML por ser até 2× mais lento. [A]
7. Teste contínuo com Guard costuma custar mais do que economiza; rode a suíte completa. [A]
8. CSS: projeto sério de cliente começa do zero; Bootstrap/Foundation para protótipos e apps descartáveis. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| RSpec sobre Test::Unit | Padrão da comunidade | 2014 | Em parte: Rails continua com Minitest por padrão; RSpec segue muito usado [C] |
| PostgreSQL em vez de NoSQL em 99,99% dos casos | NoSQL só com motivo claro | 2014 | Sim (PostgreSQL ainda é a escolha padrão; tem JSONB) [C] |
| Slim > ERB/HAML | Legibilidade + desempenho | 2014 | Gosto; ERB voltou a ser o padrão com Hotwire/ViewComponent [C] |
| Usa Thin em dev e Unicorn em produção "por costume" | Hábito | 2014 | Hoje Puma em ambos [C] |
| Guard atrapalha mais que ajuda | Configuração e falsos positivos | 2014 | Opinião válida |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Rails Composer (rails_apps_composer) | Gerar projeto configurado | — | Hoje (use templates próprios) [C] | Qualquer | Pouco mantido [C] |
| RSpec | Testes | Padrão de muitos times | — | Qualquer | Ativo |
| PostgreSQL | Banco | Padrão | — | Qualquer | Ativo |
| MongoDB | NoSQL | Só com motivo claro | Dúvida | Qualquer | Ativo |
| simple_form, friendly_id, high_voltage, kaminari, better_errors | Gems úteis | Conforme necessidade | — | Rails | Ativas (kaminari ou pagy) [C] |
| Slim, HAML, ERB | Templates | Slim/ERB | HAML (lento, segundo ele) | Rails | Ativos |
| Thin, Unicorn, Puma, Passenger, WEBrick | Servidores | Puma | Thin/Unicorn [C] | Linux | Puma padrão [C] |
| Guard | Testes contínuos | — | Segundo ele, quase sempre | — | Pouco usado [C] |
| Bootstrap, Foundation | CSS pronto | Protótipos | Projeto sério de cliente | Navegador | Bootstrap ativo; Foundation em declínio [C] |
| therubyracer | Runtime JS em Ruby | — | Hoje | Linux sem Node | Obsoleto [C] |

## Receitas e comandos
```bash
rails new app -d postgresql -T          # sem Minitest, para adicionar RSpec [C]
bundle add rspec-rails --group "development,test" && bin/rails g rspec:install
rails new app -m template.rb            # template próprio de projeto [C]
```

## Como o Akita decidiria (heurísticas)
- PM quer MongoDB "porque é flexível": PostgreSQL, a menos que haja razão técnica concreta. [A]
- Projeto descartável/protótipo: Bootstrap; produto de cliente: design próprio. [A]
- Escolha de servidor de aplicação: medir em produção, não por opinião. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** PostgreSQL por padrão; medir antes de escolher servidor; evitar Guard.
- **Concordo em parte:** RSpec × Minitest é escolha de time; com LLMs, seguir o padrão do Rails (Minitest) também é razoável.
- **Discordo / alternativa:** "CSS do zero" em projeto sério hoje costuma ser Tailwind ou um design system próprio, não CSS cru. [C]

## Termos explicados para o PM
- **Template de projeto:** receita que cria o projeto já com as escolhas padrão do time.
- **NoSQL:** bancos que não usam tabelas relacionais (MongoDB, Redis).
- **Servidor de aplicação:** programa que executa o app Ruby e responde às requisições (Puma).

## Ligações
- "Ruby, a linguagem do mundo Cloud" (2013), "Páginas Estáticas no Rails" (2011), "Aprendendo Ruby e Rails, Livros e Guias" (2014), mesmo lote.
