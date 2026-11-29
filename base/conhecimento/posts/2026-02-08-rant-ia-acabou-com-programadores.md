# RANT: IA acabou com os programadores?

- **Fonte:** https://akitaonrails.com/2026/02/08/rant-ia-acabou-com-programadores/
- **Data:** 08/02/2026 · **Tipo:** ensaio (rant)
- **Situação em 2026:** Atual · é a síntese da posição dele em fev/2026: LLMs são ótimas ferramentas no processo PDCA com sênior no comando; não são AGI; o teto da curva em S é opinião dele.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
A IA não acaba com programadores de verdade, acaba com o trabalho de alto volume e baixo valor; todo código de LLM precisa de um sênior para especificar, revisar, reescrever partes e achar bugs, num ciclo passo a passo (PDCA) com um commit por ajuste testado.

## Quando a LLM deve consultar este cartão
- Explicar ao PM o papel dele e da IA no projeto (quem decide, quem revisa).
- Explicar como um agente funciona por dentro (harness, tool calling, agentic fetch, compactação, subagentes).
- Decidir se reescreve um sistema em outra linguagem.
- Usar IA em código legado.
- Decisões de regra de negócio, leis e exceções.

## Regras práticas
1. Trabalhe em PDCA (planejar, fazer, checar, agir): uma tentativa, uma checagem, um ajuste; cada ajuste testado vira um commit; nunca "conserte tudo neste sistema". [A]
2. Ao planejar, divida para conquistar: carregue só o código relevante à tarefa, não o sistema inteiro. [A]
3. Um sênior é necessário para: especificar, revisar, saber o que reescrever e identificar bugs que a LLM deixou passar; sabendo quais são, a LLM conserta. [A]
4. LLMs vão bem em legado: análise exploratória, refatorar partes, adicionar testes, sugerir melhorias, achar *alguns* problemas de segurança/performance. [A]
5. Não reescreva do zero como primeira opção (nem em Rust "por segurança"): reescrever sempre cria bugs novos e desconhecidos; prefira corrigir pontualmente. [A]
6. "Encontre todos os bugs" sempre acha alguns, nunca todos; detecção de bugs é heurística, não algoritmo. [A]
7. Interpretação de leis, regras de negócio, exceções e decisões da empresa precisam de um humano experiente aprovando. "Nunca pergunte a um martelo como dirigir sua empresa." [A]
8. LLM é ótima em trabalho braçal: testes, refatoração, front-end, telas e relatórios novos a partir de antigos, tradução de interface. [A]
9. Empresas: continuem contratando juniores; sênior que não forma substituto é um risco. [A]
10. Programador: use LLMs, aprenda pontos fortes e fracos, não pare de estudar; adapte-se. [A]
11. Para não-programadores, LLM já serve para brincar com sistemas que não vão para produção nem são críticos. [A]

