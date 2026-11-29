# ai-jail: Sandbox para Agentes de IA — De Shell Script a Ferramenta Real

- **Fonte:** https://akitaonrails.com/2026/03/01/ai-jail-sandbox-para-agentes-de-ia-de-shell-script-a-ferramenta-real/
- **Data:** 01/03/2026 · **Tipo:** tutorial (ferramenta própria, segurança de agentes)
- **Situação em 2026:** Atual · é a base da segurança do fluxo dele com agentes; ele ainda a recomenda no toolkit de maio/2026. Versões e flags podem ter mudado; confira o README.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Rode todo agente de código dentro de um sandbox que só deixa escrever no diretório do projeto e esconde credenciais; somado a Git sem permissão de push e, se quiser, um sistema operacional imutável, o risco fica baixo.

## Quando a LLM deve consultar este cartão
- Configurar o ambiente de trabalho com agentes (Claude Code, Codex, OpenCode, Crush) na máquina do PM.
- O PM quer usar `--dangerously-skip-permissions` / modo YOLO.
- Decidir entre ai-jail, sandbox nativo do Claude Code, Dev Containers, Docker Sandboxes.
- Rodar código ou agente em projeto de terceiros não confiável.
- Definir lista de comandos permitidos/proibidos para o agente.

## Regras práticas
1. Nunca rode agente com permissões puladas (`--dangerously-skip-permissions`) fora de um sandbox; esse modo é para CI ou VM descartável. [A]
2. O motivo não é só o agente errar: ataques de cadeia de suprimentos (pacote npm/PyPI/RubyGems comprometido com script de pós-instalação) podem roubar `~/.aws`, `~/.ssh`, chaves e senhas do navegador. [A]
3. Sandbox certo: só o diretório do projeto com escrita; `$HOME` vazio (tmpfs) com dotfiles das ferramentas por cima; `.ssh`, `.gnupg`, `.aws`, dados de navegador e gerenciador de senha invisíveis. [A]
4. Permissões do agente: permitir leitura e build (git status/diff/log, ls, grep, cargo, npm, python, docker compose); negar `rm -rf`, `sudo`, `chmod 777`, `git push --force`; perguntar antes de `git push`, `rm`, `docker run`. [A]
5. Git com remote e sem push automático é a rede de segurança do código: o pior caso é `git checkout .` ou clonar de novo. [A]
6. Para código de terceiros não confiável, use modo lockdown (projeto só leitura, sem rede, sem GPU/Docker/display, ambiente limpo). [A]
7. Prefira um sandbox agnóstico de ferramenta, com config versionada no repositório (`.ai-jail`), para o time inteiro herdar a mesma política. [A]
8. O sandbox nativo do Claude Code (`/sandbox`) usa o mesmo stack, mas tem escape (`dangerouslyDisableSandbox`) ligado por padrão; desligue com `"allowUnsandboxedCommands": false` ou use ai-jail por fora. As duas camadas podem ser somadas. [A]
9. Use `--dry-run --verbose` para auditar o que o sandbox monta antes de confiar. [A]
10. Dev Container resolve ambiente reproduzível; ai-jail resolve restrição de acesso com startup instantâneo. Escolha conforme a necessidade, ou combine. [A]
11. Camadas: OS imutável (sistema) + ai-jail (sessão) + Git (código). Nenhuma é perfeita sozinha. [A]
12. Em ferramentas com arquivo de config, nunca remova nem renomeie campos; campos novos com default; teste formatos antigos. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Bubblewrap é a melhor base no Linux | Sem root, usado pelo Flatpak, pequeno, em toda distro | mar/2026 | Sim |
| Firejail não serve | Depende de setuid root | mar/2026 | Sim |
| Landlock complementa o bwrap | Fecha escapes por /proc e symlinks | v0.4.0, mar/2026 | Sim |
| Windows nativo não terá suporte | Não há primitivas equivalentes; use WSL 2 | mar/2026 | Sim |
| macOS via `sandbox-exec` é aproximado | API depreciada, não restringe GPU/display | mar/2026 | Sim; risco de a Apple remover [A] |
| Rede: proxy por domínio (Claude) é mais granular; cortar tudo (lockdown) é mais simples | — | mar/2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ai-jail | Sandbox para qualquer agente | Sempre que rodar agente localmente | Dentro de Docker (não foi feito para isso) | Linux, macOS; Windows só via WSL 2 | Atual |
| bubblewrap (bwrap) | Namespaces sem root | Base do sandbox no Linux | — | Linux | Atual |
| Landlock | Controle de acesso no kernel | Kernel 5.13+ (ABI V3 em 6.2+) | Se quebrar alguma ferramenta: `--no-landlock` | Linux | Atual |
| sandbox-exec (SBPL) | Sandbox no macOS | macOS | — | macOS | Depreciado pela Apple, ainda funciona |
| Claude Code `/sandbox` | Sandbox nativo (desde out/2025) | Filtrar rede por domínio | Confiar no padrão com escape ligado | Linux/macOS | Atual |
| Dev Containers / Docker Sandboxes (microVM Firecracker) | Ambiente isolado completo | Time precisa de ambiente idêntico, CI | GPU/Wayland chatos, startup lento | Docker | Atual |
| Fedora Silverblue, NixOS, openSUSE Aeon | OS imutável | Camada extra de segurança | Curva do NixOS | Linux | Atual |
| Firejail, nsjail, minijail, systemd-nspawn | Alternativas | — | Descartadas por setuid/complexidade/root | Linux | — |

