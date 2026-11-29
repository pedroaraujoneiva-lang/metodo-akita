# Como me precaver pros meus agentes não apagarem minhas coisas?

- **Fonte:** https://akitaonrails.com/2026/07/11/como-me-precaver-pros-meus-agentes-nao-apagarem-minhas-coisas/
- **Data:** 11/07/2026 · **Tipo:** tutorial + ensaio
- **Situação em 2026:** Atual · é a política de segurança dele para rodar agentes em modo autônomo; ferramentas (BTRFS, restic, ai-jail, Ansible, K8s) são atuais.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Ele roda agentes em "YOLO mode" há meses sem acidente, mas não confia: transforma desconfiança em engenharia com camadas (sandbox ai-jail, snapshots BTRFS, backup externo restic, infraestrutura como código, agente nunca em produção, monitoramento).

## Quando a LLM deve consultar este cartão
- Antes de rodar comandos destrutivos (rm, rsync --delete, mudança de sistema) ou sessão autônoma longa.
- PM pergunta se é seguro deixar o agente "fazer sozinho".
- Configurar a máquina de desenvolvimento do PM (backup, snapshots).
- Qualquer tarefa que toque servidor, banco de produção, deploy ou infraestrutura.
- PM pede "roda esse SQL/comando no servidor".

