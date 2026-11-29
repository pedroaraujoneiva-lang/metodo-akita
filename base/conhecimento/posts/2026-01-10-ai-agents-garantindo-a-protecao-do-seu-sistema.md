# AI Agents: Garantindo a Proteção do seu Sistema

- **Fonte:** https://akitaonrails.com/2026/01/10/ai-agents-garantindo-a-protecao-do-seu-sistema/
- **Data:** 10/01/2026 · **Tipo:** tutorial (segurança)
- **Situação em 2026:** Atual · isolar agentes com sandbox e configurar permissões é prática recomendada em 2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Rode agentes de código dentro de um "jail" (Bubblewrap) onde só o diretório do projeto é gravável e dados sensíveis ficam invisíveis, e configure permissões do agente (allow/ask/deny) para não aprovar tudo nem cair em "roda o que quiser".

## Quando a LLM deve consultar este cartão
- Antes de rodar qualquer agente (Claude Code, Crush, OpenCode, Codex) na máquina do PM.
- Configurar permissões do Claude Code (`settings.json`).
- Avaliar risco de supply-chain e de comandos destrutivos.

## Regras práticas
1. Parta do princípio de que todo software é inseguro até prova em contrário, inclusive open source (ataques de supply-chain em pacotes NPM acontecem). Restrinja ao máximo. [A]
2. Rode o agente num sandbox: sistema somente leitura, só o projeto com escrita, `$HOME` temporário, namespaces isolados (`--unshare-pid/uts/ipc`), `--die-with-parent`. [A]
3. Nunca monte no sandbox diretórios sensíveis: `.gnupg`, `.aws`, perfis de navegador, gerenciadores de senha (Bitwarden), caches de navegador. Esconda subpastas sensíveis com `tmpfs`. [A]
4. Monte com escrita só o que o agente precisa (`~/.claude`, `~/.codex`, `~/.crush`, caches de build); o resto somente leitura. [A]
5. Seu código deve estar no Git (remoto) para poder reverter qualquer estrago dentro do projeto. [A]
6. Não use o modo "pular todas as permissões" do agente; em vez disso, libere comandos de leitura e build e bloqueie os perigosos. [A]
7. No Claude Code, a política dele: **allow** para git de rotina (add, commit, status, diff, log, branch, checkout, fetch, pull, merge), leitura (ls, find, grep, cat), gerenciadores de pacote e build (npm, bundle, rails, go, cargo, python, make), `docker compose`, `gh`, `curl`, WebSearch/WebFetch; **ask** para `git push`, `git rebase`, apagar branch, `rm`, `kamal` (deploy), `docker run/exec/stop`; **deny** para `rm -rf`, `rm -r`, `sudo`, `chmod 777`, `git reset --hard`, `git clean`, `git push --force`, `docker rm/rmi/system prune`. Modo padrão `acceptEdits`. [A]
8. Use o mesmo jail para qualquer comando suspeito, não só agentes; o que for muito suspeito, rode numa VM. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Claude Code é o agente que ele mais usa | — | Jan/2026 | Sim |
| Agente pode commitar (git add/commit liberados) mas push/deploy pedem confirmação | settings.json | Jan/2026 | Mudança em relação a 2025, quando exigia auto-commit desligado [D] |
| "alwaysThinkingEnabled": true | settings.json | Jan/2026 | Mudança em relação a maio/2025 ("desligue o thinking") [D] |
| Plugins de LSP (gopls, typescript, pyright, rust-analyzer) e PR review ativados | settings.json | Jan/2026 | Atual |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Bubblewrap (`bwrap`) | Sandbox de processos (base do Flatpak) | Rodar agentes e comandos suspeitos | — | Linux | Atual |
| Script `ai-jail` (dele) | Jail pronto com deny-list, GPU, Docker, display | Agentes no Linux | — | Linux (Omarchy, mise) | Atual |
| Claude Code `~/.claude/settings.json` | Permissões, plugins, thinking | Sempre | — | Multiplataforma | Atual |
| mise | Gerenciar versões de ferramentas dentro do jail | — | — | Linux/macOS | Atual |
| Docker/Podman, VM | Isolamento maior | Código muito suspeito | — | — | Atual |

## Receitas e comandos
```bash
bwrap --ro-bind /usr /usr --ro-bind /bin /bin --ro-bind /lib /lib --ro-bind /lib64 /lib64 \
      --dev /dev --proc /proc --bind $(pwd) $(pwd) --chdir $(pwd) --unshare-all --share-net bash
chmod +x ~/.local/bin/ai-jail && ~/.local/bin/ai-jail claude    # ou crush, opencode, bash
ai-jail --map /caminho/extra --rw-map /outro/caminho crush
```
O script completo está no post (deny-lists `DOTDIR_DENY`, `CONFIG_DENY`, `CACHE_DENY`; `DOTDIR_RW`; GPU, socket Docker, X11/Wayland).

## Como o Akita decidiria (heurísticas)
- Se o PM quiser "deixar o agente rodar sozinho sem ficar aprovando", ele faria sandbox + lista de permissões, nunca o modo sem permissões. [A]
- Se um agente precisar de acesso a algo fora do projeto, ele mapearia só aquele caminho, de preferência somente leitura. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** isolamento, deny-list de segredos, permissões granulares.
- **Concordo em parte:** liberar o socket do Docker dentro do jail dá ao agente poder equivalente a root na máquina (pode montar qualquer pasta num container); só faça se precisar, e o próprio Akita deixa `docker run` em "ask" [C].
- **Discordo / alternativa:** `--share-net` deixa a rede aberta; o jail protege o disco, não impede vazamento de dados do projeto para a internet. Em macOS/Windows, use os sandboxes nativos dos agentes ou containers [C].

## Termos explicados para o PM
- **Sandbox / jail:** "cela" onde o programa só enxerga o que você deixou.
- **Supply-chain attack:** invasão por uma biblioteca de terceiros que seu software usa.
- **allow / ask / deny:** liberar sempre / perguntar / proibir um comando.

## Ligações
- Omarchy 3 - Crush · https://akitaonrails.com/2026/01/09/omarchy-3-um-dos-melhores-agentes-pra-programacao-crush/
- [Akitando #139] Entendendo como containers funcionam · https://akitaonrails.com/2023/03/02/akitando-139-entendendo-como-containers-funcionam/
