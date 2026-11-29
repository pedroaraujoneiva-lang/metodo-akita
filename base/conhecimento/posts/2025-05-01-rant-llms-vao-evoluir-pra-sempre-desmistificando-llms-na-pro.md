# Rant - LLMs vão evoluir pra sempre? Desmistificando LLMs na programação

- **Fonte:** https://akitaonrails.com/2025/05/01/rant-llms-vao-evoluir-pra-sempre-desmistificando-llms-na-programacao/
- **Data:** 01/05/2025 · **Tipo:** ensaio (rant)
- **Situação em 2026:** Histórico · é o auge da fase cética dele (maio/2025). Parte segue válida (benchmarks enganam, não aceitar a primeira resposta, revisão humana obrigatória, contexto demais atrapalha), mas o veredito "agentes no automático só pioram o repositório" e "estamos no topo da curva" foi revisto por ele a partir de jan/2026, quando passou a construir produtos inteiros com agentes.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Rankings medem só o benchmark, a evolução dos LLMs é curva em S com retornos decrescentes, e vibe coding sem programador não funciona: os modelos ajudam muito, mas erram, repetem erros, apagam código e precisam de alguém que rejeite o lixo.

## Quando a LLM deve consultar este cartão
- O PM acredita que "a IA faz tudo sozinha" ou cita um ranking.
- Planejar como o agente deve trabalhar para não degradar o repositório.
- Entender os modos de falha típicos de um LLM programando (lista abaixo).
- Comparar a opinião de maio/2025 com a de 2026.

## Regras práticas
1. Leia ranking como "melhor *neste* benchmark", não "melhor em tudo". [A]
2. Repita o mesmo teste várias vezes antes de concluir que um modelo é melhor; numa rodada o Gemini foi bem, na seguinte (mesmo prompt) quebrou o código, na terceira foi razoável. [A]
3. Não aceite a primeira resposta do modelo; ela pode estar obviamente errada e virar lixo no repositório. [A]
4. Dê ao modelo o mínimo de arquivos necessário; mais contexto deixa mais confuso. Restrinja a refatorações locais; para renomear algo usado em centenas de arquivos, use a ferramenta de refatoração da IDE. [A]
5. Se depois de ~6 rodadas de "rodar, mandar stack trace, corrigir" o erro persiste, o contexto encheu e o modelo começou a esquecer; pare e recomece com contexto limpo (ou corrija à mão). [A fato · D conduta]
6. Cuidado com stack traces enormes (ex.: recursão infinita com 12 mil tokens): estouram o contexto; corte antes de colar. [A fato · D conduta]
7. Deixe "thinking/reasoning" desligado por padrão e ligue só em casos especiais; pensar demais enche o contexto, gasta créditos e entra em laço. [A]
8. Sempre trabalhe com Git e revise: o agente apaga trechos e sobrescreve com bobagem; `git checkout`/`git reset --hard` salvam. [A]
9. Nunca peça coisas amplas no automático ("corrija todos os bugs do diretório"): vai gerar mais bugs e sumir com arquivos. [A]
10. Muitas vezes aproveite só um trecho da sugestão e descarte o resto. [A]
11. Para não ser substituído: aprenda fundamentos (cálculo, álgebra linear, estatística). [A]

## Modos de falha que ele observou (maio/2025)
- Precisa de muita instrução para gerar código que funciona.
- Age como estagiário "na minha máquina funciona": copia e cola, gera código inútil, não reverifica.
- Repete erros já corrigidos; perde o foco mesmo com stack trace.
- Mexe em partes não pedidas e quebra mais do que conserta.
- Testes unitários nunca funcionam de primeira; coloca mocks desnecessários e depois não consegue consertá-los.
- Com temperatura um pouco maior, "alucina" (caracteres chineses no código).
- Contexto maior (8k a 1M) não melhorou a qualidade.

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Evolução é curva em S, perto do topo | Quantização já em 1 bit, mais parâmetros dá pouco, mais contexto e mais "thinking" pioram | Mai/2025 | Contestado pelos fatos de 2025-2026 e pela própria mudança de tom dele; tese de retornos decrescentes por parâmetro ainda é defensável [C] |
| Vibe coding é "enorme bobagem" | Ninguém sem saber programar faz mais que software simples e bugado | Mai/2025 | Ele mantém em 2026 a parte "sem saber programar"; muda quanto ao que um programador com agente consegue [D] |
| IA vai substituir programadores de baixo valor agregado; "justiça poética" | Programador sempre substituiu trabalho dos outros | Mai/2025 | Ele repete em 2026 |
| MCP/agentes no automático pioram o repositório | Experiência com Aider | Mai/2025 | Revisto: em 2026 ele roda agentes por horas, com testes e revisão (ver vibe code 2026) [D] |
| Usa LLM em toda pesquisa e código há 2 anos | — | 2025 | Sim |
| "30% do código da Microsoft/Google vem de IA" não significa fim dos programadores | Estatística mal lida | 2025 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| o4-mini-high, Sonnet 3.7, Gemini 2.5, Qwen3, DeepSeek-R1 | Modelos testados | — | — | — | Superados |
| Aider | Agente usado nos testes | — | — | — | Trocado por outros em 2026 |
| IntelliJ (refatoração) | Renomear em muitos arquivos | Refatoração global | — | — | Atual |
| Git | Desfazer estrago do agente | Sempre | — | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM disser "o modelo X é o melhor segundo o ranking", ele pediria um teste no código real, repetido. [A]
- Se o agente entrar em laço de erro, ele interromperia, limparia o contexto e reduziria o pedido. [D]
- Se o PM quiser "deixar o agente corrigindo tudo sozinho", ele recusaria sem supervisão. [A, posição de 2025]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** leitura de benchmarks, repetição de testes, não aceitar a primeira resposta, Git como rede de segurança, contexto mínimo e focado.
- **Concordo em parte:** "thinking desligado por padrão" fazia sentido em 2025; em 2026 modelos de raciocínio com orçamento controlado costumam valer para planejamento.
- **Discordo / alternativa:** "topo da curva" e "agentes no automático sempre pioram". Em 2026 o próprio Akita mostra agentes rodando com testes automatizados como verificação e entregando apps; a diferença é o processo (testes, CI, revisão), não só o modelo.

## Correções
| No original | Correto |
|---|---|
| "2022 foi um marco com o ChatGPT original, principalmente GPT 2" | O ChatGPT (nov/2022) usava GPT-3.5; o GPT-2 é de 2019 |
| Softmax e ReLU como "fatores aleatórios no treinamento" | São funções determinísticas; a aleatoriedade vem da inicialização, dropout, ordem dos dados e do sampling |
| Sliding window "como SDPA ou Flash" | SDPA/FlashAttention são implementações eficientes de atenção; não são sliding window por definição |

## Termos explicados para o PM
- **Curva em S:** crescimento lento, depois rápido, depois estabiliza.
- **Retornos decrescentes:** cada melhoria custa mais e rende menos.
- **Outlier:** resultado fora do padrão, muitas vezes descartado em estatística.
- **Vibe coding:** pedir código à IA por linguagem natural, aceitando o resultado sem entender o código.

## Ligações
- Quando LLMs não Funcionam pra Programar? · https://akitaonrails.com/2025/05/01/quando-llms-nao-funcionam-pra-programar-um-caso-de-uso-mais-real/
- RANT - LLMs são LOOT BOXES! · https://akitaonrails.com/2025/05/02/rant-llms-sao-loot-boxes/
- RANT: IA acabou com os programadores? (2026) · https://akitaonrails.com/2026/02/08/rant-ia-acabou-com-programadores/
