# Ruby, a linguagem do mundo Cloud

- **Fonte:** https://akitaonrails.com/2013/10/29/ruby-a-linguagem-do-mundo-cloud/
- **Data:** 29/10/2013 · **Tipo:** ensaio
- **Situação em 2026:** Datado · o retrato do ecossistema Ruby de 2013 (Chef, Puppet, Vagrant, Cloud Foundry, Heroku/Engine Yard) mudou: a infraestrutura migrou para Go (Docker, Kubernetes, Terraform); continua válida a ideia de "shared nothing" e a lista do que é básico para um dev Rails.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Em 2013 o Akita via Ruby como linguagem da nuvem: além do Rails maduro (rotas, Active Record, padrões como presenters e service objects, testes, Sidekiq), ferramentas de infraestrutura e PaaS eram feitas em Ruby, então ele recomendava estudar Chef e Vagrant além de Rails e testes.

## Quando a LLM deve consultar este cartão
- Contexto histórico de por que Ruby foi forte em DevOps.
- Montar a "stack padrão" de um app Rails (testes, filas, cache, monitoramento).
- Explicar arquitetura "shared nothing" e escala horizontal.

## Regras práticas
1. Mantenha a arquitetura "shared nothing" (processos sem estado compartilhado em memória/disco local) para poder escalar horizontalmente. [A]
2. Para apps maiores, organize com presenters/decorators, service objects e concerns em vez de models gigantes. [A]
3. Tarefas assíncronas: Sidekiq (Redis) era "o melhor sistema". [A] (Rails 8: Solid Queue também [C])
4. Básico do dev Rails: saber Rails, testes automatizados e front-end com pipeline automatizado; depois, automação de infraestrutura. [A]
5. Para comunicação em tempo real, considere serviços prontos (Pusher, PubNub) antes de montar infraestrutura própria. [A] (Rails tem Action Cable/Turbo Streams [C])
6. Se o MRI não bastar em desempenho, JRuby é opção com poucas mudanças. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Ruby está no motor da nuvem (5 de 7 PaaS usam ferramental Ruby) | Chef, Puppet, Bosh, Heroku | 2013 | Não mais: Go domina infra (Docker, K8s, Terraform) [C] |
| Mongoid é a melhor opção para MongoDB | — | 2013 | Mongoid segue ativo; MongoDB perdeu espaço em Rails [C] |
| Asset Pipeline faz o que todo framework deveria fazer | Minificar e otimizar | 2013 | Princípio sim; ferramenta mudou [C] |
| Poucos ecossistemas são tão verticais (front, back, infra) quanto Ruby, além de Java | — | 2013 | JavaScript/TypeScript e Go ocuparam esse espaço [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Rails, Minitest, RSpec, FactoryGirl/Fabricator | Web e testes | Apps web | — | Linux/macOS | Ativos (FactoryGirl virou FactoryBot) [C] |
| Backbone, Angular (1), Ember | Front-end SPA | — | Hoje | Navegador | Backbone/AngularJS mortos; Ember nicho [C] |
| Bootstrap, Foundation, Slim, HAML | CSS e templates | Protótipos / gosto | — | — | Bootstrap ativo; Tailwind popular [C] |
| CodeClimate, Travis-CI, New Relic | Qualidade, CI, APM | — | Travis perdeu espaço para GitHub Actions [C] | — | — |
| Sidekiq, Memcached, Mongoid | Filas, cache, ODM | — | — | — | Ativos |
| Unicorn, Passenger, Puma | Servidores | Puma | Unicorn [C] | Linux | Puma padrão [C] |
| Chef, Puppet, Vagrant, Berkshelf, Cloud Foundry, Bosh, OpenShift, Engine Yard | Infra/PaaS | — | Projetos novos | — | Em declínio; Docker/Terraform/K8s/Ansible dominam [C] |
| AWS EC2, Rackspace, DigitalOcean, Azure | IaaS | — | — | Nuvem | AWS e DO ativos [C] |

## Como o Akita decidiria (heurísticas)
- Em 2013 ele empurraria o PM para PaaS e automação de infraestrutura; em 2026 a mesma lógica aponta para PaaS ou Kamal/containers. [D/C]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** shared nothing, padrões de organização, testes como básico.
- **Concordo em parte:** a previsão de Ruby como "linguagem da nuvem" não se confirmou; a nuvem virou território de Go.
- **Discordo / alternativa:** para infraestrutura hoje, aprenda Docker, Terraform/OpenTofu, Kubernetes ou Kamal, não Chef. [C]

## Correções
| No original | Correto |
|---|---|
| Link de "Vagrant" aponta para o repositório do Bosh | Vagrant é da HashiCorp (vagrantup.com) [C] |
| "servicos", "opções" | serviços, opção [C] |

## Termos explicados para o PM
- **Shared nothing:** cada servidor do app não guarda nada só para si; qualquer um atende qualquer requisição, então é fácil adicionar mais.
- **IaaS × PaaS:** alugar máquinas virtuais × alugar uma plataforma que roda seu código.
- **Service object:** classe que encapsula uma ação de negócio (ex.: "efetuar pagamento").

## Ligações
- "[Heroku Tips] Enciclopédia do Heroku", "Introdução ao Rails Composer" (mesmo lote).
