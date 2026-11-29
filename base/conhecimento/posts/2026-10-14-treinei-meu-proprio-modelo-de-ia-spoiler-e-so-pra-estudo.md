# Treinei meu próprio modelo de IA (Spoiler: é só pra estudo)

- **Fonte:** https://akitaonrails.com/2026/10/14/treinei-meu-proprio-modelo-de-ia-spoiler-e-so-pra-estudo/ · repositório https://github.com/akitaonrails/microgpt
- **Data:** 14/10/2026 · **Tipo:** ensaio + relato de experimento
- **Situação em 2026:** Atual · relato de out/2026 sobre como se constrói um LLM e por que o futuro tende a modelos menores especializados com harness.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Treinar um LLM do zero numa RTX 5090 (337 milhões de parâmetros, 10 bilhões de tokens, ~R$ 80 de luz) ensina que sintaxe não é semântica, suporte a protocolo não é habilidade com ferramenta e contexto alocado não é memória; para uso real, adapte modelos abertos e aposte em modelos menores especializados com um bom harness.

## Quando a LLM deve consultar este cartão
- O PM quer "treinar uma IA própria" para a empresa (ex.: um modelo sobre normas internas ou contabilidade).
- Decidir entre fine-tuning, LoRA/QLoRA, destilação ou só usar um modelo pronto com ferramentas (RAG, busca).
- Avaliar se um modelo "funciona": escolher métricas, montar avaliação.
- Explicar ao PM o que são parâmetros, tokens, tokenizer, pré-treino, SFT, MoE.
- Projetos de ML com treinos longos (checkpoints, retomada, GPU compartilhada).

## Regras práticas
1. Quando o objetivo é um modelo útil, não treine do zero: adapte um modelo aberto (fine-tuning, LoRA/QLoRA, destilação, pré-treino continuado, SFT/DPO). Ele diz que com qualquer dessas teria algo útil em horas; treinar do zero foi só estudo. [A]
2. Quando avaliar um modelo, meça pela tarefa executada (código rodado contra testes), não pela perda (loss). No SFT dele, a perda caiu e o acerto caiu de 68 para 62. [A]
3. Quando montar avaliação, congele o conjunto antes e guarde um conjunto reservado (holdout) que só o checkpoint final vê; divida treino/validação por repositório ou conversa, nunca por linha, senão vaza. [A]
4. Quando usar dados ou testes públicos, desconfie: rode de novo. Respostas "corretas" falhavam; testes dependiam de ordem de hash; `SystemExit(0)` contava como sucesso. Adicione controles (várias sementes, sentinelas, fixture vazia que precisa falhar). [A]
5. Teste o objetivo real cedo (no caso, o agente no OpenCode), antes de dizer "pronto". Ele só testou no fim e falhou. "Terminou limpo" num estágio não é o objetivo cumprido. [A]
6. Mantenha formato de treino e formato de uso idênticos: use o mesmo arquivo de protocolo para serializar treino e servir. Qualquer diferença derrubava o agente. [A]
7. Nunca retome um treino só porque o arquivo se chama `last.pt`: exija hash, passo exato, estado do otimizador/RNG e teste de escrita. [A]
8. Ao escolher tokenizer em modelo pequeno, calcule quanto da rede vira tabela de vocabulário: com 200 mil entradas, 154 de 239 milhões de parâmetros eram só tabela. [A]
9. Quando o modelo é treinado num tipo de tarefa só, espere que ele só saiba aquela família: o agente de 91M parecia pronto, mas falhou num "hello world" fora da família. Teste fora da distribuição. [A]
10. Um servidor de modelo deve recusar estouro de contexto em vez de truncar em silêncio, e validar chamadas de ferramenta contra o esquema. [A]
11. Para domínios específicos (contabilidade, direito, saúde), prefira um modelo menor especializado que busca o resto com ferramentas na hora. [A] Não vale para conversa aberta e generalista, que ainda pede modelo grande. [A, citando NVIDIA]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| O futuro é modelo menor e especializado | MoE já é coleção de pequenos (gpt-oss 117B ativa 5,1B; DeepSeek-V3 671B ativa 37B); retorno decrescente de parâmetros; agente busca o que falta | out/2026 | Sim, tendência coerente |
| Modelos crus convergiram; o ganho recente veio do harness | Remete ao post "LLMs, agentes, competente o suficiente" | out/2026 | Sim (ver cartões do v4/v5) |
| "Parâmetros" é unidade enganosa | Mesmo tamanho, SmolLM2-360M viu 4 trilhões de tokens (400x) | Atemporal | Sim |
| Ninguém precisa ser Einstein para estudar isso; precisa de suor | Fundamentos estão publicados | Atemporal | Sim |
| Do zero não chega a agente em 2 semanas | 0/4 tarefas de repositório, 0/12 rastreio, 0/9 recuperação em contexto longo | out/2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| microgpt (Karpathy) | 200 linhas de Python que treinam um GPT; aprender o algoritmo | Estudo | Produção | Qualquer, roda em CPU/MacBook | Atual (fev/2026) |
| nanochat (Karpathy) | Treinar modelo nível GPT-2 por ~US$ 48–100 | Estudo com orçamento pequeno | Produto | 8x H100 alugadas | Atual |
| PyTorch (+Flash Attention, BF16) | Implementação do laboratório | Treino/estudo | — | Linux + GPU NVIDIA | Atual |
| LoRA / QLoRA | Ajustar modelo grande treinando poucas matrizes | Especializar modelo aberto com pouco hardware | Quando prompt + ferramentas já resolvem [C] | GPU | Atual |
| Destilação | Modelo pequeno imita um grande | Reduzir custo de inferência | — | — | Atual |
| SFT / RLHF / DPO | Ensinar formato de assistente e alinhar | Após pré-treino | — | — | Atual |
| OpenCode | Harness agêntico de código que fala com o modelo via API OpenAI | Testar modelos locais como agentes | — | Terminal | Atual |
| XGrammar | Restringir geração por gramática (JSON válido) | Chamadas de ferramenta | — | — | Atual |
| Docker restrito (sem rede, sem root, limites) | Executar código gerado com segurança na avaliação | Sempre que rodar código de modelo | — | Linux | Atual |
| Runpod | Alugar GPU (5090 ~US$ 1,20/h; H100 US$ 2,90–4/h) | Sem GPU própria | — | Nuvem | Preços de out/2026 |
| MedGemma 4B, SaulLM 7B, Fin-R1 7B | Exemplos de modelos especializados (saúde, direito, finanças) | Domínio específico | — | — | Atual |

