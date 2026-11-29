# A Comunidade Ruby e a Reputação

- **Fonte:** https://akitaonrails.com/2016/08/19/a-comunidade-ruby-e-a-reputacao/
- **Data:** 19/08/2016 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · a defesa do framework full stack opinativo (convenção sobre configuração) e do "faça funcionar, depois certo, depois rápido" continua sendo a base do Rails 8 ("one person framework").
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Pedir um Rails feito de microbibliotecas explícitas e configuráveis seria "Ruby off the Rails": o valor do Rails está justamente em ser um full stack opinativo e coerente que tira decisões do caminho para focar no negócio, ótimo para iniciantes e para os 80% de desenvolvedores; quem quer alternativas deve construir e divulgar, não só reclamar.

## Quando a LLM deve consultar este cartão
- **Framework opinativo × montar a própria stack** de bibliotecas pequenas.
- PM pergunta por que não usar "a combinação perfeita de microbibliotecas".
- Otimização prematura.

## Regras práticas
1. Prefira um framework coerente e opinativo, com decisões básicas já tomadas, a montar uma stack sob medida de bibliotecas pequenas (custo alto de configuração; ver o ecossistema JS de `package.json`). [A]
2. Faça funcionar, depois do jeito certo, por fim rápido; otimização prematura é a raiz de todo mal. [A]
3. Não precisa que outra tecnologia perca para a sua ganhar: integre o que outros fazem bem (Solr, Elasticsearch, Hadoop em Java). [A]
4. Para provar um ponto técnico, entregue: lance, use, evangelize, um release de cada vez; criticar é fácil. [A]
5. Lembre como é ser iniciante: muitas escolhas arquiteturais logo de início atrapalham. [A]
6. Discussões de micro-desempenho ou "menos dependências" costumam ser irrelevantes para o negócio. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Rails foi feito para quem fugiu da complexidade do J2EE | Convenção sobre configuração | 2016 | Sim |
| 80% dos devs se beneficiam de abordagem estilo Rails | Experiência | 2016 | Sim [C] |
| Rails fez pelo Ruby o que a Apple fez pelo Unix e a Canonical pelo Linux | Empacotou para as massas | 2016 | Analogia |
| Alternativas (Trailblazer, Hanami, dry-rb) são boas mas precisam de quem as divulgue | Tração depende de evangelismo | 2016 | Seguem nicho [C] |
| "Para Rails vencer, Java não precisa perder" | Pragmatismo (Jobs + Gates em 1997) | 2006–2016 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby on Rails | Full stack opinativo | Maioria dos apps web | — | Linux/macOS | Ativo |
| Hanami, Trailblazer, dry-rb | Alternativas mais explícitas | Times avançados que querem isso | Iniciantes | Ruby | Nicho [C] |
| J2EE 1.x | Exemplo de excesso de configuração | — | — | JVM | Histórico |
| Solr, Elasticsearch, Hadoop | Ferramentas Java integradas a apps Ruby | Busca, big data | — | JVM | Ativos (Solr/ES) [C] |

## Como o Akita decidiria (heurísticas)
- PM quer "a stack mais moderna e enxuta" montada peça a peça: comece com o framework completo; troque peças só quando um problema real exigir. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** convenção sobre configuração para a maioria; entregar em vez de reclamar.
- **Concordo em parte:** as críticas de quem pedia mais explicitação também ajudaram o Rails a melhorar (ex.: Zeitwerk, APIs mais limpas). [C]
- **Discordo / alternativa:** chamar críticos de "reclamões" é tom de debate, não argumento técnico; a LLM deve separar as duas coisas.

## Correções
| No original | Correto |
|---|---|
| Palestra de Jobs com Gates "Macworld 1998" | Foi na Macworld de agosto de 1997 [C] |

## Termos explicados para o PM
- **Opinativo (opinionated):** framework que já escolheu o "jeito certo" por você.
- **Fine-grained × coarse-grained:** muitas peças pequenas × poucas peças grandes e integradas.
- **Convenção sobre configuração:** seguir nomes e estruturas padrão dispensa configurar tudo.

## Ligações
- "Rails Venceu: O Elefante na Sala" (2016), "_Why, Dramas do Ruby e Dinamitando Courtlandt" (2012), mesmo lote.