## Como um agente funciona (resumo dele, fev/2026)
- **Harness:** system prompt detalhado + LLM treinada em tool calling + execução de ferramentas (bash, curl, rg, sed, diff, git). [A]
- **Agentic fetch:** buscar páginas na web para o que não estava no treino (gasta contexto). [A]
- **Compactação:** perto do limite (~200k Claude, ~1M Gemini) o orquestrador resume e reinicia com o resumo. [A]
- **Feedback:** rodar linters, compiladores, LSPs, testes; se errar, refaz. [A]
- **Subagentes paralelos:** cada um com contexto próprio vasculha uma área e devolve resumo. [A]
- **Plano:** a LLM gera um plano e lista de tarefas; o orquestrador executa uma a uma. [A]
- **Sandbox:** opcional e nem sempre ligado; cuidado. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Nunca disse "IA nunca substitui nenhum programador"; disse "não substitui programadores como eu" | Esclarecimento | Fev/2026 | — |
| Bolha de programação (2014-2022) estourou antes das LLMs; ChatGPT foi o último prego | Layoffs de 2022 | — | Opinião |
| Concorda com o CEO da Anthropic: "engenheiros de software" de bootcamp ficarão obsoletos | — | 2026 | Opinião |
| Desde "Attention Is All You Need" não houve novo breakthrough; curva em S, retornos decrescentes; AGI exige nova descoberta | GPT-4→5 pouca diferença | 2026 | Opinião; contestável [C] |
| Acabaram os dados de treino; Stack Overflow em queda reduz dados novos | — | 2026 | Discutível [C] |
| Especialização "só front-end" vai acabar; front-end era alto volume e baixo valor | — | 2026 | Opinião |
| LLMs não inventam categorias novas (o "Instagram dos anos 2030") | Só derivam do treino | 2026 | Opinião |
| Compilador C da Anthropic não impressiona (matéria de faculdade, comparado com GCC) | — | 2026 | Opinião |
| A bolha de IA vai estourar, mas a IA continua (como a internet depois de 2001) | Ciclo econômico ≠ tecnológico | 2026 | Opinião |
| "Sua empolgação com IA é inversamente proporcional ao seu conhecimento sobre IA" | — | 2023-2026 | Ele mantém |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code, Codex, OpenCode, Crush | Harnesses de agente | — | — | — | Atual |
| ripgrep (`rg`) | Busca de código usada por agentes | — | — | CLI | Atual |
| Rust | Segurança de memória | Código novo onde cabe | Reescrever legado só por moda | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser "reescrever tudo em outra linguagem com IA porque é fácil", ele recusaria como primeira opção e proporia correções pontuais com testes. [A]
- Se o PM pedir à IA uma decisão de regra de negócio ou leitura de lei, ele exigiria validação humana especialista. [A]
- Se o PM perguntar "a IA vai me substituir?", ele diria que o resultado é proporcional à qualidade de quem instrui e avalia. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** PDCA, sênior no laço, não reescrever, IA em legado, humano em decisões de negócio/legais.
- **Concordo em parte:** a tese do teto é opinião forte; ele mesmo relata ganhos grandes de 2025 para 2026.
- **Discordo / alternativa:** para o PM (não-dev), o "sênior" pode ser parcialmente substituído por processo rigoroso (testes automatizados, CI, revisão por mais de um modelo, escopo pequeno), mas para produção com dados sensíveis ainda vale contratar revisão humana.

## Correções
| No original | Correto |
|---|---|
| "George Hinton" | Geoffrey Hinton |
| AlexNet "de Hinton, Yann LeCun e Ilya Sutskever" | AlexNet é de Alex Krizhevsky, Ilya Sutskever e Geoffrey Hinton; LeCun não participou |
| "Dario Amodel" | Dario Amodei |
| "Totus" | TOTVS |
| "Linguagens de programação não são determinísticas" | Programas são determinísticos em geral; o que é indecidível é provar ausência de bugs em geral (teorema de Rice) |

## Termos explicados para o PM
- **PDCA:** ciclo planejar → fazer → checar → agir, repetido.
- **Subagente:** um agente auxiliar com contexto próprio para uma subtarefa.
- **Heurística:** regra prática que funciona na maioria das vezes, sem garantia.
- **Liability:** passivo, risco.

## Ligações
- [Akitando #83] cursos, low-code e GPT-3 (2020) · https://akitaonrails.com/2020/08/28/akitando-83-akita-quais-cursos-voce-recomenda-e-o-low-code-e-o-gpt-3/
- Vibe Code: FrankMD Parte 2 · https://akitaonrails.com/2026/02/01/vibe-code-fiz-um-editor-de-markdown-do-zero-com-claude-code-frankmd-parte-2/
- AI Agents: Qual seria a melhor Linguagem de Programação para LLMs? · https://akitaonrails.com/2026/02/09/ai-agents-qual-seria-a-melhor-linguagem-de-programacao-para-llms/
