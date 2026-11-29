# Estimativas São Promessas - Uma Metáfora Melhor

- **Fonte:** https://akitaonrails.com/2017/06/26/estimativas-sao-promessas-uma-metafora-melhor/
- **Data:** 26/06/2017 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · gestão de risco em projeto de software não mudou; é um dos textos mais úteis para um PM não programador.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Estimativa nunca é previsão, mas vira promessa cumprível se você travar tempo e custo, priorizar os 20% do escopo que importam, entregar toda semana num ambiente testável e usar a velocity como termômetro para ajustar o ritmo.

## Quando a LLM deve consultar este cartão
- O PM pergunta "quanto tempo/quanto custa?".
- Planejar entregas e definir o que é a versão 1.
- O PM vai contratar ou avaliar um programador/agência (ou avaliar o trabalho da própria LLM).
- Alguém propõe "escopo fechado".

## Regras práticas
1. Nunca prometa estimativa "correta"; dê uma faixa grosseira ("ballpark"): ~1 mês (menos de 2), ~3 meses (2 a 6), ~6 meses (4 a 9), mais de 6 meses. Não granule mais que isso. [A]
2. Só estima quem vai fazer ("skin in the game"); ninguém promete em nome de outro. [A]
3. Trave tempo e custo; nunca trave tempo, custo **e** escopo juntos. [A]
4. Triângulo de ferro: rápido e bom não é barato; rápido e barato não é bom; bom e barato não é rápido. Escolha. [A]
5. Escreva o "escopo" como stories num backlog e peça ao cliente/PM para priorizar; entregue cedo os 20% que importam e descubra o resto em iterações. [A]
6. Escopo é sempre incompleto: o nível máximo de detalhe é o próprio código. Diagramas e documentos são "rabisco de guardanapo". [A]
7. Depois de cada iteração, publique num ambiente de staging com URL que o não programador possa abrir e testar. Quem se recusa a isso deve ser dispensado. [A]
8. Aceite perder um período curto (ex.: 2 semanas) como custo de gestão de risco: se não gostar do resultado, troque de fornecedor cedo, em vez de perder o orçamento todo em 6 meses. [A]
9. Velocity é termômetro: alta demais = hora extra ou código ruim (dívida técnica); baixa demais = enrolação, backlog incompreensível, dívida sendo paga ou burnout. Mantenha estável. [A]
10. Evite entrega "Big Bang": exponha erros pequenos cedo e corrija com frequência (antifragilidade). [A]
11. Desconfie de quem promete preço fechado para escopo "completo": é um jogo de faz de conta. [A]
12. Frase honesta de estimativa: "pela minha experiência, a faixa é X meses, supondo Y e Z". [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Programar é fazer a planta, não assentar tijolo; o compilador assenta | Construção em software é trivial e automática | Atemporal | Sim |
| ~80% do escopo é quase inútil para o usuário | Pareto | Atemporal | Sim, como heurística |
| Ágil é gestão de risco, não rituais | Ferramentas ágeis não tornam ninguém ágil | Atemporal | Sim |
| Monte Carlo e Evidence Based Scheduling são termômetros, não estimativas | Medem o estado atual | 2017 | Sim (nuança o post de 2016) |
| PO é guardião do ROI | Escopo só engorda | Atemporal | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ambiente de staging | Testar entregas antes de produção | Toda iteração | — | Qualquer | Atual (hoje "preview deploys" por pull request são comuns) [C] |
| Evidence Based Scheduling (Joel Spolsky) | Termômetro de prazo | Acompanhar | Como promessa | — | Conceito vivo |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "quanto tempo para fazer meu app?", ele daria uma faixa (ex.: "uns 3 meses, entre 2 e 6, supondo X") e proporia travar prazo e orçamento, ajustando o escopo. [A]
- Se o PM quiser tudo, rápido e barato, ele mostraria o triângulo e pediria para escolher dois. [A]
- Se o PM não consegue ver o que está sendo feito, ele exigiria entrega semanal em URL testável. [A]
- Se a velocity disparar, ele suspeitaria de qualidade caindo, não de sucesso. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** quase tudo; é a postura certa para o PM.
- **Concordo em parte:** "demita" após 2 semanas. Para trabalho com a LLM, o equivalente é: se em 1 a 2 ciclos o resultado não aparece testável, mude a abordagem ou o escopo, não insista. [C]
- **Complemento:** o triângulo hoje costuma incluir qualidade e risco como eixos separados; a lógica é a mesma. [C]

## Termos explicados para o PM
- **Ballpark:** estimativa por ordem de grandeza.
- **Skin in the game:** ter algo a perder com o resultado.
- **Staging:** cópia do sistema, parecida com a de produção, onde você testa antes de liberar aos usuários.
- **Antifrágil (Taleb):** o que melhora quando exposto a choques e erros pequenos.
- **Cisne negro:** evento raro, imprevisível e de grande impacto.
- **ROI:** retorno sobre o investimento.

## Ligações
- A Economia do Desenvolvimento de Software (2017): https://akitaonrails.com/2017/06/22/a-economia-do-desenvolvimento-de-software/
- Saindo do Pivotal Tracker para o Fulcrum (2016): https://akitaonrails.com/2016/08/10/saindo-do-pivotal-tracker-para-o-fulcrum-bom-o-suficiente/
- Estimativas são Promessas. Promessas devem ser cumpridas (2013): http://www.akitaonrails.com/2013/08/23/off-topic-estimativas-sao-promessas-promessas-devem-ser-cumpridas
- Akitando #11 - Projetos: Aprendendo a Priorizar (2018): https://akitaonrails.com/2018/09/18/akitando-11-projetos-aprendendo-a-priorizar/