## Receitas e comandos
```bash
brew tap akitaonrails/tap && brew install ai-jail   # ou: cargo install ai-jail
sudo pacman -S bubblewrap                           # Linux (apt/dnf em outras)
cd ~/Projects/meu-app && ai-jail claude             # ou codex, opencode, bash
ai-jail --rw-map ~/Projects/shared-lib claude       # pasta extra com escrita
ai-jail --map /opt/datasets claude                  # pasta extra só leitura
ai-jail --dry-run --verbose claude                  # ver o que será montado
ai-jail --lockdown bash                             # modo paranoico
ai-jail --bootstrap                                 # gera permissões p/ Claude, Codex, OpenCode
```
- `.ai-jail` (TOML) é criado no projeto e pode ser comitado. [A]
- Versão citada: v0.4.0 (mar/2026). Confira a atual. [D]

## Como o Akita decidiria (heurísticas)
- Se o PM quiser deixar o agente trabalhar sem pedir permissão a cada passo, ele aceitaria, mas só dentro do ai-jail e sem push automático. [A]
- Se o PM estiver no Windows, ele mandaria usar WSL 2 com o projeto dentro do lado Linux. [A]
- Se for auditar um repositório desconhecido, `--lockdown`. [A]
- Se o time precisar de ambiente idêntico, Dev Container, possivelmente com ai-jail dentro. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** sandbox + Git sem push automático é o mínimo responsável para rodar agentes autônomos.
- **Concordo em parte:** no macOS a proteção é parcial e depende de API depreciada; vale somar com o sandbox nativo da ferramenta. [D]
- **Discordo / alternativa:** para o PM (não dev), Dev Container ou um ambiente na nuvem pode ser mais simples de manter que ajustar bwrap; troca reprodutibilidade e simplicidade por startup mais lento. [C]

## Termos explicados para o PM
- **Sandbox:** "caixa de areia": o programa roda num espaço fechado, sem ver o resto do computador.
- **Supply-chain attack:** ataque que entra por uma biblioteca de terceiros que seu projeto instala.
- **Namespace:** recurso do Linux que dá a um processo uma visão própria e limitada do sistema.
- **tmpfs:** pasta que vive só na memória e some ao fechar.
- **setuid root:** programa que roda com poder de administrador; perigoso se tiver falha.
- **OS imutável:** sistema cuja base não pode ser alterada; atualizações são tudo ou nada, com volta fácil.

## Ligações
- AI Agents: Garantindo a Proteção do seu Sistema (10/01/2026, fora do lote): https://akitaonrails.com/2026/01/10/ai-agents-garantindo-a-protecao-do-seu-sistema/
- Dicas e Toolkit de IA do Akita (24/05/2026): https://akitaonrails.com/2026/05/24/dicas-e-toolkit-de-ia-do-akita-ai-jail-ai-memory-ai-usagebar/
