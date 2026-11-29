# Memória de Agentes IA: Karpathy LLM Wiki e agentmemory na Prática

- **Fonte:** https://akitaonrails.com/2026/05/18/memoria-agentes-karpathy-llm-wiki-agentmemory/ (arquivo no disco: `content/2026/05/18/como-memoria-de-agentes-funciona-e-como-melhorar/`)
- **Data:** 18/05/2026 · **Tipo:** análise técnica + tutorial
- **Situação em 2026:** Atual em parte · a explicação de contexto/compaction, o padrão LLM Wiki e a prática de `docs/` continuam válidos; a recomendação do agentmemory foi **retirada pelo próprio autor em 23/05/2026** (substituída pelo ai-memory).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Memória de agente é só texto: a compaction automática resolve a janela cheia mas apaga o começo da sessão, então decisões importantes precisam ir para arquivos (`docs/`), de preferência organizados como uma "LLM Wiki" (fontes → wiki → schema; ingerir, consultar, revisar), e opcionalmente automatizados por um servidor de memória MCP.

## Quando a LLM deve consultar este cartão
- Sessões longas em que o agente "esquece" decisões.
- Montar a estrutura de documentação/memória de um projeto do PM.
- Trocar de agente (Claude Code ↔ Codex ↔ OpenCode) no meio do projeto.
- O PM teme "ficar preso" a um fornecedor de IA.
- Avaliar ferramentas de memória externa (MCP).

## Regras práticas
1. Não encha a janela de contexto só porque cabe (1M tokens em Opus 4.7 e GPT 5.5): quanto mais cheia, mais lenta, cara e pior a performance, porque o relevante fica enterrado sob saída de `ls`/`grep`. [A]
2. Compaction apaga primeiro o início da sessão; decisões e trade-offs explorados cedo podem virar uma linha. Salve-os em arquivo antes que se percam. [A]
3. Mantenha `docs/` (ou `.docs/`) com markdown por tópico: arquitetura, decisões, pegadinhas, configurações estranhas, links; e um índice (MEMORY.md ou CLAUDE.md) listando os tópicos. Peça "salva isso em `docs/<tópico>.md`" quando algo importante acontecer. [A] → A LLM do PM deve fazer isso por iniciativa própria, sem esperar o pedido. [D]
4. Para trocar de agente: peça ao atual um `HANDOFF.md` (estado, decisões, próximos passos, contexto), abra o outro agente e mande ler. Isso é melhor do que confiar na compaction automática, porque você decide o que preservar. [A]
5. Não existe vendor lock nesse tipo de memória: tudo é prompt, histórico e arquivos de texto. [A]
6. Organize o conhecimento como LLM Wiki (Karpathy, abr/2026): fontes brutas imutáveis; páginas markdown mantidas pela LLM, uma por conceito, com referências cruzadas; um schema com convenções de nome e estrutura. Operações: ingerir (atualizar várias páginas a cada fonte nova), consultar (respostas com citação; insights viram páginas), lint (achar contradições e coisas desatualizadas). [A]
7. Conhecimento compilado compõe; RAG re-deriva tudo a cada pergunta. Uma pegadinha descoberta vira página e não é redescoberta. [A]
8. Se usar memória externa via MCP, ponha no `CLAUDE.md` a instrução de buscar memória no início de tarefas não triviais e salvar decisões/lições; senão o agente esquece de usar. [A]
9. Comece simples (um `docs/` no repositório); só instale ferramenta de memória quando bater a frustração de repetir explicações. [A]
10. Toda ferramenta nova tem buracos de documentação; leia o README, confira portas abertas (ex.: bind em `0.0.0.0`) e esteja pronto para depurar. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Claude Code tem a compaction mais sofisticada | 3 níveis (microcompact por inatividade de 60 min alinhado ao TTL do cache, autocompact, session memory), resumo em 9 seções que preserva todas as mensagens do usuário, circuit breaker após 3 falhas | mai/2026, baseado no código vazado | Sim, como retrato de mai/2026 |
| Codex otimiza handoff entre modelos | Resumo em 4 bullets "para outro LLM continuar" | mai/2026 | Sim |
| OpenCode faz resumo ancorado incremental | Atualiza o resumo anterior, mantém turnos recentes literais | mai/2026 | Sim |
| Exportar contexto explicitamente é melhor que compaction automática | Você decide o que preservar | mai/2026 | Sim |
| agentmemory é a implementação prática da LLM Wiki | Retrieval híbrido, consolidação em 4 níveis | 18/05/2026 | **Não**: retirado em 23/05/2026 por bugs estruturais |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Compaction (Claude Code, Codex, OpenCode) | Resumir contexto perto do limite | Automático; `/compact` manual | Confiar só nela para memória longa | — | Atual |
| Hooks PreCompact/PostCompact | Salvar estado antes da compaction | Ferramentas de memória | — | Claude Code, Codex | Atual |
| `docs/` + MEMORY.md/CLAUDE.md | Memória manual por tópico | Sempre | — | Qualquer | Atual (base recomendada) |
| LLM Wiki (Karpathy) | Padrão de base de conhecimento mantida por LLM | Projetos longos | — | — | Atual |
| agentmemory (rohitg00) | Servidor MCP de memória | — | **Evitar**: o autor voltou atrás em 23/05/2026 | Node daemon | Superado pelo ai-memory |
| MCP | Protocolo para plugar ferramentas em agentes | Memória compartilhada entre agentes | — | — | Atual |
| Embeddings (Voyage, OpenAI, Cohere, MiniLM local) | Busca semântica | Recall melhor com API paga | — | — | Atual |