## Regras práticas
1. Agente de IA nunca tem acesso a produção: nada de SSH, credencial de banco ou token de admin de produção. [A]
2. Em staging, o agente pode agir, mas sem comandos avulsos ("roda apt install aí"): ele escreve receitas reproduzíveis e versionadas (Ansible, Terraform, manifestos Kubernetes, Helm), aplica em staging, testa e itera. [A]
3. Quem promove para produção é um humano (PR revisado num fluxo GitOps ou `kubectl apply` consciente), monitorando. "O dedo que aperta o botão de produção tem CPF." [A]
4. SQL de manutenção em produção vira migration versionada, roda em staging, é validada e só então vai no deploy normal; nunca o agente escreve e executa direto. [A]
5. Não rode em produção nada de que você não consegue se recuperar: backups testados com restore ensaiado e monitoramento são pré-requisitos de "produção". [A]
6. Em sessões suspeitas (scripts de sistema, horas sem supervisão mexendo em arquivos), rode o agente dentro de sandbox (ai-jail): só o diretório do projeto é real; `~/.ssh`, `~/.gnupg`, `~/.aws` e navegadores ficam fora. [A]
7. Use filesystem com snapshots: BTRFS (Linux) com Timeshift/snapper agendados + grub-btrfs para dar boot num snapshot; APFS + Time Machine/`tmutil localsnapshot` (macOS). No Windows, backup externo é obrigatório (VSS é fraco). [A]
8. Snapshot mora no mesmo disco: tenha backup externo (NAS/HD) diário, com deduplicação, criptografia e retenção (restic). [A]
9. Peça receitas idempotentes: "escreva a receita Ansible idempotente que instala e configura X, rode, verifique e corrija até passar". [A]
10. Prompts vagos ("limpa isso", "resolve") são a causa provável de agente destrutivo: defina o que é lixo, dê contexto e escopo. [A]
11. Automatize manutenção (timers systemd: backup, scrub, trim, limpeza de cache) e monitore com um painel que muda de cor quando algo atrasa. [A]
12. A pergunta certa não é "em quem confio", é "por que um único comando errado causa perda irrecuperável aqui?". [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Em 5 meses de YOLO mode, zero acidentes | ~40 repositórios, 500 mil+ linhas | fev-jul/2026 | Experiência dele |
| Agente destrutivo geralmente = prompt ruim | instrução vaga, sem definir escopo | — | Opinião (casos com bug do modelo existem, ex. `$HOME` mal expandido) |
| BTRFS > EXT4 no desktop | CoW, checksums, compressão, subvolumes, snapshots baratos | defende desde 2023 | Sim |
| restic é a melhor ferramenta de backup para isso | dedup, criptografia, incremental, restore simples | — | Sim |
| Isolar ambientes (jogos, LLM local) em distrobox | não misturar pacotes com o ambiente de desenvolvimento | — | Sim |
| Agente é só o "mensageiro" de uma vulnerabilidade antiga | disco ruim ou ransomware causariam o mesmo | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| YOLO mode (`--dangerously-skip-permissions`, `--yolo`) | Agente sem pedir permissão | Com camadas de proteção | Sem backup/sandbox | Claude Code, Codex, OpenCode | Atual |
| ai-jail | Sandbox para agentes (bwrap no Linux, sandbox-exec no macOS) | Sessões arriscadas | — | Linux, macOS; `yay -S ai-jail-bin`, `brew`, `cargo install ai-jail` | Atual |
| BTRFS + Timeshift / snapper + grub-btrfs | Snapshots e boot de recuperação | Desktop Linux | — | Linux | Atual |
| APFS + Time Machine | Snapshots locais | Mac | — | macOS | Atual |
| restic | Backup externo | Sempre | — | Linux/macOS/Windows | Atual |
| Synology NAS via NFS | Destino de backup | Casa/escritório | — | Rede local | Atual |
| Ansible | Receitas idempotentes de máquina | Infra reproduzível | — | — | Atual |
| Kubernetes, Helm, Terraform, GitOps | Infra de produção | Empresas | — | — | Atual |
| distrobox | Containers integrados ao desktop | Isolar ambientes | — | Linux (podman/docker) | Atual |
| Prometheus, Grafana, Alertmanager | Monitoramento | Produção | — | — | Atual |
| clock-tui (`tclock-system-health`) | Painel caseiro de saúde | PC pessoal | — | Linux/AUR | Atual |

## Receitas e comandos
```bash
# ai-jail
cd ~/Projects/meu-app && ai-jail claude      # ou: ai-jail codex / ai-jail --dry-run claude
# snapshot antes de soltar o agente
sudo timeshift --create --comments "antes de soltar o agente"
sudo snapper -c home create-config /home && sudo systemctl enable --now snapper-timeline.timer
tmutil localsnapshot                          # macOS
# restic
restic init --repo /mnt/nas/desktop-backup
restic -r /mnt/nas/desktop-backup backup ~ /mnt/data/Projects --exclude-file=~/.config/restic/excludes --exclude-caches
restic -r /mnt/nas/desktop-backup forget --keep-daily 7 --keep-weekly 4 --keep-monthly 6 --keep-yearly 1 --prune
restic -r /mnt/nas/desktop-backup restore latest --target /tmp/recuperado --include /caminho/projeto
```
- Excluir do backup: `node_modules`, `target/`, `__pycache__`. Retenção dele: 7 diários, 4 semanais, 6 mensais, 1 anual, às 3h via timer systemd. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "conecta no banco de produção e corrige esse dado", ele recusaria e faria uma migration testada em staging. [A]
- Se a tarefa for instalar/configurar algo numa máquina, ele faria uma receita Ansible versionada, não comandos soltos. [A]
- Antes de uma sessão autônoma longa e arriscada: snapshot + sandbox. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** todas as camadas; agente fora de produção é regra de ouro.
- **Concordo em parte:** "a culpa é do prompt": os casos citados incluem bug do próprio modelo (expansão errada de `$HOME`); a defesa em camadas vale justamente porque não é só prompt. [C]
- **Discordo / alternativa:** para o PM iniciante no Windows, o mais simples é backup automático externo (restic ou o backup do próprio sistema) + agente rodando dentro de WSL/container. [C]

## Termos explicados para o PM
- **YOLO mode:** modo em que o agente executa comandos sem pedir permissão.
- **Sandbox:** "jaula" que limita o que o programa enxerga e pode alterar.
- **Snapshot:** foto instantânea do disco para voltar no tempo.
- **Copy-on-write:** técnica que grava a versão nova em outro lugar, preservando a antiga.
- **Staging:** cópia do ambiente de produção para testar antes.
- **Idempotente:** rodar duas vezes dá o mesmo resultado que rodar uma.
- **Migration:** mudança de banco de dados escrita como código versionado.
- **GitOps:** produção muda só via mudanças revisadas no git.

## Ligações
- Akitando #146 Protegendo e recuperando dados: https://akitaonrails.com/2023/10/19/akitando-146-protegendo-e-recuperando-dados-perdidos-git-backup-btrfs/
- NAS Synology com NFS: https://akitaonrails.com/2025/04/17/configurando-meu-nas-synology-com-nfs-no-linux/
- Cartão 2026-07-25 (AI-Jail update).
