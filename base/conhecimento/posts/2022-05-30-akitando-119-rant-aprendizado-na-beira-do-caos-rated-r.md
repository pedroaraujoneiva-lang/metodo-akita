# [Akitando] #119 - Rant: Aprendizado na Beira do Caos | Rated R

- **Fonte:** https://akitaonrails.com/2022/05/30/akitando-119-rant-aprendizado-na-beira-do-caos-rated-r/ · vídeo https://www.youtube.com/watch?v=am-FQ86mKV0
- **Data:** 30/05/2022 · **Tipo:** transcrição Akitando #119 (ensaio/rant)
- **Situação em 2026:** Atemporal · é a base do modelo mental do Akita sobre aprendizado, gestão e projetos (ciclos curtos de tentativa e erro); não depende de tecnologia.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Não existe receita de sucesso para nada longo e complexo; o único método para problemas desconhecidos é tentativa e erro sistemática em ciclos curtos (PDCA, DMAIC, Kaizen, sprint, MVP, método científico), alternando ordem e um pouco de caos controlado: a "beira do caos".

## Quando a LLM deve consultar este cartão
- Planejar um projeto longo ou com muita incerteza ("faz um sistema completo").
- Definir escopo × prazo × custo de uma entrega.
- Decidir entre planejar tudo antes ou prototipar.
- Responder ao PM "qual o melhor jeito de aprender X / gerenciar Y".
- Decidir se compra plano anual ou mensal de curso/ferramenta.
- Depurar a causa raiz de um problema recorrente (5 porquês).

## Regras práticas
1. Quando o objetivo é longo ou complexo, não confie num plano detalhado: planeje só uma semana ou um mês à frente, execute, pare, meça, ajuste. Quanto maior o prazo, mais variáveis imprevisíveis quebram o plano. [A]
2. Quando houver um problema, faça uma contramedida rápida (band-aid) e depois uma de longo prazo na raiz; use os 5 porquês para achar a raiz e teste a hipótese num período curto. [A]
3. Em todo ciclo, garanta que o mesmo erro não se repete (o "controle" do DMAIC). Em software, isso é teste automatizado. [A]
4. Ataque um problema por vez, o elo mais fraco primeiro (Teoria das Restrições); resolvido, outro elo vira o mais fraco. [A]
5. Em projeto, fixe primeiro custo e prazo e encaixe só o escopo que couber. Nunca fixe o escopo inteiro e tente espremer prazo e custo. [A]
6. Comece pelo MVP: a funcionalidade mais importante, simplificada, que poucas pessoas fazem em pouco tempo (ex.: 2 pessoas, 2 meses, não 10 pessoas, 2 anos). Se falhar, perdeu pouco. [A]
7. Na dúvida técnica, faça um protótipo que você vai jogar fora. Só depois de uma versão mínima confortável, comprometa-se com o código e adicione testes unitários; então refatore e pague dívida técnica em ciclos. [A]
8. Para pagamentos recorrentes (curso, serviço), pague o menor período possível e teste; quem só vende o pacote inteiro adiantado é sinal de alerta. [A] Para ferramentas de software, isso vira: comece no plano mensal/grátis até provar valor. [D]
9. "Não temos tempo" para testes é um ciclo vicioso (sem testes → bugs → sem tempo → sem testes). Priorize testes justamente para sair dele. [A]
10. Gerenciar risco não é zerar risco; é aceitar riscos pequenos e prudentes (como pagar seguro). Economia porca não é evitar desperdício. [A]
11. Para aprender, teste-se de verdade: faça programas do zero, fora dos exercícios, e jogue fora (ex.: reimplementar o `cowsay` em várias linguagens). [A]
12. Busque fontes originais e de outras áreas (Deming, Goldratt, Toyota, Christensen) em vez de posts de LinkedIn e gurus; muita "novidade" de gestão é coisa antiga renomeada. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Não existe receita de sucesso | Sistemas longos e complexos são caóticos, como o clima | 2022 | Sim |
| PDCA, DMAIC, Kaizen, sprint, MVP e método científico são o mesmo ciclo | Todos resolvem problema desconhecido por hipótese → teste → ajuste | 2022 | Sim |
| Equilíbrio é dinâmico ("balançar" entre ordem e caos), não estático | Metáfora da beira do caos (física/biologia) | 2022, hipótese dele | Como metáfora, sim [D] |
| Lean e Six Sigma não falharam; as gerações seguintes pararam de evoluir | Toyota e Motorola perderam espaço | 2022 | Opinião razoável |
| Sistemas centralizados sempre deterioram; descentralização e competição evoluem | Analogia com ecossistemas | 2022 | Opinião política/filosófica dele; trate como opinião [D] |
| Comprar curso de 10 meses adiantado é estupidez | Não dá para prever se vai gostar | 2022 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| cowsay | Programa inútil de exemplo (vaca em ASCII) | Exercício de iniciante: reimplementar em outra linguagem | — | Linux (`pacman -S cowsay`, `apt install cowsay`); macOS via Homebrew [C] | Atual |
| Scrum / sprints | Ciclo curto de ordem + revisão | Equipes de produto | Como ritual sem medir nada [D] | — | Atual |

