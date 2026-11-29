# [Akitando] #51 - Esqueça Metodologias "Ágeis" | [Rated R]

- **Fonte:** https://akitaonrails.com/2019/06/18/akitando-51-esqueca-metodologias-ageis-rated-r/
- **Data:** 18/06/2019 · **Tipo:** transcrição Akitando #51
- **Situação em 2026:** Atemporal · crítica ao "Ágil" vendido como produto e defesa das práticas técnicas do XP; continua pertinente.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Ágil é adjetivo, não produto: é andar um passo de cada vez, avaliar, ajustar e repetir, como adultos responsáveis (accountable); metodologias, cerimônias, métricas e consultorias não tornam ninguém ágil, e as práticas que importam são as do XP (testes, entregas pequenas, integração contínua, design simples).

## Quando a LLM deve consultar este cartão
- O PM pergunta se deve "usar Scrum/Kanban/SAFe".
- Organizar o fluxo de trabalho entre PM e LLM.
- Medir progresso: o que importa e o que é numerologia.
- Decidir aceitar ou recusar um projeto mal definido.

## Regras práticas
1. Ser ágil = passo pequeno → avaliar resultado → ajustar → repetir (equivalente ao PDCA de Deming). [A]
2. Se for estudar uma única coisa de método, estude as práticas de Extreme Programming: TDD, entregas pequenas, integração contínua, design simples, propriedade coletiva do código (hoje, Git). [A]
3. Não confunda adotar cerimônias (Scrum) ou quadros (Kanban) com ser ágil. [A]
4. Não transponha técnicas de fábrica (Lean, Six Sigma, Kanban da Toyota) para software: software não tem limites físicos e a diferença entre profissionais é de ordens de grandeza. [A]
5. Desconfie de números que "provam" métodos: pergunte como foram coletados, com que controle e repetibilidade. [A]
6. Meça o que importa: o software de maior valor foi entregue? Qual o retorno e o custo total de manter? Throughput, lead time e WIP são secundários. [A]
7. Discuta se a requisição deveria existir antes de discutir o formato dela (story, ticket, ferramenta). [A]
8. Prometa só o que tem segurança de entregar; se não couber tudo, o cliente decide se metade basta ou se não começa. Não começar algo mal definido também é evitar desperdício. [A]
9. Gestão de projeto é gestão de risco: não existe risco zero; defina um ponto de corte, teste por pouco tempo e corte cedo se não funcionar. [A]
10. Autonomia = liberdade + responsabilidade pelas consequências (accountability). Não se esconda atrás do processo ("preenchi os tickets"). [A]
11. Líderes devem tomar decisões difíceis em vez de se esconder atrás de frameworks de longa implementação. [A]
12. Pedidos fora de escala ("um mensageiro tipo Messenger no MVP") devem ser confrontados com o custo real. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Consultorias e coaches ágeis são perda de tempo na maioria das vezes | Resultados somem quando vão embora | 2019 | Opinião forte; vale como alerta |
| SAFe, Lean Kanban são "bobagem" | Rótulos para vender | 2019 | Opinião |
| Monte Carlo em estimativa de software "não faz nenhum sentido" | Numerologia | 2019 | Ver tensão com o post de 2017, onde ele aceita Monte Carlo como "termômetro" |
| #NoEstimates é "estúpido" | Estimar é ingrato mas necessário | 2019 | Coerente com 2013/2016/2017 |
| Pedir "200 horas" significa que em 200 horas estará pela metade | Experiência | Atemporal | Heurística |
| Squads do Spotify não provam nada (viés de sobrevivência) | 1 em 100 startups sobreviveu | 2019 | Sim (ver Akitando #57) |
| Ele recusa projetos mal definidos | Mais dor de cabeça que valor | Pessoal | — |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Extreme Programming (XP) | Práticas técnicas | Sempre | — | — | Atemporal |
| Scrum | Cerimônias de gestão | Se ajudar o time, como ferramenta | Como sinônimo de agilidade | — | Comum |
| Kanban / Lean / SAFe / Six Sigma | Métodos de produção/gestão | Ideias gerais (evitar desperdício) | Métricas e rituais copiados de fábrica | — | Comuns |
| Jira | Tickets | Registro | Como substituto de conversa | SaaS | Atual |
| Wiki C2 (Ward Cunningham) | Leitura clássica | Estudo | — | Web | Arquivo histórico |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "qual metodologia usamos?", ele diria: entregas pequenas e testáveis, testes automatizados, CI e conversa direta; sem cerimônias. [A]
- Se o PM pedir algo enorme para o MVP, ele mostraria o custo e cortaria. [A]
- Se uma métrica de processo melhorar sem entregar valor, ele a ignoraria. [A]
- Se o projeto estiver mal definido, ele pediria ao PM para definir o que quer antes de começar. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** agilidade como ciclo curto e responsabilidade; XP como núcleo; valor acima de métricas.
- **Concordo em parte:** rejeição total de métricas de fluxo. Lead time e throughput medidos honestamente são úteis como "termômetro" — o próprio Akita usou essa metáfora em 2017. O erro é transformar em meta. [C]
- **Para PM + LLM:** o equivalente prático é: pedido claro → entrega pequena testável → PM avalia → ajuste. Sem tickets elaborados. [C]

## Correções
| No original | Correto |
|---|---|
| "Indivíduos e Iterações em vez de processos e ferramentas" | "Indivíduos e **interações** mais que processos e ferramentas" |
| "Ken Schwabber", "Jeff Sutterland", "James Greening" | Ken Schwaber, Jeff Sutherland, James Grenning |
| "Scrum foi inventado nos anos 80" | O termo vem de Takeuchi e Nonaka (1986); o Scrum como método foi apresentado por Schwaber e Sutherland em 1995 |

## Termos explicados para o PM
- **Manifesto Ágil (2001):** 4 valores e 12 princípios escritos por 17 desenvolvedores.
- **XP:** conjunto de práticas técnicas de programação (testes, pares, entregas pequenas).
- **Scrum / Kanban:** formas de organizar trabalho em ciclos (Scrum) ou fluxo contínuo (Kanban).
- **PDCA:** planejar, fazer, checar, agir.
- **Accountability:** responder pelos resultados das suas escolhas.
- **Lead time / throughput / WIP:** tempo do pedido à entrega / quantidade entregue por período / trabalho em andamento.

## Ligações
- Akitando #11 - Priorizar (2018): https://akitaonrails.com/2018/09/18/akitando-11-projetos-aprendendo-a-priorizar/
- Akitando #23 - The MM-M (2018): https://akitaonrails.com/2018/11/01/akitando-23-the-mm-m-o-melhor-livro-de-software/
- Akitando #57 - Desconstruindo o Modelo Spotify (2019): https://akitaonrails.com/2019/07/31/akitando-57-o-guia-definitivo-de-organizacoes-desconstruindo-o-modelo-spotify-rated-r/
- Estimativas São Promessas (2017): https://akitaonrails.com/2017/06/26/estimativas-sao-promessas-uma-metafora-melhor/
- Saindo do Pivotal Tracker para o Fulcrum (2016): https://akitaonrails.com/2016/08/10/saindo-do-pivotal-tracker-para-o-fulcrum-bom-o-suficiente/
