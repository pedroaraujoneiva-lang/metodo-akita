# Aprendendo Ruby e Rails, Livros e Guias

- **Fonte:** https://akitaonrails.com/2014/07/13/aprendendo-ruby-e-rails-livros-e-guias/
- **Data:** 13/07/2014 · **Tipo:** post (resenha + guia de estudo)
- **Situação em 2026:** Datado · os livros citados são de Rails 4 (alguns têm edições novas: POODR 2ª ed., Metaprogramming Ruby 2, Agile Web Development with Rails 8); as recomendações técnicas (Sidekiq em vez de fila em banco, Bootstrap como anti-padrão) mudaram de contexto; os princípios de estudo continuam atemporais.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Resenha do livro "Conhecendo Rails" (Eustáquio Rangel) com uma trilha de leitura de iniciante a avançado, críticas a escolhas datadas e o recado de que conhecimento é responsabilidade sua e livros são investimento barato.

## Quando a LLM deve consultar este cartão
- PM pergunta por onde estudar Ruby/Rails.
- Escolher fila de tarefas, framework de testes ou CSS para iniciante.

## Regras práticas
1. Iniciante: comece pela pilha padrão do Rails (Test::Unit/Minitest e fixtures) e depois evolua para RSpec e FactoryGirl/FactoryBot. [A]
2. Iniciante: aprenda o básico de Rails primeiro (motivação) e estude Ruby em paralelo. [A]
3. Aprenda Active Record a fundo: relations, Arel em vez de SQL em strings, processar em lotes (`find_each`) em vez de carregar tudo na memória. [A]
4. Use ERB como base; HAML/Slim são opcionais. Sass vem no Rails e é essencial. [A]
5. Fila em tabela do banco é anti-padrão; use Sidekiq (ou Resque). [A] (ver crítica: Rails 8 adotou Solid Queue em banco [C])
6. Deploy: 12-factor e configuração em variáveis de ambiente (dotenv). [A]
7. Testar é um processo; aprenda TDD. [A]
8. Livros ficam defasados; acompanhe os autores e release notes. Não leia livro intermediário de capa a capa; use como referência. [A]
9. Seu conhecimento é sua responsabilidade; nenhuma empresa é obrigada a investir em você. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Bootstrap "é um conjunto de anti-patterns de front-end; fique longe" | Classes macarrônicas | 2014 | Opinião forte; Bootstrap segue útil para protótipos [C] |
| Delayed Job/fila em banco não se usa mais | Anti-padrão | 2014 | Mudou: Solid Queue (banco) é padrão no Rails 8, graças a `SKIP LOCKED` [C] |
| Cucumber não se usa mais tanto, mas BDD continua relevante | — | 2014 | Sim |
| "Learn Ruby The Hard Way" é o livro único para começar | Sólido | 2014 | Opinião |
| "Ruby Under a Microscope" é o único realmente avançado | Internals do MRI | 2014 | Bom, mas desatualizado (Ruby 2.x) [C] |
| R$ 1.000 em livros e cursos é barato perto do retorno | Investimento | 2014 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Minitest/Test::Unit, fixtures | Testes padrão Rails | Iniciante; times que seguem o padrão | — | Qualquer | Atual |
| RSpec, FactoryGirl/FactoryBot, Fabrication | Testes | Depois do básico | — | Qualquer | Ativos |
| Sidekiq, Resque, Delayed Job | Filas | Sidekiq | Delayed Job [C] | Redis | Sidekiq ativo; Solid Queue nativo [C] |
| Spring, Turbolinks, page/action caching | Rails 4.x | — | — | — | Spring opcional; Turbolinks virou Turbo; caching de página saiu do core [C] |
| Capistrano, Mina, Ansible, Chef, Puppet, OpsWorks | Deploy/infra | — | — | Linux | Ansible ativo; Kamal no Rails 8 [C] |
| Bootstrap, Compass, Susy, Bourbon Neat, Polymer Paper | CSS | — | Compass/Susy/Neat/Polymer (mortos) [C] | — | — |
| Paperclip, CarrierWave, Dragonfly | Upload | — | Hoje Active Storage [C] | — | — |

## Como o Akita decidiria (heurísticas)
- PM quer aprender sozinho: trilha = livro de iniciante + curso + depois POODR/Eloquent Ruby/Confident Ruby. [A]
- Tarefa em background: em 2014, Sidekiq; em 2026, Solid Queue para começar e Sidekiq quando a escala pedir. [A/C]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** estudo contínuo, responsabilidade pessoal, livros como referência.
- **Concordo em parte:** "banco como fila é anti-padrão" envelheceu com PostgreSQL moderno e Solid Queue.
- **Discordo / alternativa:** "fique longe do Bootstrap" é forte demais para protótipos e painéis internos.

## Correções
| No original | Correto |
|---|---|
| `config/secrets.txt` | `config/secrets.yml` (hoje `credentials.yml.enc`) [C] |
| Confident Ruby "do Avdi Grimm e Sandi Metz" | Confident Ruby é só de Avdi Grimm [C] |

## Termos explicados para o PM
- **Fixture:** dados de teste fixos em arquivos.
- **Fila de tarefas:** lista de trabalhos que processos em segundo plano executam.
- **TDD:** escrever o teste antes do código.

## Ligações
- "Conversando com David Black" (2007, Ruby antes de Rails, opinião oposta); "Introdução ao Rails Composer" (2014); "[Akitando] #29 - O que eu devo estudar?" (2018).