## Receitas e comandos
- 5 porquês: pergunte "por quê?" em cadeia até chegar a algo acionável; defina contramedida curta, teste por um período, meça, e então defina contramedida longa ou nova hipótese. [A]
- PDCA: Planejar, Fazer, Checar, Agir. DMAIC: Definir, Medir, Analisar, Melhorar, Controlar. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "um sistema completo com tudo isso", ele cortaria para a funcionalidade mais importante num prazo curto e fixo, e revisaria no fim. [A]
- Se o PM perguntar "quanto tempo vai levar o projeto todo?", ele recusaria a estimativa longa e proporia ciclos curtos com escopo ajustável. [D]
- Se o PM pedir para planejar a arquitetura de anos à frente, ele diria que é desperdício; planeje o próximo passo. [A]
- Se um bug voltar, ele exigiria um teste que impeça a repetição. [A]
- Se o PM estiver com medo de errar numa decisão, ele proporia um experimento barato e controlado. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** ciclos curtos, MVP, protótipo descartável, fixar prazo e custo e variar escopo. Com LLMs gerando código barato, "escreva e jogue fora" ficou ainda mais viável. [C]
- **Concordo em parte:** "todo sistema centralizado deteriora". É uma extrapolação filosófica, não um resultado técnico; não deve guiar decisão de arquitetura sozinha.
- **Concordo em parte:** as metáforas de física (beira do caos, entropia) são ilustrativas; o próprio Akita avisa que não é especialista.
- **Discordo / alternativa:** o tom ("você é medíocre se não joga código fora") é retórico; para o PM, a regra útil é só "prototipe barato antes de se comprometer".

## Correções
| No original | Correto |
|---|---|
| PDCA = "Planejar, Definir, Checar e Agir" | Plan, Do, Check, Act: Planejar, Fazer, Checar, Agir (ele mesmo diz "Fazer" em outro trecho) |
| Six Sigma = 99,9997% | 3,4 defeitos por milhão = 99,99966% |
| Jack Welsh | Jack Welch |
| "rede neutral" | rede neural |

## Termos explicados para o PM
- **MVP (produto mínimo viável):** a menor versão do produto que já entrega valor e permite aprender.
- **PDCA / Kaizen:** ciclo de melhoria contínua: planeja, faz, mede, ajusta, repete.
- **Teoria das Restrições:** uma corrente é tão forte quanto o elo mais fraco; conserte esse primeiro.
- **Dívida técnica:** atalhos no código que cobram "juros" depois, em forma de bugs e lentidão para mudar.
- **Beira do caos:** metáfora para alternar períodos de rotina com pequenas mudanças experimentais.

## Ligações
- [Akitando] #120 - Discutindo Gestão: https://akitaonrails.com/2022/06/13/akitando-120-discutindo-gestao/
- [Akitando] #130 - Rant: Projetos, TESTES e Estimativa: https://akitaonrails.com/2022/10/25/akitando-130-rant-projetos-testes-e-estimativa-rated-r/
