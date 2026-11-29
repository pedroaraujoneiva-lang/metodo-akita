# Por que coisas como TypeSafe IA não me interessam

- **Fonte:** https://akitaonrails.com/2026/09/16/por-que-coisas-como-typesafe-ia-nao-me-interessam/
- **Data:** 16/09/2026 · **Tipo:** ensaio (método de avaliação de ferramenta + análise técnica)
- **Situação em 2026:** Atual · regra de adoção de ferramentas e a distinção classificador vs LLM de chat são válidas; o caso TypeSafe é de set/2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Não adote ferramenta intermediária até doer não ter; investigue alegações com fonte primária (não com o eco das IAs); para decisão fechada e repetida, use classificador ou saída estruturada em vez de LLM de chat gerando texto livre; e não construa estratégia em cima de "economizar token".

## Quando a LLM deve consultar este cartão
- PM sugere uma ferramenta/SaaS de IA nova, pacote de skills ou camada de orquestração.
- Projetar funcionalidade que classifica/decide entre categorias fixas em volume (triagem, moderação, roteamento).
- PM quer otimizar custo de tokens.
- Pesquisar e verificar alegações (de empresas, de pessoas, das próprias IAs).

## Regras práticas
1. Use o harness que você gosta direto; não adicione orquestrador, camada intermediária ou pacote de skills de terceiros até sentir na pele que precisa. Construa suas próprias skills para seu caso. [A]
2. Várias pessoas recomendando a mesma coisa do nada, com o mesmo tom: desconfie (bot ou eco). Desconfiança é ponto de partida para investigar, não conclusão. [A]
3. Ao pesquisar com IAs, não ponha sua conclusão no prompt; se puser, a concordância delas é eco. Depois, cheque cada afirmação em fonte primária (paper, post original, teste independente) e confira datas. [A]
4. "Credencial real não é credencial honesta": confira data de publicação e autoria antes de aceitar currículo; confira se o nome de um método tem paper ou só colide com pesquisa alheia. [A]
5. "Zero alucinação" por garantia de schema elimina só a alucinação de formato; o erro de julgamento (categoria errada com confiança alta) continua. [A]
6. Para decisão fechada e repetida, não peça a um LLM de chat para escrever e depois extraia o rótulo: use saída estruturada/decodificação restrita no LLM que já usa, classificação zero-shot, ou classificador supervisionado/regra, conforme volume e precisão. Calibre as probabilidades. [A]
7. Decomponha a decisão em várias perguntas de tipo fixo e deixe o código combinar (no teste de phishing, 5 sinais combinados deram 95% vs 62,6% do veredito único). [A]
8. "Classificador" não é automaticamente mais preciso que o LLM que substitui; meça no seu caso. [A]
9. Não baseie estratégia em preço/consumo de tokens: muda a cada versão de modelo por decisão do fornecedor. Meça se o resultado vale o gasto. [A]
10. Esteja disposto a errar em público e corrigir. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| TypeSafe/Jev: produto pequeno com discurso grande | currículo inflado (não inventou RLHF), "0%" por definição, gabarito = média de outros LLMs, teste da Every pegou 6/7 vs 7/7 do Fable, nome RLCD colide com paper de 2023 | set/2026 | Conferir |
| A ideia do produto é legítima | decisão fechada barata em volume é problema real | — | Sim |
| Prefere gastar token "no talo" | resultado importa, não o gasto; otimizar arrisca qualidade | — | Opinião |
| Ao trocar Sol por Astra a cota secou mais rápido | modelos novos consomem diferente | set/2026 | Observação |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| TypeSafe Jev (Choice, Score, Noul) | Classificador hospedado | Decisão fechada em volume, se medir bem | Sem paper/benchmark próprio; dados sensíveis | API fechada | Conferir |
| Saída estruturada (OpenAI etc.) | Garantir schema | Sempre que precisar de JSON/rótulo | — | APIs de LLM | Atual |
| Zero-shot classification (Hugging Face) | Categorias variáveis | Sem dados de treino | — | — | Atual |
| Calibração (scikit-learn) | Probabilidades confiáveis | Classificadores | — | Python | Atual |
| Laya + Arbiter | Alternativa aberta e local ao Jev | Rodar local | — | — | Conferir |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser instalar uma camada/plugin novo "porque todo mundo usa", ele perguntaria qual dor real isso resolve hoje. [A]
- Se a funcionalidade é classificar tickets/e-mails em categorias fixas, ele usaria saída estruturada ou classificador, com sinais decompostos, e mediria. [A]
- Se o PM pedir para reduzir custo de token, ele priorizaria qualidade do resultado. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** regra de adoção, método de checagem, classificador vs chat, decomposição em sinais.
- **Concordo em parte:** "gastar token no talo" é viável com assinatura dele; num produto em produção com volume, custo por chamada importa e deve ser medido (ele mesmo diz isso em outros cartões sobre API). [C]
- **Discordo / alternativa:** nada.

## Termos explicados para o PM
- **Classificador:** programa que põe uma entrada numa categoria de uma lista.
- **Saída estruturada:** forçar o modelo a responder num formato fixo (ex.: JSON com campos).
- **Zero-shot:** classificar sem exemplos de treino, só com os nomes das categorias.
- **Calibração:** ajustar a "confiança" para que 90% signifique acertar 90% das vezes.
- **Fonte primária:** o documento original, não alguém comentando sobre ele.

## Ligações
- Cartões 2026-08-18 (hot take), 2026-10-03 e 2026-10-10 (Jev em detalhe).
