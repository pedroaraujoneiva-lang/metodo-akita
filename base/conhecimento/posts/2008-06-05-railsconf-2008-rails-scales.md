# RailsConf 2008 - Rails Scales!

- **Fonte:** https://akitaonrails.com/2008/06/05/railsconf-2008-rails-scales/
- **Data:** 05/06/2008 · **Tipo:** post (cobertura de evento com análise)
- **Situação em 2026:** Atemporal na tese · as ferramentas citadas (mongrel, BackgrounDRB, Ferret, Fuzed) estão mortas, mas "meça antes de otimizar, lance cedo, o gargalo é a arquitetura e o banco" continua sendo a regra.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Escalar não depende do framework, e sim da arquitetura inteira (banco, disco, rede, estrutura de dados); por isso lance cedo com o que tem, faça o óbvio (índices, cache, logs sob controle) e só reestruture com dados reais de uso.

## Quando a LLM deve consultar este cartão
- O PM pergunta "isso vai aguentar se fizer sucesso?" ou "Rails/Python escala?".
- Decidir se vale montar arquitetura complexa (microserviços, sharding) antes do lançamento.
- Preparar o sistema para um pico de acesso (TV, imprensa, redes sociais).
- Escolher o que otimizar primeiro num sistema lento.

## Regras práticas
1. Quando discutir escala, separe desempenho de escalabilidade; algo rápido pode não escalar e vice-versa. [A]
2. Antes do lançamento, não crie arquitetura baseada em "feeling"; use o que tem à mão, lance cedo e colete dados. [A]
3. Mesmo sem otimizar cedo, faça o óbvio: índices corretos nas tabelas, logs que não gerem gigabytes por hora, cache onde der. [A]
4. Meça antes de otimizar ("mire antes de atacar"): use ferramenta de monitoramento (na época New Relic, FiveRuns). [A]
5. Os gargalos aparecem primeiro no banco de dados, nos discos e na rede, não no framework. Ex.: YellowPages.com sofreu com o Oracle não gostando de muitas conexões, e com o carregamento de imagens e CSS. [A]
6. Para picos de tráfego, maximize cache (até page cache na página inicial) e use infraestrutura elástica; visitantes de pico costumam ser de baixa qualidade (poucos se cadastram). [A]
7. Não confie em teste de carga para prever comportamento real: mil usuários se comportam muito diferente de um milhão (Blaine Cook). [A, citando]
8. Se fizer muito sucesso, espere reestruturar partes da aplicação; não há solução imediata nem óbvia. [A]
9. Para muitos processos de aplicação, I/O acaba antes da CPU (na época: ~3 mongrels por CPU bastavam). [A, número datado]
10. Prefira o desempenho de front-end (imagens, CSS, JS) seguindo guias como o do Yahoo; muitas vezes é o maior ganho. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Ruby/Rails não são performáticos, mas são escaláveis | Escalabilidade vem da arquitetura | 2008, crise de quedas do Twitter | Sim na tese; Ruby ficou bem mais rápido (YJIT) [C] |
| O "problema do Twitter" não é o Rails | Era a estrutura de dados de amigos-de-amigos (Ezra) | 2008 | Em parte: o Twitter migrou partes para Scala/JVM depois [C] |
| Otimização prematura é erro, mas não fazer o óbvio também | Índices, logs, cache | 2008 | Sim |
| O mundo vai para cloud elástica | AWS, Heroku, Engine Yard; deploy com `git push` | 2008 | Sim, confirmou-se [C] |
| Nenhum de vocês será um Twitter | É muito raro | 2008 | Sim: não arquitete para escala que não tem |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Heroku | Deploy com `git push` | Protótipos e apps pequenos | Custo alto em escala [C] | Nuvem | Ativo, sem plano gratuito desde 2022 [C] |
| AWS EC2 | Infra elástica | Escala sob demanda | — | Nuvem | Atual |
| New Relic / FiveRuns TuneUp | Monitorar e achar gargalos | Sempre em produção | — | — | New Relic ativo; FiveRuns extinto [C] |
| memcached | Cache em memória | Leitura repetida (Warbook: 95% dos hits) | — | Linux | Atual; Redis/Solid Cache são alternativas [C] |
| Nginx | Servidor web/proxy | Na frente da aplicação | — | Linux | Atual |
| Sphinx (no lugar de Ferret) | Busca textual | Na época | — | Linux | Hoje: busca do PostgreSQL, Meilisearch, Elasticsearch [C] |
| BJ (no lugar de BackgrounDRB) | Jobs em segundo plano | Na época | — | — | Obsoletos; hoje Sidekiq, Solid Queue, GoodJob [C] |
| Fuzed (Erlang/YAWS), Vertebra | Orquestrar instâncias | — | — | — | Mortos [C] |
| mongrel, thin, ebb | Servidores Ruby | — | — | — | Obsoletos; hoje Puma [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir microserviços ou sharding antes do lançamento, ele diria para lançar o monólito simples e medir primeiro. [D]
- Se o PM avisar que vai aparecer na TV, ele colocaria cache agressivo na página de entrada e garantiria escala elástica, sem reescrever nada. [A/D]
- Se o sistema estiver lento, ele olharia primeiro índices do banco, conexões, logs e assets do front-end antes de culpar a linguagem. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a ordem "lance → meça → otimize o gargalo real" segue válida e é a defesa contra overengineering.
- **Concordo em parte:** "teste de carga é impossível" é exagero; hoje ferramentas (k6, Locust) ajudam a achar limites óbvios, ainda que não simulem o comportamento humano. [C]
- **Discordo / alternativa:** números como "3 mongrels por CPU" não servem mais; meça com Puma/threads no seu hardware. [C]

## Termos explicados para o PM
- **Escalabilidade:** capacidade de atender mais usuários adicionando recursos.
- **Sharding:** dividir o banco em pedaços por critério (ex.: por cliente).
- **Cache:** guardar uma resposta pronta para não recalcular; como deixar a resposta de uma pergunta frequente colada na parede.
- **Índice de banco:** o "índice remissivo" da tabela, para achar registros sem ler tudo.

## Ligações
- RailsConf 2008: A Controvérsia MagLev: https://akitaonrails.com/2008/06/04/railsconf-2008-a-controv-rsia-maglev/
- Rails Podcast Brasil, Especial QCon - John Straw (YellowPages.com) e Matt Aimonetti: https://akitaonrails.com/2008/11/21/rails-podcast-brasil-especial-qcon-john-straw-yellowpages-com-e-matt-aimonetti-merb/
