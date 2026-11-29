# ai-memory: memória de longo prazo (Karpathy Wiki) e auto-aprendizado (Hermes) pros seus projetos

- **Fonte:** https://akitaonrails.com/2026/06/16/ai-memory-memoria-longo-prazo-karpathy-wiki-auto-aprendizado-hermes-projetos/
- **Data:** 16/06/2026 · **Tipo:** post (ferramenta + método)
- **Situação em 2026:** Atual · o método de memória (wiki markdown curta, promoção seletiva com evidência) é o que ele defende hoje; detalhes da ferramenta evoluíram no AI-MEMORY 2.0 (set/2026).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Memória de agente boa é uma wiki de páginas pequenas em markdown (decisões, armadilhas, procedimentos, regras), versionada e legível, alimentada por um loop que só promove o que tem evidência; memória ruim é pior que nenhuma.

## Quando a LLM deve consultar este cartão
- Começar sessão em projeto antigo ou trocar de agente (Claude Code ↔ Codex).
- Decidir o que gravar em memória/AGENTS.md/CLAUDE.md ao fim de uma sessão.
- PM pergunta por que o agente "esquece" o projeto ou como dar memória a ele.
- Projetar qualquer sistema que gera conhecimento automaticamente com LLM.

## Regras práticas
1. Antes de decidir algo sério num projeto, consulte a memória do projeto (decisões antigas, armadilhas, passagem de bastão); quando aprender algo durável, preserve. [A]
2. Grave síntese, não transcrição: uma página curta "decisão: X porque Y" vale mais que 100 mil tokens de log. [A]
3. Guarde o porquê: "qual arquivo existe" o agente acha com grep; o caro é por que algo é assim (biblioteca descartada, teste estranho, exceção no CI). [A]
4. Vale virar memória: decisão que afeta o futuro, armadilha reproduzível, procedimento que se repete, preferência explícita do usuário, padrão importante do projeto. [A]
5. Não vira memória: comando de teste, erro transitório (PATH errado, token expirado, rede fora), falha do ambiente do dia, narrativa inteira da sessão. [A]
6. Nunca deixe o LLM escrever regra automaticamente a cada falha: em uma semana a wiki vira "cemitério de superstição". Exija evidência, caminho válido, tamanho razoável e confiança mínima; registre trilha de auditoria. [A]
7. "Memória ruim é pior que falta de memória": falta faz perguntar; memória ruim dá certeza falsa. [A]
8. Fonte da verdade em arquivo legível (markdown em git); banco de busca (SQLite) é índice derivado, reconstruível. Evite memória opaca só de embeddings. [A]
9. Trabalho pesado (revisão com LLM) fica fora do caminho quente: hooks capturam rápido e saem da frente; consolidação roda em segundo plano. [A]
10. Separe dois loops: um aprende com a sessão, outro limpa conhecimento velho/duplicado ("limpar o jardim"). [A]
11. Para controle maior, exija aprovação humana das memórias propostas; ao revisar, não aceite tudo. [A]
12. Use um marcador de escopo por diretório (`.ai-memory.toml`) para não misturar projetos (monorepos, worktrees, clientes). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Janela de contexto grande não resolve | pertence à sessão, não ao mês do projeto | — | Sim |
| Você vira "cache humano" do agente sem memória | reexplicar o projeto a cada sessão | — | Sim |
| "Auto-aprendizado" é marketing perigoso | o real é job que revisa, sugere, valida e audita | — | Sim |
| Confiança se ganha com histórico | auto-aprovação só com validação estrutural | — | Sim |
| Continuidade é o gargalo, não só modelo melhor | — | jun/2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ai-memory | Memória de projeto compartilhada entre agentes | Projetos longos com agentes | — | Linux/macOS/Windows; local, homelab ou servidor | Atual (2.0 em set/2026) |
| Karpathy LLM Wiki | Padrão: wiki markdown que o agente consulta | Modelo mental | — | — | Atual |
| Hermes Agent (Nous Research) | Inspiração do loop de auto-aprendizado | — | — | — | Atual |
| agentmemory | Projeto que ele avaliou antes | — | — | — | Substituído pelo ai-memory para ele |
| Obsidian, grep, rsync, git | Ler, buscar, copiar e versionar a wiki | Sempre | — | Qualquer | Atual |
| Agentes suportados | Claude Code, Codex, OpenCode, Cursor, Gemini CLI, Antigravity, Grok Build, OpenClaw, OMP, VS Code Copilot, Claude Desktop | — | — | — | Atual |
| CLAUDE.md / AGENTS.md | Instruções que ensinam o agente a usar a memória | Sempre | — | — | Atual |

## Receitas e comandos
```toml
# exigir revisão humana antes de gravar memória promovida
[auto_improve]
require_approval = true
```
- Fluxo: sessão termina → `sessions/<id>.md` → job revisa sessões elegíveis → procura decisões/armadilhas/procedimentos/regras → valida e audita → grava (ou espera aprovação). Exemplos de páginas: `gotchas/payment-importer-timezone.md`, `decisions/use-ledger-table-for-reconciliation.md`, `procedures/run-importer-smoke-test.md`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "anota tudo da sessão", ele promoveria só decisões, armadilhas, procedimentos e preferências, com evidência. [A]
- Se um erro aconteceu uma vez, não vira regra até se provar reproduzível. [D]
- Se for escolher onde guardar conhecimento do projeto, markdown versionado legível por humano vence banco opaco. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** é a melhor prática atual para memória de agentes.
- **Concordo em parte:** para projeto pequeno de uma pessoa, um `AGENTS.md`/`CLAUDE.md` bem cuidado à mão pode bastar antes de instalar um servidor de memória. [C]
- **Discordo / alternativa:** nada.

## Termos explicados para o PM
- **Hook:** gancho; ação automática disparada por um evento do agente (início/fim de sessão).
- **MCP:** protocolo padrão para o agente usar ferramentas externas (aqui, consultar a memória).
- **Caminho quente:** a parte que roda enquanto você espera; precisa ser rápida.
- **Embeddings:** números que representam o significado de um texto, usados em busca por semelhança.
- **Watermark:** marca de "até onde já processei".
- **Handoff / passagem de bastão:** resumo para o próximo agente continuar de onde parou.

## Ligações
- Memória de agentes, Karpathy LLM Wiki e agentmemory: https://akitaonrails.com/2026/05/18/memoria-agentes-karpathy-llm-wiki-agentmemory/
- Toolkit de IA: https://akitaonrails.com/2026/05/24/dicas-e-toolkit-de-ia-do-akita-ai-jail-ai-memory-ai-usagebar/
- Cartões 2026-06-14 (arquitetura emergente), 2026-07-20 (novidades), 2026-09-02 (2.0).