## Receitas e comandos
- Instrução para o `CLAUDE.md` com memória MCP (paráfrase): no início de tarefas não triviais, buscar na memória com palavras-chave da tarefa; salvar decisões, padrões e preferências que valem guardar. [A]
- Handoff: "escreva `./HANDOFF.md` com estado atual, decisões, próximos passos e contexto para outro agente continuar" → no outro agente: "leia `./HANDOFF.md` e continue". [A]
- Configuração MCP: Claude Code em `~/.mcp.json`; Codex em `~/.codex/config.toml` (`[mcp_servers.<nome>]`); OpenCode em `~/.config/opencode/opencode.json` (chave `mcp`). Verificar com `claude mcp list`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM quiser trocar de ferramenta de IA, ele faria handoff por markdown; nada se perde além do que a compaction já perderia. [A]
- Se o projeto for longo, ele manteria `docs/` por tópico desde o início e pediria para salvar cada decisão importante. [A]
- Se aparecer ferramenta nova de memória, ele testaria em uso real por uma semana antes de recomendar (e voltaria atrás se necessário, como fez). [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** `docs/` + índice + handoff explícito é a solução mais robusta e independente de fornecedor.
- **Concordo em parte:** a análise do Claude Code se baseia em código vazado; detalhes podem ter mudado em versões posteriores. [C]
- **Discordo / alternativa:** para o PM, uma ferramenta externa de memória adiciona um daemon para manter; `docs/` versionado no Git é mais simples e auditável. [C]

## Termos explicados para o PM
- **Janela de contexto:** o quanto de texto o modelo "enxerga" de uma vez.
- **Compaction:** resumir a conversa para caber de novo na janela.
- **Token:** pedaço de texto; é a unidade de cobrança.
- **RAG:** buscar trechos de documentos a cada pergunta e colar no prompt.
- **MCP (Model Context Protocol):** padrão para conectar ferramentas externas a agentes de IA.
- **Handoff:** passagem de bastão de um agente/pessoa para outro.
- **Vendor lock:** ficar preso a um fornecedor.

## Ligações
- Criei um Sistema de Memória pra Agentes de Código: ai-memory (23/05/2026): https://akitaonrails.com/2026/05/23/criei-sistema-memoria-agentes-codigo-ai-memory/
- Dicas e Toolkit de IA do Akita (24/05/2026): https://akitaonrails.com/2026/05/24/dicas-e-toolkit-de-ia-do-akita-ai-jail-ai-memory-ai-usagebar/
