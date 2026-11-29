# Usuários Linux: sempre escolham BTRFS, não EXT4

- **Fonte:** https://akitaonrails.com/2026/10/12/usuarios-linux-sempre-escolham-btrfs-nao-ext4/
- **Data:** 12/10/2026 · **Tipo:** ensaio técnico / guia
- **Situação em 2026:** Atual · posição mais recente dele sobre filesystem; substitui o "na dúvida, ext4" de 2022 (Slackware #128).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Em Linux de uso pessoal, use btrfs: copy-on-write, checksums, snapshots baratos com boot de rollback, subvolumes, compressão zstd (15–45% de disco grátis) e reflinks; ZFS só para NAS grande com RAM sobrando; e, na era dos agentes de IA, automatize a limpeza de builds/caches e faça backup de verdade com restic, porque snapshot não é backup.

## Quando a LLM deve consultar este cartão
- Escolher filesystem ao instalar Linux (desktop, notebook, homelab, NAS).
- Configurar snapshots/rollback, compressão, subvolumes, scrub.
- Disco enchendo por builds (Rust `target/`), Docker, caches de IA, worktrees de agentes.
- Configurar backup com restic (retenção, exclusões, bancos).
- Escrever regras de limpeza para agentes de IA em AGENTS.md/CLAUDE.md.

## Regras práticas
1. Linux novo: btrfs, não ext4. ext4 não tem snapshot, checksum de dados, CoW nem compressão; até NTFS e APFS protegem melhor. [A]
2. NAS grande e sério com RAM: ZFS. Todo o resto (desktop, notebook, homelab, NAS pequeno/médio): btrfs. [A]
3. Snapshots antes de cada atualização, publicados como entradas de boot (snapper + limine-snapper-sync no Omarchy, ou Timeshift + grub-btrfs); kernel quebrou → boote no snapshot. Reserve ESP maior que 1 GB (cada entrada leva um kernel). [A]
4. Em sistema transacional (MicroOS), `transactional-update rollback`; atenção: o `/etc` volta junto, confira configurações depois. [A]
5. Use subvolumes para separar o que não precisa de snapshot (caches, Docker, modelos); snapshot não é recursivo, então subvolume filho fica fora. [A]
6. Desligue CoW (`chattr +C` no diretório, antes de criar os arquivos) para imagens de VM e bancos com escrita aleatória intensa. [A]
7. Monte com `compress=zstd:1`: pouco custo de CPU; o btrfs grava cru o que não comprime. [A]
8. Use reflinks (`cp --reflink=auto`) para cópias grandes; dedup retroativo com duperemove/bees (btrfs não tem dedup online como o ZFS). [A]
9. Metadados em DUP mesmo com um disco e scrub mensal; contador de `btrfs device stats` diferente de zero = trocar o disco. [A]
10. Snapshot prende blocos de arquivos apagados: retenção automática; se o espaço não volta, `btrfs balance start -dusage=50` (monitorar, não agendar balance cego). [A]
11. Automatize a faxina: apagar `target/` de projetos parados (cargo-clean-all; cargo-sweep está sem mantenedor), limpar cache de pacotes, podar build cache do Docker velho (nunca imagens/volumes sem inventário). Rode com Nice/I/O idle num timer. [A]
12. Instrua os agentes: nunca limpezas amplas (`docker system prune`) sem autorização após inventário; remover só o temporário que a tarefa criou; `cargo clean` em cada worktree após release. [A]
13. Snapshot mora no mesmo disco: backup de verdade com restic (deduplicado, criptografado, versionado), `pg_dump` antes de bancos, senha fora da máquina, `restic check` periódico. [A]
14. Exclua do backup o que se regenera (caches de modelo, métricas, índices reconstruíveis, `node_modules`, `target/`); globs de exclusão entre aspas no bash. [A]
15. Retenção do restic: níveis se sobrepõem; para "ontem + 2 diários + 2 semanais + 1 mensal" use `--keep-daily 3 --keep-weekly 3 --keep-monthly 2`. `forget` só com `--prune` libera espaço. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Para máquina Linux pessoal, não é nem discussão": btrfs | Snapshots, checksums, compressão | 2026 | Posição atual |
| ext4 "teve seus 15 anos de reinado merecido" | Parou em 2008 | 2026 | Opinião |
| Synology btrfs sobreviveu com dois discos fora e snapshots salvaram 11 álbuns apagados | Experiência | 2026 | Relato |
| restic é o melhor backup do Linux hoje | Chunking por conteúdo, criptografia | 2026 | Opinião (borg/kopia são alternativas [C]) |
| Rust é o maior poluidor de disco do mundo dev | 920 GiB de `target/` | 2026 | Medição dele |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| btrfs | FS com CoW, snapshots, compressão | Uso pessoal, homelab, NAS médio | RAID5/6 do btrfs (ainda com ressalvas de "write hole") [C] | Linux | Atual |
| ext4 | FS clássico | Casos simples, compatibilidade | Quando quer snapshots/integridade | Linux | Atual |
| ZFS | FS/volume com integridade | NAS grande | Pouca RAM | Linux/FreeBSD | Atual |
| snapper, limine-snapper-sync, Timeshift, grub-btrfs | Snapshots e boot | Desktop | — | Linux | Atual |
| openSUSE MicroOS (transactional-update) | SO transacional | Servidor | — | Linux | Atual |
| duperemove, bees | Dedup offline | Muitos arquivos repetidos | — | Linux | Atual |
| cargo-clean-all (cargo-sweep) | Limpar builds Rust | Projetos Rust | cargo-sweep sem mantenedor | Todos | Atual |
| restic | Backup | Sempre | — | Todos | Atual |

## Receitas e comandos
```bash
# fstab: ... btrfs rw,noatime,compress=zstd:1,space_cache=v2,subvol=/@home 0 0
chattr +C /var/lib/libvirt/images          # antes de criar as imagens
cp --reflink=auto grande.img copia.img
sudo btrfs scrub start /                     # mensal
sudo btrfs device stats /
sudo btrfs balance start -dusage=50 /        # quando o não-alocado aperta
sudo transactional-update rollback           # MicroOS
cargo clean-all --keep-days 7 ~
restic forget --keep-daily 3 --keep-weekly 3 --keep-monthly 2 --prune
restic check
```

## Como o Akita decidiria (heurísticas)
- Se o PM vai instalar Linux, btrfs com snapshots e compressão, e backup restic para fora da máquina. [A]
- Se o PM vai trabalhar com agentes de IA em projeto grande, ele colocaria regras de limpeza no AGENTS.md e um timer de faxina. [A]
- Se o disco encheu, ele mediria o que ocupa (target, Docker, caches) antes de apagar, e apagaria por lista exata. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** btrfs no desktop com snapshots + backup externo; limpeza automatizada; instruções aos agentes.
- **Concordo em parte:** "sempre" é forte: para VMs, bancos pesados ou quem não vai configurar retenção/scrub, ext4/XFS continua uma escolha simples e válida. E o modo RAID5/6 do btrfs ainda não é recomendado para dados críticos. [C]
- **Discordo / alternativa:** nada central.

## Correções
| No original | Correto |
|---|---|
| Em 2022 (#128) ele recomendava "na dúvida, escolha ext4" | Posição revista aqui: btrfs (ver "Evolução das opiniões" no tema) [D] |

## Termos explicados para o PM
- **Filesystem:** o jeito como o disco organiza arquivos e pastas.
- **Copy-on-write:** nunca escreve por cima; grava a versão nova ao lado e troca o ponteiro.
- **Checksum:** número de conferência que acusa dado corrompido.
- **Scrub:** varredura que relê tudo conferindo os checksums.
- **Reflink:** cópia instantânea que compartilha os blocos até alguém alterar.
- **restic:** programa de backup incremental e criptografado.

## Ligações
- Desastre no meu NAS (2026)
- Instalando Omarchy 2.0 do Zero (2025) · Omarchy 2.0 - Instale com a ISO (2025)
- [Akitando #128] Slackware (ext4 em 2022) · [Akitando #99] Armazenamento (2021)
