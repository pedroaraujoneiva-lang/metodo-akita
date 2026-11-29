# LLM Benchmark v4: Genesys PI, novo competidor brasileiro!

- **Fonte:** https://akitaonrails.com/2026/09/23/llm-benchmark-v4-genesys-pi-novo-competidor-brasileiro/
- **Data:** 23/09/2026 (atualizado 24/09) · **Tipo:** benchmark
- **Situação em 2026:** Superado · em 30/09 o reteste (cache corrigido) levou o House a 95,5 e a forense mostrou tokenizador o200k da OpenAI e origem não certificável (treino do zero não comprovado); use junto com o cartão 2026-09-30.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O Genesys PI (LUA Vision, SP), apresentado como modelo brasileiro treinado do zero, fez 83,5 (House, Tier A) e 82,5 (Enterprise, Tier B) no v4, na faixa do Grok 4.7; o Akita elogiou e admitiu ter errado ao achar inviável treinar modelo no Brasil (no post de 30/09 ele mantém o entusiasmo, mas separa o que checou do que é só a palavra da empresa).

## Quando a LLM deve consultar este cartão
- PM pergunta sobre modelos de IA brasileiros/nacionais ou soberania de dados.
- Avaliar alegações de fornecedor (benchmarks autodeclarados, preprints).
- Entender o impacto de API sem cache de prompt no custo.

## Regras práticas
1. Declare conflitos de interesse ao avaliar produto recebido de cortesia; não deixe o fornecedor revisar. [A]
2. Trate nota autodeclarada (issue aberta no LiveBench) e preprint (Zenodo) como pesquisa própria, não validação externa. [A]
3. API sem cache de prompt reenvia todo o contexto a preço cheio a cada passo; em agentes, isso explode o custo. Verifique se o provedor tem cache. [A]
4. Monitore loops estocásticos (o Enterprise repetiu o mesmo grep em 841 de 857 chamadas e foi abortado); limite tempo/chamadas por execução. [A]
5. Não use preços de API de teste para orçamento; confirme o modelo comercial (aqui, licença de uso a ser publicada). [A]
6. Vantagens de um modelo nacional que benchmarks de código não medem: direito/fiscal brasileiro (CLT vs PJ), português nativo, soberania de dados em setor regulado. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Genesys PI House na faixa do Grok 4.7, atrás de 34 de 46 modelos | 83,5; esqueceu índice removido e agregado errado | 23/09/2026 | Números válidos; origem do modelo questionada depois |
| "A LUA Vision me provou errado" sobre treinar modelo do zero no Brasil | — | 23/09 | Em 30/09: "treinado do zero" segue não verificado |
| Custo nocional House ~$460 por falta de cache | preços de exemplo da API | 24/09: CRO diz que serão licenças | Datado |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Genesys PI House/Enterprise (LUA Vision) | LLM "nacional" | Avaliação em setor regulado | Sem verificar origem (ver 2026-09-30) | API/licença on-premise | Conferir |
| LiveBench | Benchmark público | Comparação | Notas autodeclaradas | — | Atual |
| Zenodo | Repositório de preprints | — | Como prova revisada | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM considerar um fornecedor nacional, ele mediria no próprio caso e verificaria alegações em fontes externas antes de assinar. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** postura de declarar cortesia e testar por conta própria.
- **Concordo em parte:** o elogio "treinado do zero" foi aceito cedo demais; o próprio autor revisou depois.
- **Discordo / alternativa:** nada.

## Termos explicados para o PM
- **Cache de prompt:** o provedor guarda o contexto já enviado e cobra menos ao reutilizá-lo.
- **Preprint:** artigo publicado sem revisão por pares.
- **Soberania de dados:** controle sobre onde os dados ficam e quem acessa.

## Ligações
- Cartão 2026-09-30 "O Mistério do Genesys PI da LUA Vision".
- Caso semelhante de atribuição: cartão 2026-06-15 (Rio 3.5).
