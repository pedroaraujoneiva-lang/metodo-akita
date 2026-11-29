# Criei um Sistema de Memória pra Agentes de Código: ai-memory

- **Fonte:** https://akitaonrails.com/2026/05/23/criei-sistema-memoria-agentes-codigo-ai-memory/
- **Data:** 23/05/2026 · **Tipo:** post (ferramenta própria) + benchmark de LLMs para consolidação
- **Situação em 2026:** Atual · ferramenta beta (tag v0.2-complete) mantida pelo autor; confira versão, comandos e porta no README antes de usar.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Depois de abandonar o agentmemory por bugs estruturais, ele criou o ai-memory: um binário Rust com markdown no disco como fonte da verdade, SQLite/FTS5 como índice, captura automática por hooks, MCP para consulta e handoff automático entre agentes; só vale a pena para quem alterna entre agentes no mesmo projeto.

## Quando a LLM deve consultar este cartão
- O PM usa mais de um agente (Claude Code e Codex/OpenCode) no mesmo projeto.
- Retomar projeto parado há semanas.
- Escolher LLM barato para tarefas simples de "texto entra, texto sai" (resumos, classificação).
- Avaliar uma ferramenta open source antes de adotar.
- Exemplos de decisões de arquitetura de uma ferramenta local (fonte da verdade em arquivos, índice derivado).

## Regras práticas
1. Se o PM usa um único agente, não precisa de memória externa: a compaction nativa + `docs/` por tópico bastam. [A]
2. Fluxo dele: Claude Code como padrão (harness, subagentes, planejamento superiores); quando empaca, dispara o Codex no mesmo diretório para "agitar" (pensa mais fora da caixa); depois volta ao Claude para implementar com cuidado. [A]
3. Antes de construir, pesquise o código e as issues dos projetos existentes e salve a pesquisa em `docs/` no repositório (ele fez `research-*.md` para Karpathy, agentmemory, basic-memory, cognee). [A]
4. Ao avaliar uma ferramenta, separe "ideias certas" de "execução": bugs estruturais (arquitetura com muitos processos, índice em memória persistido remotamente) não se resolvem com esforço do mantenedor. [A]
5. Arquitetura simples vence: arquivos de texto como fonte da verdade (abríveis no Obsidian, grep, git), banco como índice derivado, binário único, um único escritor em thread dedicada. [A]
6. Isole dados por projeto com IDs estáveis (UUID) no caminho do disco: renomear = mudar uma coluna; apagar = remover um diretório. [A]
7. Recursos pagos (embeddings, LLM) devem ser opcionais; o sistema deve funcionar sem eles. [A]
8. Para tarefas simples de consolidação/classificação, não use modelo pesado (Opus/GPT-5.5 thinking são exagero): Claude Haiku 4.5 foi o escolhido; GPT-5.4-mini é mais barato; qwen3:32b local é grátis. Escolha com A/B em fixtures que estressem modos de falha. [A]
9. Critérios de avaliação de LLM para consolidar memória: taxa de parse, latência, custo, e principalmente "restrição" (não fabricar conteúdo quando a sessão é trivial) e classificação correta. [A]
10. Modelos de raciocínio podem gastar o orçamento de tokens pensando e não emitir resposta (Kimi-K2.6 ficou inelegível). [A]
11. Hooks devem ser "dispara e esquece": se o serviço de memória cair, o agente continua normal. [A]
12. Instaladores devem ser idempotentes e fazer backup (`.bak-<timestamp>`) antes de mexer em config. [A]
13. Ofereça `--dry-run` antes de qualquer operação que custa dinheiro (ex.: `bootstrap` ~US$ 0,05). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Voltou atrás na recomendação do agentmemory | Reindex BM25 a cada restart, janela de perda de 5 s, hook lendo campo errado em ~47% das chamadas, config em dois caminhos | 23/05/2026 | Sim (conferir se o projeto corrigiu) |
| "index.md sem embeddings" basta em escala pequena | Frase do Karpathy que guiou o projeto | mai/2026 | Sim |
| Claude Code é o agente padrão; Codex para destravar | Harness superior; Codex pensa fora da caixa | mai/2026 | Sim (opinião de mai/2026) |
| Docker é o caminho recomendado de instalação | Atualização em 1 linha, isolamento, mesma imagem amd64/arm64 | mai/2026 | Sim |
| Wiki gerada por LLM não substitui `docs/` curado | Aviso na própria interface web | mai/2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ai-memory | Memória compartilhada entre agentes, handoff automático | Quem alterna agentes | Quem usa um só agente | Docker (Linux/macOS), porta 127.0.0.1:49374 | Beta |
| Rust + Axum + SQLite/FTS5 (WAL) | Implementação | Ferramentas locais robustas | — | — | Atual |
| Obsidian | Ler/editar o wiki em markdown | — | — | Desktop | Atual |
| Claude Haiku 4.5 | Consolidação (padrão) | Tarefas leves de texto | Raciocínio complexo | API | Atual |
| GPT-5.4-mini | Alternativa barata | Orçamento apertado | — | API | Atual |
| qwen3:32b (Ollama) | Alternativa local grátis | ~20 GB RAM/VRAM | Quando latência importa | Local | Atual |
| DeepSeek V4 Flash, Sonnet 4.5, Kimi-K2.6 | Testados | — | Kimi trava; Sonnet caro | API | — |
| basic-memory, cognee, agentmemory | Alternativas estudadas | — | Manual demais / pesado demais / bugs | — | — |

