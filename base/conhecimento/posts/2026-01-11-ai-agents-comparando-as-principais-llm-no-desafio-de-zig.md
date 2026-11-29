# AI Agents: Comparando as principais LLM de 2026 no Desafio de Zig

- **Fonte:** https://akitaonrails.com/2026/01/11/ai-agents-comparando-as-principais-llm-no-desafio-de-zig/
- **Data:** 11/01/2026 · **Tipo:** benchmark (opinativo, um problema)
- **Situação em 2026:** Superado (ranking) / Atual (lições) · o ranking é de janeiro/2026 e ele mesmo o atualiza em 29/01; as lições sobre prompt, loops agênticos, parâmetros de sampling e onboarding continuam válidas.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
No desafio de migrar o chat Zig/llama.cpp para Zig 0.15, só os modelos comerciais concluíram: Claude Opus 4.5 resolveu em dois prompts, ~30 min e ~US$ 8; GPT 5.1 Codex em segundo; nenhum aberto rodável localmente chegou lá. Agentes agora são bons assistentes, mas só para quem sabe o que quer e verifica.

## Quando a LLM deve consultar este cartão
- Escolher modelo para tarefa difícil de código (jan/2026).
- Escrever um bom pedido ao agente (e o que evitar).
- Diagnosticar "loop agêntico" (agente diz que terminou sem terminar).
- Usar agente para entender um projeto desconhecido (onboarding).
- Configurar modelos locais no Crush/LM Studio.

## Regras práticas
1. Evite prompts com muitas tarefas, mudanças amplas, refatoração junto com correção de bugs e descrição vaga; prefira tarefas pequenas e isoladas. (O prompt "porco" do desafio foi proposital.) [A]
2. Ainda assim, inclua no pedido o que importa: pesquisar documentação e guias de migração, rodar o build e corrigir erro por erro até passar, não sujar o projeto com arquivos temporários/mocks, não comentar código para compilar, manter o comportamento, cuidar de memória, conferir headers. [A, do prompt dele]
3. Não aceite "terminei": confira rodando o build e o binário; se o agente disser que acabou e não acabou, insista com o erro real. [A]
4. Reconheça o loop agêntico: o modelo para de editar, repete que resolveu e não roda mais nada; troque de modelo, limpe o contexto ou ajuste sampling. [A]
5. Para modelos abertos tipo Qwen em loop, tente `min_p` ~0,1 e `repeat_penalty` 1,1-1,2; GPT-OSS segue outra recomendação (temperatura ~1,0, top_k 0). Parâmetros não são universais. [A]
6. O agente precisa de "tools" (rodar comandos) num formato compatível; modelo sem suporte (DeepSeek no Crush) quebra o fluxo. [A]
7. Compare custo total, não preço por token: o Opus é caro por token mas gasta menos raciocínio; Gemini 3 Pro gastou ~US$ 14 e quase não resolveu. [A]
8. Use o agente para onboarding: resumo de um projeto grande em minutos, compilar, rodar testes, apontar onde investigar um bug e checar issues abertas. Não para despejar "AI slop" em projetos alheios. [A]
9. Na dúvida, comece com Claude Opus ou GPT Codex. [A, jan/2026]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Ranking comercial: Opus 4.5 > GPT 5.1 Codex > GPT 5.2 > Gemini 3 Pro | Velocidade, insistência necessária, custo | Jan/2026 | Datado (ver 29/01) |
| Ranking aberto: MiniMax 2.1 > GPT-OSS 20B > Qwen3-Coder 30B > GLM 4.7; nenhum resolveu | — | Jan/2026 | Ele reavalia GLM em 22/01 e 28/01 |
| Agentes "melhoraram dramaticamente" e são competentes como assistentes | Mesmo desafio de 2025 | Jan/2026 | Sim |
| "Substituem júniors": tarefas braçais antes delegadas a estagiários | — | Jan/2026 | Opinião dele, mantida |
| Exigência para carreira subiu uma ordem de grandeza; faculdade de verdade não é mais opcional | Só quem entende consegue pedir e checar | Jan/2026 | Opinião |
| A bolha de programadores estourou no fim de 2022 | Bootcamps, demanda por devs ruins | — | Opinião |
| Crush e OpenCode são equivalentes; prefere Crush pelo visual | — | Jan/2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Opus 4.5 | Modelo de código | Tarefas difíceis | — | API/OpenRouter | Atual (jan/2026) |
| GPT 5.1 Codex / GPT 5.2 | Modelos de código | Alternativa | — | API | Atual |
| Gemini 3 Pro Preview | Modelo | — | Tarefas longas (instável no teste) | API | Atual |
| Qwen3-Coder 30B, GPT-OSS 20B/120B | Abertos locais | Tarefas simples | Desafios complexos | RTX 5090 32 GB, LM Studio/Ollama | Atual |
| GLM 4.7, MiniMax M2.1, DeepSeek | Abertos grandes | Via OpenRouter | Local (pesados) | — | Atual |
| LM Studio | Servir modelos locais com API OpenAI | Ajustar parâmetros fácil | — | Desktop | Atual |
| Crush (`~/.config/crush/crush.json`) | Agente | — | — | Terminal | Atual |

