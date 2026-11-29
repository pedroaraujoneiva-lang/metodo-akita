# A Controvérsia da LLM Rio 3.5. Plágio?

- **Fonte:** https://akitaonrails.com/2026/06/15/controversia-llm-rio-3-5-plagio/
- **Data:** 15/06/2026 · **Tipo:** análise
- **Situação em 2026:** Atual · o caso é de jun/2026, mas as lições sobre licença Apache/MIT, atribuição e mescla de modelos não envelhecem.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O checkpoint publicado da Rio 3.5 (Prefeitura do Rio/IplanRio) parece ser uma mescla ~0,6 Nex-N2-Pro + 0,4 Qwen 3.5 sem crédito à Nex: não é plágio jurídico, é falha de atribuição e de licença; em código aberto, crédito é a moeda básica.

## Quando a LLM deve consultar este cartão
- Usar ou redistribuir código/modelo de terceiros com licença Apache-2.0 ou MIT.
- Escolher um modelo open source derivado (fine-tune, mescla) e avaliar alegações de desempenho.
- Escrever README/model card de algo construído sobre outro projeto.

## Regras práticas
1. Licença permissiva (Apache-2.0) permite usar, modificar e redistribuir, inclusive comercialmente, mas exige: entregar cópia da licença, marcar arquivos modificados, preservar avisos de copyright/atribuição e o arquivo NOTICE. [A]
2. Não dá para pegar componentes Apache-2.0 e anunciar o derivado inteiro só como MIT; a sua camada pode ser MIT, mas as obrigações dos componentes continuam. [A]
3. Documente a cadeia de derivação: base, mescla, destilação, dados. Se usou Qwen, diga Qwen; se mesclou Nex, diga Nex. [A]
4. Se um derivado alega ser melhor, exija benchmark reproduzível contra os ingredientes (aqui, contra Nex puro). Se o ganho veio do ingrediente, use o ingrediente direto. [A]
5. O valor de um modelo para agentes de código está no pós-treino, não no tamanho: mesma base Qwen 397B fez 42 (Tier C) crua e 83 (Tier A) com o pós-treino da Nex. [A]
6. Antes de acusar, separe piada, evidência técnica e licença; diga o que você verificou e o que não reproduziu. [A]
7. Não use R$ 500 mil como prova de desperdício nem como prova de treino grande; em pesquisa de LLM é pouco dinheiro. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Evidência da Nex é forte | colinearidade tensor a tensor (α≈0,57, cos≈0,99); modelo dizia "Nex" 79% das vezes sem prompt de sistema; README mudou depois da denúncia | jun/2026 | Sim, até haver contra-prova |
| Não é plágio jurídico | licença permitia usar; o erro foi atribuição | — | Sim (ele não é advogado) |
| Prefeitura adaptar modelo aberto é bom | melhor que SaaS estrangeiro fechado que ninguém audita | — | Opinião |
| Usaria Nex-N2-Pro direto | ganho da Rio não é auditável | jun/2026 | Datado |
| "Você não esconde álgebra linear" | pesos são baixáveis e comparáveis | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Nex-N2-Pro | Modelo aberto com pós-treino para agentes (sobre Qwen 3.5 397B) | Tier A grátis no OpenRouter (83) | — | sglang (fork), OpenRouter | Datado |
| Qwen 3.5 397B base | Base aberta | Como base para ajuste | Direto como agente de código (42) | — | Datado |
| Rio 3.5 Open 397B | Modelo da Prefeitura do Rio | — | Enquanto não houver checkpoint final auditável | Hugging Face | Precisa conferir |
| Model merge (linear, TIES, DARE, SLERP) | Combinar pesos de modelos compatíveis | Experimentos | Para alegar "treinamos um modelo" | — | Atual |
| Destilação on-policy | Treinar aluno imitando professor | — | — | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser usar uma biblioteca Apache-2.0 no produto, ele diria: pode, mas mantenha LICENSE/NOTICE e créditos. [A]
- Se aparecer um modelo "nacional" ou derivado com números bonitos, ele testa os ingredientes e pede comparação reproduzível. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** regras de atribuição e de conformidade de licença.
- **Concordo em parte:** a aplicação de licenças de software a pesos de modelo ainda é zona cinzenta, como ele mesmo diz.
- **Discordo / alternativa:** nada.

## Termos explicados para o PM
- **Checkpoint:** arquivo com os pesos (o "cérebro" salvo) de um modelo.
- **Mescla de modelos:** combinar matematicamente os pesos de dois modelos, sem treinar do zero.
- **Pós-treino / fine-tune:** treino extra sobre um modelo pronto para especializá-lo.
- **Apache-2.0 / MIT:** licenças abertas permissivas; Apache exige preservar avisos e NOTICE.
- **Model card:** página que descreve o modelo, origem e licença.

## Ligações
- Benchmarks do mesmo período: cartões 2026-06-14 (Kimi/GLM) e 2026-06-11 (Fable 5).
- Caso parecido de modelo "nacional": cartões 2026-09-23 e 2026-09-30 (Genesys PI).
