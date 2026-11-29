# A Controvérsia Test::Unit vs RSpec/Cucumber

- **Fonte:** https://akitaonrails.com/2011/04/17/a-controversia-test-unit-vs-rspec-cucumber/
- **Data:** 17/04/2011 · **Tipo:** ensaio / história
- **Situação em 2026:** Atemporal (conceito) · a história TDD → BDD e o critério "conceito antes de ferramenta" valem; a lista de ferramentas envelheceu (Test::Unit virou Minitest; Hudson virou Jenkins e hoje GitHub Actions; Cucumber raro em Rails).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Test::Unit vs RSpec é discussão estética: o que importa é entender testes e BDD (descrever comportamento do ponto de vista do stakeholder); comece com o que vem na linguagem e minimize dependências.

## Quando a LLM deve consultar este cartão
- Escolher framework de testes para um projeto (Ruby ou outro).
- Decidir se usa testes em linguagem natural (Cucumber/Gherkin).
- Definir "pronto" de uma história com testes de aceitação.

## Regras práticas
1. Iniciante: comece pelo framework de testes padrão da linguagem/framework (no Rails, o que os geradores criam); depois experimente RSpec. [A]
2. Ferramenta não substitui conceito; sem entender o que testar, qualquer ferramenta fracassa. [A]
3. Escreva testes que descrevem comportamento (o que o código deve fazer para o stakeholder), dá para fazer isso com qualquer framework. [A]
4. Cucumber/linguagem natural só faz sentido se clientes leem os testes; senão é trabalho duplicado. [A, concordando com DHH]
5. Em bibliotecas, minimize dependências externas: exigir RSpec só para testar afasta colaboradores. [A]
6. Teste com cobertura alta não basta se o software não entrega o que o stakeholder precisa. [A]
7. Rode os testes sempre, automaticamente, num servidor de integração contínua. [A]
8. Estude a base: definição de teste unitário (IEEE 1008-1987), SWEBOK, história do TDD/BDD. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Compartilha a opinião do DHH (Test::Unit basta) | Voltar ao Test::Unit foi alívio | 2011 | Em 2026 RSpec continua muito usado; ambos são legítimos [C] |
| TDD/BDD não são dogmas; há só dados empíricos | — | 2011 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Test::Unit / Minitest | Testes padrão Ruby/Rails | Padrão em Rails | — | Ruby | Atual (Minitest) [C] |
| RSpec | Testes estilo BDD | Times que gostam da DSL | Biblioteca que quer zero dependências | Ruby | Atual |
| Cucumber (Gherkin) | Especificação executável em linguagem natural | Cliente lê os testes | Só devs leem | Várias | Nicho |
| Capybara | Simular usuário no navegador | Testes de sistema | — | Ruby | Atual |
| Factory Girl | Dados de teste | — | Hoje FactoryBot ou fixtures [C] | Ruby | Renomeado |
| Hudson/Jenkins | Integração contínua | — | Hoje GitHub Actions etc. [C] | — | Jenkins atual, menos usado |
| Pickle, Akephalos, Celerity, Culerity, env.js, Evergreen, Metric-Fu, Steak | Diversos | — | Mortos [C] | Ruby | Obsoletos |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "qual ferramenta de teste?", ele usaria a padrão do framework e investiria em escrever bons testes de comportamento. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** conceito antes de ferramenta; poucas dependências.
- **Complemento:** com LLM escrevendo código, testes de aceitação legíveis pelo PM (ex.: descrição clara em cada teste) voltam a ter valor como "contrato" verificável. [C]

## Correções
| No original | Correto |
|---|---|
| `class Cart < ActiveModel::TestCase` | Classe de teste deveria ter outro nome (ex.: `CartTest < ActiveSupport::TestCase`); como está, sobrescreve o modelo `Cart` [C] |
| "Chelismky" | Chelimsky |

## Termos explicados para o PM
- **TDD:** escrever o teste antes do código.
- **BDD:** TDD focado em descrever comportamento esperado pelo negócio.
- **Definição de pronto (Done):** critério combinado para dizer que algo está terminado.
- **Integração contínua:** servidor que roda os testes a cada mudança.

## Ligações
- A Controvérsia CoffeeScript — https://akitaonrails.com/2011/04/16/a-controversia-coffeescript/
- [Small Bite] Um pouco tarde: O Grande Debate Sobre TDD — https://akitaonrails.com/2014/08/23/small-bite-um-pouco-tarde-o-grande-debate-sobre-tdd/
