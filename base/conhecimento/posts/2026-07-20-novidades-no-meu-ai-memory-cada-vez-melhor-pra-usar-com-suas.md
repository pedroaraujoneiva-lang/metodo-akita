# Novidades no meu AI-MEMORY: cada vez melhor pra usar com suas IAs

- **Fonte:** https://akitaonrails.com/2026/07/20/novidades-no-meu-ai-memory-cada-vez-melhor-pra-usar-com-suas-ias/
- **Data:** 20/07/2026 · **Tipo:** post (ferramenta + fluxo de trabalho)
- **Situação em 2026:** Atual · descreve o fluxo diário dele (ai-jail + ai-memory run + YOLO + ai-usagebar); a 2.0 (set/2026) evoluiu a ferramenta.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
A sessão do agente guarda o porquê do código (tentativas, bugs, mudanças de ideia) e não pode ficar presa a um provedor: `ai-memory run` mantém uma "workstream" que atravessa Claude Code, Codex, OpenCode e outros, e o fluxo dele vira `ai-jail ai-memory run <harness> --yolo`.

## Quando a LLM deve consultar este cartão
- Trocar de agente/modelo no meio de um trabalho (limite de plano, preço, qualidade).
- Configurar o ambiente de agentes do PM (sandbox, memória, monitor de uso).
- Decidir o que vai em CLAUDE.md/AGENTS.md vs em skills.
- Proteger arquivos privados de serem capturados pela memória.

## Regras práticas
1. Fique independente dos provedores: modelo e harness são substituíveis; a memória e a sessão do projeto são suas. "LLM e assinatura eu alugo; a sessão fica comigo." [A]
2. Ao trocar de harness, não cole a sessão inteira no prompt: entregue só o delta recente com tamanho limitado e deixe o histórico completo pesquisável. [A]
3. Ledger de sessão é evidência; wiki é conhecimento organizado. Decisões, regras, procedimentos e armadilhas de longo prazo continuam em páginas markdown consolidadas. [A]
4. Handoff (resumo de passagem) é compressão com perda; quando algo antigo voltar a importar, busque no histórico (`ai-memory workstream-search "por que desistimos do Redis"`). [A]
5. Abra uma linha de trabalho separada para investigações paralelas (`--new investigar-race`) para não contaminar a principal. [A]
6. Mantenha CLAUDE.md/AGENTS.md pequenos (roteamento) e mova instruções detalhadas para Agent Skills gerenciadas e atualizáveis num lugar só; evita drift de prompts copiados em 40 repositórios. [A]
7. Briefing automático no início da sessão (regras, páginas fixadas, recentes) é útil, mas opt-in: consome contexto em todo início. [A]
8. Preferências pessoais globais ficam num escopo global; busca entre projetos só quando necessário (busca global à toa traz ruído). [A]
9. Exclua caminhos privados da captura antes de sair da máquina (`ignore_paths`); não venda garantia falsa (não é DLP). [A]
10. Ordem certa: `ai-jail` por fora (sandbox para launcher e filho), `ai-memory run` por dentro, `--yolo` no harness. YOLO só com contenção. [A]
11. Monitore uso das assinaturas pelo ritmo (percentual gasto vs tempo decorrido da janela), não pelo percentual bruto; use a assinatura que ainda tem espaço. [A]
12. Seja explícito sobre o que é suportado e o que é perdido (anotação de perda em vez de fingir que importou tudo). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| A sessão faz parte do projeto | código é o que sobreviveu; a sessão explica por quê | — | Sim |
| Não converter formatos de sessão entre harnesses | frágil, quebra a cada atualização; cada um mantém sua sessão nativa | — | Sim |
| Providers mudam limite, preço, modelo a qualquer hora | um agente bom esta semana pode ser insuportável na próxima | — | Sim |
| Fluxo favorito: `ai-jail ai-memory run codex --yolo` | fluidez sem dar o home de presente | jul/2026 | Atual |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ai-memory 1.17 (`run`, workstreams) | Continuidade entre harnesses + memória | Projetos longos multiagente | — | Claude Code, Codex, OpenCode, Pi, Crush, OMP | Atual (2.0 depois) |
| ai-jail 1.15 | Sandbox | Com YOLO | — | Linux/macOS | Atual |
| ai-usagebar 0.14 | Uso/saldo de 11 provedores; contexto do Claude Code | Gerir várias assinaturas | — | Waybar, TUI, menu bar macOS, extensão GNOME | Atual |
| Agent Skills | Instruções empacotadas | Protocolos detalhados | — | — | Atual |
| Formatos de sessão | Claude Code/Codex: JSONL; OpenCode: SQLite | — | — | — | Atual |

## Receitas e comandos
```bash
ai-memory run claude            # trabalha e sai normalmente
ai-memory run codex --yolo      # continua a mesma linha no Codex
ai-memory run claude --model opus
ai-memory run                   # escolhe o harness certo sozinho
ai-memory run --new investigar-race claude
ai-memory run --workstream investigar-race codex
ai-memory workstream-search --limit 50 --json "migration que falhou"
ai-memory install-instructions
ai-memory install-hooks --agent claude-code --apply   # idem codex, opencode
ai-jail ai-memory run --yolo
```
```toml
[briefing]
inject_on_session_start = "true"
max_chars = 4000

[recall]
default_global = "true"     # só em meta-repos

[capture]
ignore_paths = ["private/**", "~/personal-notes/**"]
```

## Como o Akita decidiria (heurísticas)
- Se o plano de um provedor acabar no meio do trabalho, troque de harness sem perder o contexto. [A]
- Se o PM quiser "colar tudo da conversa anterior" no novo agente, entregue um delta curto e deixe o resto pesquisável. [A]
- Se for adicionar regras ao agente, ponha pouco no arquivo fixo e o detalhe em skills. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** independência do provedor; delta limitado; separar evidência de conhecimento.
- **Concordo em parte:** para o PM iniciante, instalar ai-memory + ai-jail é configuração extra; começar com um bom AGENTS.md e snapshots/backup pode bastar. [C]
- **Discordo / alternativa:** nada.

## Termos explicados para o PM
- **Workstream:** linha de trabalho contínua que atravessa várias ferramentas.
- **Ledger:** registro histórico, só de acréscimo.
- **Lease:** "trava" temporária para dois processos não escreverem ao mesmo tempo.
- **Drift:** cópias de uma instrução que vão ficando diferentes com o tempo.
- **DLP:** prevenção de vazamento de dados.
- **JSONL:** arquivo com um objeto JSON por linha.

## Ligações
- Cartões 2026-06-16 (memória/Hermes), 2026-07-11 (precauções), 2026-07-25 (ai-jail update), 2026-09-02 (2.0).
- ai-usagebar: https://akitaonrails.com/2026/05/24/criei-widget-waybar-omarchy-monitorar-uso-llms-ai-usagebar/