## Receitas e comandos
Trecho do `crush.json` dele: provider `openrouter` padrão e provider `lmstudio` (`base_url: http://localhost:1234/v1/`, `type: openai`) com modelos declarando `context_window` e `supports_tools: true`.

## Como o Akita decidiria (heurísticas)
- Se o PM pedir uma tarefa difícil em tecnologia pouco documentada, ele usaria o modelo comercial mais forte (Opus/Codex) e verificaria rodando. [A]
- Se o PM quiser economizar com modelo local para tarefa complexa, ele avisaria que em jan/2026 não resolve; para tarefa simples, serve. [A]
- Se o PM precisar entender um código grande e desconhecido, ele pediria ao agente um resumo e um mapa de onde mexer antes de qualquer mudança. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** testar com problema real, comparar custo total, não confiar no "terminei", usar agente para onboarding.
- **Concordo em parte:** "faculdade não é mais opcional" é opinião dele; o PM não precisa de diploma para dirigir um agente, mas precisa de alguém (ou de processo: testes, revisão) que verifique.
- **Discordo / alternativa:** amostra de um único problema; ele mesmo avisa que é opinativo.

## Correções
| No original | Correto |
|---|---|
| "DeepSeek v2" entre os melhores abertos de 2026 | Em 2026 as versões correntes do DeepSeek são V3.x/R1; o V2 Lite que ele tentou é antigo |
| "Min-P corta tokens significativamente mais prováveis que os top" | Min-P corta tokens *menos* prováveis que `min_p × p_max` |
| "Nunca se usa temperatura perto do zero" | Contradiz o que ele mesmo recomendava em 2025 (0,1 para código); depende do modelo |

## Termos explicados para o PM
- **Loop agêntico:** o agente fica repetindo que resolveu, sem resolver.
- **Tool calling:** capacidade do modelo de pedir para rodar comandos.
- **Onboarding:** entrar e entender um projeto novo.
- **AI slop:** conteúdo gerado por IA sem cuidado, de baixa qualidade.

## Ligações
- Omarchy 3 - Crush · https://akitaonrails.com/2026/01/09/omarchy-3-um-dos-melhores-agentes-pra-programacao-crush/
- Quando LLMs não Funcionam pra Programar? (2025) · https://akitaonrails.com/2025/05/01/quando-llms-nao-funcionam-pra-programar-um-caso-de-uso-mais-real/
- Vibe Code: Qual LLM é a MELHOR?? · https://akitaonrails.com/2026/01/29/vibe-code-qual-llm-é-a-melhor-vamos-falar-a-real/
