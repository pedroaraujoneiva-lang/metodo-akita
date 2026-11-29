# [Rails Summit 2009] Retrospectiva

- **Fonte:** https://akitaonrails.com/2009/10/17/rails-summit-2009-retrospectiva/
- **Data:** 17/10/2009 · **Tipo:** post (retrospectiva de evento + resumo da palestra "Além do Caos")
- **Situação em 2026:** Atemporal · o evento é histórico, mas a postura sobre agilidade ("entenda o porquê, não dogmatize") e sobre prática deliberada continua válida.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Agilidade funciona para quem pratica direito, mas virar dogma ("farás TDD") a mata; é preciso entender por que as práticas funcionam para adaptá-las, e maestria vem de prática longa, não de diploma ou cargo.

## Quando a LLM deve consultar este cartão
- O PM pergunta "devemos usar Scrum/TDD/pair programming?".
- Decidir se uma prática de processo ainda faz sentido no projeto ou virou ritual.
- Organizar um evento, lançamento ou entrega recorrente e aprender com a edição anterior.
- Discutir senioridade, formação e aprendizado.

## Regras práticas
1. Antes de adotar uma prática (TDD, pair programming, cerimônias), entenda por que ela funciona; o "porquê" vem antes do "como", porque sem os fundamentos não se sabe decidir nas bifurcações. [A]
2. Não aceite "para ele funcionou, então para mim vai funcionar"; anedota e folclore não são princípio. [A]
3. Processo ágil congelado deixa de funcionar; revise e adapte as práticas ao longo do projeto. [A]
4. Agilidade não é o fim da linha; é um passo evolutivo. Não discuta "sexo dos anjos" metodológico. [A]
5. Talento importa menos que prática: maestria leva da ordem de 10 mil horas (Gladwell, via Obie Fernandez); diploma, certificado ou cargo de sênior não bastam. [A, endossando]
6. Numa iniciativa recorrente, resolva primeiro os problemas principais da edição anterior (ele listou calor, espaço, tradução e resolveu um a um). [A prática · D regra]
7. Comece com antecedência tudo o que depende de terceiros lentos (vistos, locais, patrocínio); mesmo assim, conte com atrasos e tenha substitutos. [A]
8. Corte custos que não agregam (tirou tradução para espanhol: quem viaja ao Brasil para o evento sabe inglês) e gaste onde importa. [A]
9. O trabalho pesado fica nos bastidores; para o usuário perceber suavidade, alguém resolve problemas em tempo real (som, voos, vistos). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Agilidade funciona se praticada corretamente | Premissa da palestra | 2009 | Sim |
| Dogmatizar agilidade é sustentável só no curto prazo | Sem princípios não há como adaptar | 2009 | Sim; "agile" virou ritual em muitas empresas [C] |
| Ainda não há modelo unificado que explique por que funciona | Pesquisou física, psicologia, sociologia, biologia | 2009 | Honestidade intelectual [D] |
| 10 mil horas para maestria | Outliers, de Gladwell | 2009 | Em parte: a pesquisa original (Ericsson) diz que a qualidade da prática importa mais que o número [C] |
| Keynotes devem ser motivacionais, o resto técnico e variado | Crítica de 2008 a excesso de palestras sobre testes | 2009 | Opinião de curadoria |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Devise | Autenticação em Rails (apresentado na desconferência) | Apps Rails com login | Apps simples: Rails 8 tem gerador de autenticação próprio [C] | Qualquer | Ativo [C] |
| Rails 3, Ruby 1.9, MacRuby, CouchDB, PubSubHubbub, RSpec, Cucumber | Temas das palestras | — | — | — | Rails/Ruby evoluíram muito; MacRuby e PubSubHubbub (hoje WebSub) são nicho/mortos [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "vamos fazer Scrum completo", ele perguntaria qual problema cada prática resolve neste time e adotaria só o que tiver razão clara. [D]
- Se o PM quiser contratar "um sênior com certificado", ele olharia para a prática acumulada e o que a pessoa já construiu. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** entender os princípios antes de copiar rituais é o melhor antídoto ao "agile de fachada".
- **Concordo em parte:** a regra das 10 mil horas é simplificação popular; o que conta é prática deliberada com feedback. [C]
- **Discordo / alternativa:** nada relevante.

## Termos explicados para o PM
- **Metodologias ágeis:** formas de desenvolver software em ciclos curtos, com entregas frequentes e ajuste contínuo.
- **Pair programming:** duas pessoas programando juntas no mesmo código.
- **Desconferência:** sessão aberta onde qualquer participante pode apresentar algo curto.

## Ligações
- Rails Summit: Sucesso = Comunidade (2008): https://akitaonrails.com/2008/10/20/rails-summit-sucesso-comunidade/
- [Rails Summit 2010] Iniciando o Planejamento: https://akitaonrails.com/2009/10/27/rails-summit-2010-iniciando-o-planejamento/
