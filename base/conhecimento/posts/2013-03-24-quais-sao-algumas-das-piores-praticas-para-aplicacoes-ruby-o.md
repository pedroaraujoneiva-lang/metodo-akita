# Quais são algumas das piores práticas para aplicações Ruby on Rails?

- **Fonte:** https://akitaonrails.com/2013/03/24/quais-sao-algumas-das-piores-praticas-para-aplicacoes-ruby-on-rails--2/
- **Data:** 24/03/2013 · **Tipo:** ensaio / checklist
- **Situação em 2026:** Atual · quase todas as práticas valem (testes, ORM bem usado, N+1, índices, Postgres por padrão, README, CI, Brakeman, "pronto = em produção"). Datado: CodeClimate/Travis-CI (hoje GitHub Actions etc.), HStore (hoje JSONB), master/slave (hoje primária/réplica), `destroy_all(expired: true)` (sintaxe removida).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Os piores erros em apps Rails são básicos: sem testes, nomes fora do inglês, CSS/JS inline, SQL na mão por "desempenho", NoSQL sem motivo, setup não documentado e código que não chega a produção.

## Quando a LLM deve consultar este cartão
- Revisar ou começar um app Rails (ou web em geral).
- Escolher banco de dados.
- Definir o que é "pronto".
- Resgatar projeto problemático.

## Regras práticas
1. Tenha testes executáveis que protejam contra regressão (antes ou depois do código, tanto faz); sem eles, até atualização de segurança pode introduzir bugs. [A]
2. Nomes em inglês no código; textos de interface em `config/locales` (i18n), nunca espalhados em models/controllers. [A]
3. Nada de CSS/JS inline nas views; use a estrutura de assets do framework. [A]
4. Não tente ser mais esperto que o ORM: SQL manual "por desempenho" quase nunca ganha e costuma abrir SQL injection. Aprenda a API. [A]
5. Evite N+1: use `includes` para carregar associações (11 consultas → 2). [A]
6. Filtre no banco, não em Ruby: `where(...)` em vez de `all.select {...}`; use escopos. Escolha `destroy_all` (roda callbacks) ou `delete_all` (SQL direto) conscientemente. [A]
7. Não desligue validações (`save(validate: false)`) para "resolver rápido". [A]
8. Use banco relacional, de preferência PostgreSQL; NoSQL só com justificativa técnica incontestável. Postgres cobre geolocalização (PostGIS) e atributos dinâmicos. [A] Hoje: JSONB. [C]
9. Crie índices; ajuste a configuração padrão do banco; separe leitura pesada (relatórios) numa réplica somente leitura. [A]
10. O projeto deve subir com `bundle` + migração; qualquer passo extra vai no README. [A] Hoje: `bin/setup`. [C]
11. Aprenda o básico de administração Linux e segurança de servidor (portas fechadas) antes de culpar o framework. [A]
12. Use análise de qualidade, CI e Brakeman (scanner de segurança) sempre atualizado. [A]
13. "Pronto" = no repositório, testes passando no CI, em produção, sem regressão. Código só na sua máquina não está pronto. [A]
14. Observe o histórico de commits de cada dev: produtividade baixa no início e pico perto da entrega indica estimativa ruim e atalhos. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Nunca viu projeto onde NoSQL fosse indispensável | Postgres resolvia | 2013 | Sim para a maioria [C] |
| SQL manual só para ~1% dos maiores sites | Com métricas de produção | 2013 | Sim |
| Já demitiu quem "esqueceu de dar push" | Código refém | 2013 | Opinião forte |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| PostgreSQL (+PostGIS, HStore/JSONB) | Banco padrão | Quase sempre | — | Linux | Atual |
| MongoDB, CouchDB, Redis, Riak, Cassandra | NoSQL | Caso técnico justificado | "Vai que um dia precisa" | — | Redis atual; Riak morto [C] |
| ActiveRecord (`includes`, scopes) | ORM | Sempre em Rails | — | Rails | Atual |
| Brakeman | Segurança estática Rails | Sempre | — | Ruby | Atual |
| CodeClimate, Travis-CI | Qualidade, CI | — | Hoje RuboCop + GitHub Actions [C] | Web | Datados |
| Rails i18n | Textos traduzíveis | Sempre | — | Rails | Atual |

## Receitas e comandos
```ruby
Client.includes(:address).limit(10).each { |c| puts c.address.postcode }
class Subscription < ApplicationRecord
  scope :expired, -> { where(expired: true) }
end
Subscription.expired.destroy_all   # original também mostra destroy_all(expired: true), removido no Rails 5.1 [C]
```

## Como o Akita decidiria (heurísticas)
- Se a LLM pensar em MongoDB "porque é flexível", ele exigiria justificativa e proporia Postgres com JSONB. [A/D]
- Se a LLM entregar tarefa sem testes e sem deploy, não está pronta. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** praticamente tudo; continua sendo um ótimo checklist.
- **Concordo em parte:** medir devs por gráfico de commits pode ser enganoso (squash, pair programming, tarefas de pesquisa); use como sinal, não veredito. [C]

## Correções
| No original | Correto |
|---|---|
| `Subscription.destroy_all(expired: true)` | Sintaxe com condições removida no Rails 5.1; use `where(...).destroy_all` [C] |
| "ORM (Object Relational Model)" | Object-Relational Mapping [C] |

## Termos explicados para o PM
- **N+1:** buscar uma lista e depois fazer uma consulta extra para cada item (lento).
- **Índice:** "sumário" do banco que acelera buscas.
- **Réplica somente leitura:** cópia do banco para consultas pesadas, sem atrapalhar o principal.
- **CI:** servidor que roda os testes automaticamente.

## Ligações
- Tradução: Por que você não deve codificar em Português — https://akitaonrails.com/2008/07/31/tradu-o-por-que-voc-n-o-deve-codificar-em-portugu-s/
- Segurança em Rails — https://akitaonrails.com/2014/05/22/seguranca-em-rails/
- CodeClimate, Qualidade de Código e os Rubistas Sádicos — https://akitaonrails.com/2014/01/30/codeclimate-qualidade-de-codigo-e-os-rubistas-sadicos/