## Receitas e comandos
Etapas para construir um LLM, segundo ele [A]:
1. **Dados:** baixar corpora com revisão fixada e hash; deduplicar; dividir por grupo; definir mistura (ele: 60% Python, 16% instrução, 12% educativo, 8% conversa, 4% multilíngue).
2. **Tokenizer:** BPE próprio (32.768 entradas) em vez do o200k para modelo pequeno.
3. **Pré-treino:** prever próximo token, janelas de 2.048, AdamW, warmup + cosseno, gradient clipping, BF16; checkpoint a cada 500 passos e marcos congelados com hash.
4. **SFT:** pares pergunta/resposta no formato exato do servidor, perda só nos tokens do assistente; respostas verificadas executando em Docker.
5. **Protocolo e servidor:** `/v1/models` e `/v1/chat/completions` compatíveis com OpenAI, ferramentas validadas por esquema.
6. **Avaliação:** tarefas executadas em sandbox, holdout, tarefas reais no harness.

Roteiro (não executado) para virar agente: trajetórias de ferramenta verificadas (10–30 mil) → treinar correção dos próprios erros → devolver conversa → contexto longo gradual → mais fundação com dados novos. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "vamos treinar nossa própria IA", ele tenderia a dizer que treino do zero é estudo; para produto, pegue um modelo aberto e ajuste, ou use modelo pronto com ferramentas. [A/D]
- Se o PM pedir uma IA para um domínio (ex.: normas de um setor), ele tenderia a um modelo pequeno/médio com harness que busca documentos e legislação na hora, em vez de um modelo que "saiba tudo de cor". [D]
- Se o PM perguntar "está pronto?", ele exigiria teste no cenário real e fora da família de treino antes de dizer sim. [A]
- Se surgir métrica bonita (loss, "58%"), ele lembraria que diagnóstico local não é benchmark e que perda não é competência. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a lista de tropeços é um ótimo guia de avaliação de qualquer sistema com IA (dados mentem, teste fora da distribuição, formato de treino = formato de uso).
- **Concordo em parte:** "o futuro é menor e especializado". Para tarefas de agente de código complexas, os próprios benchmarks dele (v4/v5) ainda mostram modelos de fronteira na frente; o "pequeno" serve para muitas chamadas, não todas. [C]
- **Discordo / alternativa:** para a maioria dos casos de negócio do PM, nem fine-tuning é necessário: modelo pronto + RAG (busca em documentos) + ferramentas resolve com menos custo e manutenção. Fine-tuning vem depois de medir que isso não basta. [C]

## Termos explicados para o PM
- **Parâmetro:** um "botão" numérico ajustado no treino; diz o tamanho do cérebro, não quanto ele estudou.
- **Token:** pedaço de texto (parte de palavra) que o modelo lê e escreve.
- **Tokenizer:** o dicionário que converte texto em números.
- **Pré-treino:** fase em que o modelo aprende a prever a próxima palavra lendo muito texto.
- **SFT (ajuste supervisionado):** ensinar o modelo a responder pedidos com exemplos de pergunta e resposta.
- **LoRA:** ajuste barato que treina só "remendos" pequenos ao lado do modelo original.
- **MoE (mistura de especialistas):** modelo grande feito de vários pequenos; um roteador acorda só alguns por token.
- **Harness:** o programa em volta do modelo (ex.: OpenCode, Claude Code) que dá ferramentas, lê arquivos, roda testes.
- **Loss (perda):** número que mede o erro no treino; cair não garante que o modelo ficou melhor na tarefa.
- **Holdout:** conjunto de testes guardado que o modelo nunca viu.

## Ligações
- LLMs, agentes, competente o suficiente — https://akitaonrails.com/2026/10/12/llms-agentes-competente-o-suficiente/ (citado no post)
- Qual modelo de decisão/classificador de IA é melhor — https://akitaonrails.com/2026/10/10/qual-modelo-de-decisao-classificador-de-ia-tipo-jev-e-melhor/ (citado)
- LLM Benchmark v5: Quanto custa ser competente o suficiente? — https://akitaonrails.com/2026/11/20/llm-benchmark-v5-quanto-custa-ser-competente-o-suficiente/
