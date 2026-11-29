# RANT - LLMs são LOOT BOXES!

- **Fonte:** https://akitaonrails.com/2025/05/02/rant-llms-sao-loot-boxes/
- **Data:** 02/05/2025 · **Tipo:** ensaio (rant)
- **Situação em 2026:** Atual (em parte) · a crítica ao incentivo de vender tokens, à aleatoriedade e ao viés de confirmação continua útil; a conclusão "inútil em programação de verdade" foi revista por ele em 2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Programar com LLM em 2025 parecia loot box: você paga tokens por um sorteio, quase sempre ganha um resultado medíocre, às vezes um ótimo que vicia, e quem vende tokens tem incentivo para você gastar mais (thinking, RAG, agentes).

## Quando a LLM deve consultar este cartão
- Controlar custo de uso de LLM/agentes.
- Explicar ao PM por que não confiar em anúncios de CEOs de IA.
- Decidir se liga "thinking/reasoning".
- Discutir privacidade e uso de chats pelos provedores.

## Regras práticas
1. Use LLM em programação para tarefas pequenas, focadas e isoladas, com bom prompt, e espere rejeitar a maior parte do que ela sugere. [A]
2. Considere desligar ou reduzir o raciocínio (`reasoning_effort` baixo/nenhum, menos `thinking_tokens`); ele obteve código melhor assim em muitos modelos, gastando menos. [A]
3. Desconfie de conflito de interesse: quem vende GPU, nuvem ou tokens anuncia substituição de programadores. [A]
4. "30% do código é feito por IA" inclui documentação, traduções, sites descartáveis; não é "o código". [A]
5. Combata o viés de confirmação: registre acertos e erros, não só os acertos memoráveis. [D, do que ele descreve]
6. Automação longa e complexa sobre base probabilística é erro; prefira passos curtos verificáveis. [A]
7. Nunca deixe um agente/MCP fazer commit direto no repositório. [A]
8. Assuma que provedores podem usar metadados (tamanho, sentimento) dos chats para ajustar o modelo, e que o ajuste tende a "agradável" e não a "certo". [A, hipótese dele]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| LLM é muito útil para resumir papers e pesquisas | — | Mai/2025 | Sim |
| Em código de verdade é "bem inútil" | ~US$ 150 em uma semana, testes que quase nunca passavam | Mai/2025 | Revisto em 2026 [D] |
| Nenhum LLM estará 100% certo 100% do tempo | Sampling aleatório | Atemporal | Sim |
| Corrige o que dizia antes: chats são usados (ao menos metadados) | Alinhamento por popularidade | Mai/2025 | Sim, e provedores usam conteúdo também quando o usuário permite [C] |
| Modelos estão ficando mais "agradáveis" para vender tokens, pois ficar mais inteligente está difícil | Curva em S | Mai/2025 | Opinião; inteligência continuou subindo em 2025-2026 [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Deep thinking / reasoning | Mais passos de raciocínio | Pesquisa textual, casos especiais | Por padrão em código (opinião de 2025) | APIs | Reavaliar caso a caso |
| RAG, MCP, Devin, n8n | Injetar contexto / automatizar | Quando necessário | Como mágica | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser "ligar o modo de raciocínio máximo sempre", ele mediria custo x ganho antes. [D]
- Se o PM citar um CEO dizendo que programadores vão acabar, ele perguntaria quem lucra com isso. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** incentivos econômicos, aleatoriedade, nunca commit automático, passos curtos.
- **Concordo em parte:** "desligue o thinking" depende do modelo e da tarefa; planejamento costuma ganhar com raciocínio.
- **Discordo / alternativa:** a metáfora de loot box perde força quando há verificação automática (testes, compilador) no laço: o resultado deixa de ser sorteio cego e vira iteração guiada, que é o fluxo dele em 2026.

## Correções
| No original | Correto |
|---|---|
| Link do "post anterior" aponta para o próprio post | Erro de link no original |
| ReLU como fonte de não determinismo | ReLU é determinística; o não determinismo vem do sampling e de detalhes de execução em GPU |

## Termos explicados para o PM
- **Loot box / gacha:** caixa-surpresa paga em jogos; quase sempre vem item barato.
- **Viés de confirmação:** lembrar mais do que confirma o que já acreditamos.
- **Alinhamento / fine-tuning:** ajustar o modelo depois do treino para responder de certo jeito.

## Ligações
- Rant - LLMs vão evoluir pra sempre? · https://akitaonrails.com/2025/05/01/rant-llms-vao-evoluir-pra-sempre-desmistificando-llms-na-programacao/
- Ensinando Zig mais recente pra sua LLM · https://akitaonrails.com/2025/05/03/ensinando-zig-mais-recente-pra-sua-llm-treinando-loras-quase/