## Receitas e comandos
```bash
mkdir -p ~/.local/bin
curl -fsSL https://raw.githubusercontent.com/akitaonrails/ai-memory/main/bin/ai-memory -o ~/.local/bin/ai-memory
chmod +x ~/.local/bin/ai-memory
docker run -d --name ai-memory --restart unless-stopped \
  -p 127.0.0.1:49374:49374 -v ai-memory-data:/data \
  -e AI_MEMORY_LLM_PROVIDER=anthropic -e ANTHROPIC_API_KEY=... \
  akitaonrails/ai-memory:latest
ai-memory install-mcp   --client claude-code --apply
ai-memory install-hooks --agent  claude-code --apply   # repetir com codex, opencode...
ai-memory bootstrap --dry-run   # depois sem --dry-run, em projeto existente
ai-memory upgrade | backup | restore | lint | purge-project --project X --confirm
```
- No agente: "instala o routing do ai-memory neste projeto" (ferramenta MCP `memory_install_self_routing`, escreve no `CLAUDE.md`/`AGENTS.md`). [A]
- Versões/comandos de mai/2026; confira o README. [D]

## Como o Akita decidiria (heurísticas)
- Se o PM usa só o Claude Code: `docs/` + compaction nativa, sem ferramenta extra. [A]
- Se o Claude empacar num problema: abrir o Codex no mesmo diretório para uma segunda opinião, depois voltar. [A]
- Se precisar de LLM para tarefa simples de resumo/classificação: modelo pequeno e barato, escolhido por A/B. [A]
- Se uma ferramenta open source falhar por arquitetura, ele reescreveria com arquitetura mais simples em vez de remendar. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** markdown como fonte da verdade + índice derivado é um desenho excelente, auditável e sem lock-in.
- **Concordo em parte:** é beta e mantido por uma pessoa; para o PM, o custo de manter mais um serviço pode não compensar se ele não alterna agentes. [D]
- **Discordo / alternativa:** a versão "manual" (`docs/` + `HANDOFF.md` no Git) dá 80% do benefício com zero infraestrutura. [C]

## Termos explicados para o PM
- **Hook:** gancho que dispara um script quando algo acontece (início de sessão, chamada de ferramenta).
- **FTS5:** busca de texto completo embutida no SQLite.
- **Fonte da verdade:** o lugar oficial dos dados; o resto é cópia derivada.
- **Idempotente:** rodar de novo não estraga nem duplica.
- **Fixture:** caso de teste preparado com entrada e resultado esperado.

## Ligações
- Memória de Agentes IA (18/05/2026): https://akitaonrails.com/2026/05/18/memoria-agentes-karpathy-llm-wiki-agentmemory/
- Dicas e Toolkit de IA do Akita (24/05/2026): https://akitaonrails.com/2026/05/24/dicas-e-toolkit-de-ia-do-akita-ai-jail-ai-memory-ai-usagebar/
- Terminando a maratona de IA: sucesso ou fracasso? (14/05/2026, fora do lote): https://akitaonrails.com/2026/05/14/terminando-maratona-ia-sucesso-ou-fracasso/
