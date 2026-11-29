# Twitter muda de Ruby para Java. Ruby é 3x mais lento que Java.

- **Fonte:** https://akitaonrails.com/2011/04/16/twitter-muda-de-ruby-para-java-ruby-e-3x-mais-lento-que-java/
- **Data:** 16/04/2011 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · o raciocínio (desempenho não é a única variável; "você não é o Twitter"; cuidado com falácias) vale até hoje. Datado: lista de ferramentas de teste e Goliath.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
"O Twitter saiu do Ruby, logo Ruby é ruim" é generalização apressada: o ganho veio de mudar a arquitetura (síncrona → assíncrona) e de pagar dívida técnica; para a maioria dos projetos, produtividade custa mais que servidor.

## Quando a LLM deve consultar este cartão
- O PM pergunta "essa linguagem é lenta, devo trocar?".
- Notícias de empresa grande trocando de tecnologia.
- Decidir entre produtividade e desempenho bruto.

## Regras práticas
1. Antes de trocar de linguagem por desempenho, olhe o uso real do servidor (ex.: gráfico de CPU); se a máquina está ociosa, ficar 3x mais rápido não traz benefício. [A]
2. Desempenho não é a única variável: produtividade, manutenção e prazer do time entram na conta; quase sempre alugar mais máquina é mais barato que perder produtividade. [A]
3. "Você não é o Twitter": casos de escala extrema são exceção, não regra. [A]
4. Leia a fonte original, não a manchete: o Twitter atribuiu o ganho à arquitetura assíncrona e à dívida técnica acumulada. [A]
5. Se precisa de mais vazão, mude a arquitetura (assíncrono, filas) antes de trocar de linguagem; o ecossistema Ruby tem opções. [A]
6. Reconheça as falácias: generalização apressada, efeito manada, viés de confirmação, correlação ≠ causa, solução perfeita. [A]
7. Para serviço pequeno e crítico de verdade, até C pode fazer sentido; para aplicação complexa, escolha por produtividade. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Ruby é uma das linguagens mais lentas em uso e ninguém esconde isso | — | 2011 | Ruby ficou bem mais rápido (YJIT, Ruby 3.x); ainda não é das mais rápidas [C] |
| Criticaria o Twitter por reescrever tanta infraestrutura do zero | Ferramentas já existiam | 2011 | Opinião |
| Usa-se Java por produtividade, não desempenho (frente a C) | Troll declarado no fim | 2011 | Argumento válido |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby on Rails | Produtividade web | Maioria dos apps web | Escala extrema com gargalo comprovado | Linux | Atual |
| Munin | Gráficos de uso de servidor | Monitorar | — | Linux | Datado (hoje Grafana/Prometheus, Datadog) [C] |
| Goliath | Servidor Ruby assíncrono | — | — | Ruby | Obsoleto (hoje Falcon, async) [C] |
| Capybara, RSpec, Cucumber, Factory Girl | Testes | Capybara/RSpec atuais | Riot, Steak, Akephalos mortos | Ruby | Factory Girl virou FactoryBot [C] |
| Raphters (C) | Framework web em C (troll) | Nunca para app comum | — | — | Obscuro |

## Como o Akita decidiria (heurísticas)
- Se o PM ler "empresa X trocou de tecnologia" e quiser fazer o mesmo, ele pediria dados do próprio sistema primeiro. [A/D]
- Se o app for lento, primeiro arquitetura e medição; troca de linguagem por último. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** integralmente; a própria saída de várias empresas de microserviços de volta a monólitos (ex.: casos divulgados em 2023) reforça "você não é o Twitter". [C]

## Termos explicados para o PM
- **Síncrono / assíncrono:** esperar cada tarefa terminar vs. disparar várias e tratar quando voltarem.
- **Vazão (throughput):** quantas requisições por segundo o sistema aguenta.
- **Generalização apressada:** concluir sobre todos a partir de um caso.

## Ligações
- Tradução: Regras de Otimização — https://akitaonrails.com/2008/07/21/tradu-o-regras-de-otimiza-o/
- Rails serve para grandes aplicações? — https://akitaonrails.com/2008/03/12/rails-serve-para-grandes-aplica-es/
