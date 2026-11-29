# Implementação em Ruby on Rails de um sistema de Ranking/Popularidade (do jeito certo)

- **Fonte:** https://akitaonrails.com/2016/10/31/implementacao-ruby-on-rails-sistema-ranking-popularidade-correto/
- **Data:** 31/10/2016 · **Tipo:** tutorial
- **Situação em 2026:** Atemporal · o limite inferior de Wilson (1927) continua sendo o jeito certo de ordenar por votos positivos/negativos; só a SQL do post precisa de um ajuste de tipo.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Não ordene por "positivos − negativos" nem pela média simples: use o limite inferior do intervalo de confiança de Wilson, que equilibra a proporção de votos positivos com a incerteza de poucos votos, e guarde o resultado num campo indexado atualizado por job.

## Quando a LLM deve consultar este cartão
- O PM pede "ordenar por mais populares", "mais bem avaliados", "melhores comentários".
- Sistemas com curtir/descurtir (produtos, posts, comentários, fornecedores).
- Rankings que precisam ser rápidos em listas grandes.

## Regras práticas
1. Não use `positivos − negativos`: 5.500/4.500 (55%) passaria à frente de 600/400 (60%). [A, citando Evan Miller]
2. Não use média simples `positivos / total`: 2/0 passaria à frente de 100/1. [A, citando Evan Miller]
3. Use o limite inferior do intervalo de Wilson (95%) para votos binários: "com 95% de confiança, a fração real de positivos é pelo menos X". [A]
4. Não recalcule o score a cada consulta: grave `ci_lower_bound` como coluna float indexada e atualize por job assíncrono periódico (ex.: a cada 5 min). [A]
5. Ordenar por contagem de visitas ou média simples é "simplesmente errado"; serviços sérios usam algoritmos melhores (o Facebook evoluiu do EdgeRank para ~100 mil fatores). [A]
6. Para escalas de 5 estrelas, Wilson binário não serve diretamente; use média bayesiana ou a adaptação de Evan Miller para notas. [C]
7. Para "em alta agora", acrescente decaimento temporal (o post cita afinidade, peso e decaimento do EdgeRank). [A menção · D regra]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| O erro de ranking ingênuo "se repete o tempo todo" | Até em post sobre window functions | 2016 | Sim |
| "ESTE é o jeito correto" para ranking simples | Wilson resolve proporção + incerteza | 2016 | Sim |
| Score deve ser coluna indexada, atualizada por job | Evitar contas a cada query | 2016 | Sim (ou coluna gerada/trigger) [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| PostgreSQL (`find_by_sql`) | Calcular o score na query | Protótipo | Listas grandes sem índice | PostgreSQL | Atual |
| ActiveJob | Recalcular score periodicamente | Produção | — | Rails | Atual |
| Window function `ntile` | Dividir em faixas | Percentis | Não resolve o problema de ranking | PostgreSQL | Atual |
| Coluna gerada / trigger | Score sempre atualizado | Alternativa ao job | Fórmulas muito caras | PostgreSQL 12+ | Atual [C] |

## Receitas e comandos
Fórmula com z = 1,96 (95%):
```sql
SELECT id, title,
  ((positive + 1.9208) / (positive + negative) -
   1.96 * SQRT((positive::float * negative) / (positive + negative) + 0.9604) /
   (positive + negative)) / (1 + 3.8416 / (positive + negative)) AS ci_lower_bound
FROM posts
WHERE positive + negative > 0
ORDER BY ci_lower_bound DESC;
```
(O `::float` foi acrescentado [C]; ver Correções.)

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "mostrar os produtos mais curtidos primeiro", ele usaria Wilson e não contagem nem média. [A]
- Se a lista for grande, ele salvaria o score numa coluna indexada e recalcularia em background. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** Wilson para votos binários; pré-computar o score.
- **Concordo em parte:** o job a cada 5 min deixa o ranking levemente atrasado; para poucos votos por minuto, recalcular só o item votado (no próprio update) é mais simples e sempre correto. [C]
- **Discordo / alternativa:** nada a discordar na tese; para notas 1–5 use média bayesiana ("nota ajustada pelo número de avaliações"). [C]

## Correções
| No original | Correto |
|---|---|
| `SQRT((positive * negative) / (positive + negative) + 0.9604)` com colunas inteiras | No PostgreSQL, inteiro ÷ inteiro trunca; converta para float (`positive::float * negative`) para o resultado ficar certo [C] |
| Link da documentação do PostgreSQL 8.4 | Versão antiga; use a doc atual [C] |

## Termos explicados para o PM
- **Intervalo de confiança:** faixa onde o valor verdadeiro provavelmente está; com poucos votos a faixa é larga.
- **Limite inferior de Wilson:** a estimativa "pessimista" da porcentagem de aprovação; poucos votos puxam a nota para baixo até haver evidência.
- **Coluna indexada:** campo com índice no banco, que deixa ordenar e buscar rápido.

## Ligações
- Partidas, Rankings, A Rede Social, League of Legends e Ruby?: https://akitaonrails.com/2016/11/01/partidas-rankings-rede-social-league-of-legends-ruby/
- [Off-Topic] Carreira em Programação - Codificar não é Programar (estatística no dia a dia): https://akitaonrails.com/2014/05/02/off-topic-carreira-em-programacao-codificar-nao-e-programar/
