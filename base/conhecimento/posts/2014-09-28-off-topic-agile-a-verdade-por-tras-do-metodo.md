# [Off-Topic] Agile: a Verdade por trás do Método

- **Fonte:** https://akitaonrails.com/2014/09/28/off-topic-agile-a-verdade-por-tras-do-metodo/
- **Data:** 28/09/2014 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · "práticas ágeis são mecanismos de exposição de problemas e gestão de risco" e "exigem um bom time" seguem verdadeiros. A conclusão "consertar time rápido exige trocar membros" é a posição mais dura dele.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Ágil não salva time ruim: suas práticas existem para expor problemas cedo e reduzir risco, e quando os problemas expostos são de comportamento, é preciso agir sobre as pessoas.

## Quando a LLM deve consultar este cartão
- A empresa quer contratar consultoria para "implantar ágil".
- Entender para que servem as práticas (CI, testes, propriedade coletiva).
- Problemas expostos pelo processo que ninguém quer tratar.

## Regras práticas
1. Use as práticas pelo que fazem, com ou sem rótulos (Scrum, Kanban): propriedade coletiva do código, integração contínua, testes, refatoração, YAGNI, escopo por histórias. [A]
2. Entenda o ágil como mecanismo de exposição de problemas e gestão de risco: ache obstáculos quando surgem e trate na hora. [A]
3. Não contrate terceiros para "implantar metodologia"; se precisar, avalie quanta prática real (código, dia a dia) o candidato tem. [A]
4. Bom time = gente comprometida com a prática, júnior ou sênior; não é só "sêniores" nem "ninjas" palestrantes. [A]
5. Mudar práticas dá sensação temporária de melhora; não confunda com melhora real. [A]
6. Se o processo expõe problemas de comportamento e ninguém age, não há agilidade. [A]
7. Observe o open source: expõe e mata projetos ruins rápido; é altamente meritocrático. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Waterfall vs Agile" é bullshit; o problema é consultoria que prostituiu o ágil | Práticas já existiam antes de 2001 | 2014 | Sim |
| Open source é "a forma capitalista mais eficiente de manter commodities" | Interesses de marketing | 2014 | Visão provocativa, parcialmente verdadeira [C] |
| Se você não demite ninguém após implantar ágil, está fazendo errado | Problemas são de comportamento | 2014 | Exagero; muitas vezes mudar papéis e expectativas resolve [C] |
| Na empresa dele não se usam buzzwords; práticas são usadas quando necessárias | — | 2014 | — |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| GitHub | Propriedade coletiva do código | Sempre | — | Web | Atual |
| Jenkins, Travis, Semaphore | CI | — | Hoje GitHub Actions comum [C] | — | Variados |
| RSpec, Jasmine, Capybara | Testes | — | Jasmine perdeu espaço (Jest/Vitest) [C] | — | — |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "como saber se o processo funciona?", ele olharia se os problemas aparecem cedo e se são resolvidos, não se as cerimônias acontecem. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** ágil como exposição de risco.
- **Concordo em parte:** "trocar todos" como regra contradiz o próprio Akita em outros posts (ambiente molda as pessoas); comece corrigindo o ambiente e dando feedback claro. [C]

## Termos explicados para o PM
- **Propriedade coletiva do código:** qualquer membro pode e deve melhorar qualquer parte.
- **Gestão de risco:** identificar cedo o que pode dar errado e agir antes.
- **YAGNI:** não construa o que ainda não é necessário.

## Ligações
- [Off-Topic] Lean está Morto, longa vida à Eficiência — https://akitaonrails.com/2014/03/27/off-topic-lean-esta-morto-longa-vida-a-eficiencia/
- [Off-Topic] Net Negative Producing Programmer — https://akitaonrails.com/2009/03/30/off-topic-net-negative-producing-programmer/
