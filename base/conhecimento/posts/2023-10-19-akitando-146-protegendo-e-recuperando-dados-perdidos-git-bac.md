# [Akitando] #146 - Protegendo e Recuperando Dados Perdidos - Git, Backup, BTRFS

- **Fonte:** https://akitaonrails.com/2023/10/19/akitando-146-protegendo-e-recuperando-dados-perdidos-git-backup-btrfs/ · vídeo https://www.youtube.com/watch?v=yfEhz9poqW8
- **Data:** 19/10/2023 · **Tipo:** transcrição Akitando #146 (tutorial)
- **Situação em 2026:** Atual · as três camadas (Git sempre, snapshots locais, backup externo) seguem valendo; alguns detalhes técnicos de btrfs estão imprecisos (ver Correções) e ele trocou Manjaro por Omarchy em 2025.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Perder dados hoje é culpa de hardware barato ou de erro humano; proteja-se em três camadas: Git em todo projeto (com ou sem GitHub), snapshots locais (btrfs + Timeshift) para acidentes rápidos, e backup externo com histórico contra falha de disco e ransomware.

## Quando a LLM deve consultar este cartão
- Começar qualquer projeto (sempre `git init`).
- GitHub fora do ar e a equipe precisa trocar código.
- Disco não monta, partição corrompida, arquivo apagado por engano.
- Configurar Linux de desenvolvimento (btrfs, Timeshift, Docker, Flatpak).
- Disco cheio "sem motivo" com Docker + snapshots.
- Escolher onde comprar SSD/HD ou como montar backup.

## Regras práticas
1. Todo projeto, até o pessoal, usa Git: `git init`, commits pequenos e frequentes. Git é ferramenta; GitHub é serviço opcional. [A]
2. Faça commit no fim do dia mesmo com código pela metade ("commit feio" > perder o arquivo); depois arrume com `git commit --amend` ou squash no seu branch. Nunca reescreva histórico em `main`. [A]
3. Freelancer com código de cliente: pague um repositório privado (GitHub/GitLab). [A] (Hoje GitHub e GitLab dão repositórios privados de graça. [C])
4. Sem servidor remoto? Use um pendrive/HD como remoto: `git clone --bare . /media/pendrive/projeto.git` e `git remote add origin ...`. [A]
5. GitHub caiu? Sirva o repositório bare por HTTP (`git --bare update-server-info`, ativar o hook `post-update`, `python -m http.server 8000`) e compartilhe por VPN (Tailscale, ZeroTier) ou túnel (ngrok). [A]
6. Disco não monta: pare de mexer; não rode `fdisk`/`mkfs`. Boote por pendrive com Linux live e faça primeiro uma cópia bit a bit com `dd` para outro disco. Só então tente consertar. [A]
7. Em ext4, recupere o superbloco a partir das cópias: liste com `dumpe2fs` (ou `mke2fs -n`, simulação) e rode `fsck -b <bloco>`. Depois copie tudo (rsync) para outro disco e aposente o disco suspeito. [A]
8. Se nada funcionar: TestDisk/PhotoRec (recupera arquivos pelo cabeçalho, sem nomes nem pastas) ou um profissional, se os dados valerem muito. [A]
9. Arquivo apagado não some na hora: desmonte o disco imediatamente para nada gravar por cima. [A]
10. Nunca compre SSD genérico barato (golpes com cartão SD dentro ou capacidade falsa). Compre marcas conhecidas, novas e lacradas, em loja confiável. SD card é só para transporte temporário. [A]
11. Hardware que falhou uma vez vai falhar de novo: troque. [A]
12. Backup mínimo: um HD externo maior que o disco do PC + o app de backup do sistema (Time Machine, Backup do Windows, Déjà Dup no Ubuntu). "Qualquer backup é melhor que nenhum." [A]
13. Contra ransomware, o backup precisa de versões antigas (snapshots); um espelho simples copia os arquivos já criptografados. [A]
14. Em NAS com RAID e btrfs/ZFS, ative o scrubbing periódico (vem desligado); ele detecta e corrige blocos corrompidos usando a cópia redundante. [A]
15. ZFS no notebook: evite, a menos que domine; é para servidor de arquivos (TrueNAS). [A]
16. Com btrfs + Timeshift + Docker: tire `/var/lib/docker` (e `/var/lib/libvirt`) dos snapshots, senão imagens antigas ficam presas e enchem o disco; limpe com `docker system prune` e `docker compose down --rmi all`. [A] (Ver Correções: o jeito certo de excluir é um subvolume separado. [C])
17. Mantenha a máquina de desenvolvimento enxuta: bancos e serviços em Docker Compose por projeto, aplicativos em Flatpak (permissões com Flatseal), experimentos em VM. Menos pacotes = menos atualizações quebrando. [A]
18. Segurança em camadas com contingência: plano A, B, C. Pense que você está sempre inseguro. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Nenhum sistema operacional protege dados muito melhor que outro | Todos têm journaling | 2023 | Sim |
| Manjaro GNOME com btrfs é o melhor equilíbrio para ele | Arch mais estável, btrfs pronto | 2023 | Datado: em 2025 ele passou a usar Omarchy (Arch + Hyprland) [D, pelos cartões de 2025] |
| Não precisa de NixOS | Sistema enxuto já é estável | 2023 | Opinião |
| Dropbox/Drive/OneDrive servem só como backup secundário | Não controla o serviço; restauração ruim | 2023 | Sim |
| Arquivos antigos importantes em M-DISC no cofre | Mídia inorgânica, não oxida | 2023 | Sim, para arquivo de longo prazo |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Git (bare, http, amend, squash) | Versionar e compartilhar | Sempre | — | Todos | Atual |
| ngrok, Tailscale, ZeroTier | Túnel e VPN entre máquinas | Compartilhar sem servidor | — | Todos | Atual |
| `dd`, `lsblk`, `dumpe2fs`, `mke2fs -n`, `fsck -b` | Diagnóstico e recuperação ext4 | Disco corrompido | `fdisk`/`mkfs` no disco ruim | Linux | Atual |
| TestDisk / PhotoRec | Recuperar partições/arquivos | Última tentativa | — | Todos | Atual |
| btrfs | Sistema de arquivos com CoW, snapshots, checksums por bloco | Desktop Linux, NAS | — | Linux | Atual |
| ZFS / TrueNAS | Sistema de arquivos para servidor | NAS dedicado | Notebook de quem não domina | Linux/BSD | Atual |
| Timeshift + grub-btrfs + timeshift-autosnap | Snapshots automáticos e boot em snapshot | Antes de atualizações | Como único backup | Linux | Atual |
| rsync / robocopy | Sincronizar pastas | Backup simples | — | Linux / Windows | Atual |
| Time Machine, Backup do Windows, Déjà Dup | Backup nativo | Todo mundo | — | macOS / Windows / Ubuntu | Atual |
| Synology (Snapshot Replication, Cloud Sync) | NAS com snapshots | Casa/escritório | — | NAS | Atual |
| Flatpak + Flatseal | Apps isolados | Desktop Linux | — | Linux | Atual |
| Docker / Docker Compose | Serviços por projeto | Sempre em dev | — | Todos | Atual |

## Receitas e comandos
```sh
# Repositório Git num pendrive e servido por HTTP
git clone --bare . /media/pendrive/projeto.git
git remote add origin /media/pendrive/projeto.git && git push origin master
cd /media/pendrive/projeto.git && git --bare update-server-info && mv hooks/post-update.sample hooks/post-update
python -m http.server 8000          # outra máquina: git clone http://IP:8000 teste
ngrok http 8000                     # túnel público opcional

# Disco corrompido (ext4)
sudo dd if=/dev/vdb of=~/backup.img bs=4M     # cópia bit a bit ANTES de tudo
sudo dumpe2fs /dev/vdb | grep -i superblock   # ou: sudo mke2fs -n /dev/vdb
sudo fsck -b 32768 /dev/vdb                   # tente cada cópia do superbloco

# btrfs
sudo btrfs filesystem df /
sudo btrfs balance start /
```
- Ubuntu com Timeshift no boot: em `/etc/default/grub`, `GRUB_TIMEOUT_STYLE=menu` e `GRUB_TIMEOUT=5`; depois `sudo update-grub`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM começar um projeto, a primeira coisa é `git init` e um remoto (GitHub privado ou, na falta, um disco externo). [A]
- Se o PM disser "o disco não abre", ele mandaria parar tudo e fazer imagem com `dd` antes de qualquer conserto. [A]
- Se o PM quiser economizar no SSD, ele recusaria para dados de trabalho; genérico só para coisas que se baixam de novo (jogos). [A]
- Se o PM perguntar "preciso de backup se uso Dropbox?", ele diria que sim, com versões e um disco que você controla. [A]
- Se o PC de desenvolvimento for Linux, ele usaria btrfs + snapshots antes de atualizações, e Docker para serviços. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** Git sempre, commits frequentes, `dd` antes de consertar, backup com histórico, scrubbing, desconfiança de hardware barato.
- **Concordo em parte:** o diagnóstico do disco cheio. Apagar snapshots libera espaço de forma assíncrona; o `balance` reorganiza blocos alocados e às vezes é necessário, mas não é o passo obrigatório para "reclamar" snapshots. Use `btrfs filesystem usage` para ver a situação real.
- **Discordo / alternativa:** usar `chattr +C` para "excluir do snapshot" não funciona como ele descreve; o caminho correto é criar subvolumes próprios (ex.: `@docker`, `@var_log`), porque snapshots não entram em subvolumes aninhados. Ganha-se controle real; perde-se um pouco de simplicidade na instalação.

## Correções
| No original | Correto |
|---|---|
| `chattr +C` faz o btrfs "não considerar arquivos para snapshot" | `+C` desliga o copy-on-write (No_COW) para arquivos novos; não exclui de snapshots. Para excluir, use um subvolume separado |
| NTFS e APFS têm checksum no nível do arquivo | NTFS não faz checksum dos dados (o ReFS faz); o APFS faz checksum só dos metadados. Checksum de dados por bloco é recurso de btrfs/ZFS |
| HPFS+ (Mac) | HFS+ |
| Chips de "500MB" vendidos como 1TB | 500 GB vendidos como 1 TB |
| `/dev/vba` | `/dev/vda` |
| `docker compose down rmi --all` | `docker compose down --rmi all -v` (o `-v` remove volumes) |
| Deja Vu (Ubuntu) | Déjà Dup |
| Blu-ray "Millenium Disk" | M-DISC |
| "Apagar snapshots não libera o espaço; precisa de balance" | Ver Leitura crítica: a limpeza é assíncrona; balance é complementar |

## Termos explicados para o PM
- **Repositório bare:** cópia do Git sem arquivos de trabalho, só o histórico; serve de "servidor".
- **Superbloco:** o "índice" do disco que diz onde está cada arquivo.
- **Journaling:** diário de operações que evita corromper arquivos se a luz cair.
- **Copy-on-write (CoW):** gravar mudanças em blocos novos, preservando os antigos (como commits do Git).
- **Snapshot:** foto instantânea do disco num momento, barata porque só guarda o que mudou.
- **Scrubbing:** varredura que confere checksums e conserta blocos com a cópia redundante.
- **RAID:** vários discos trabalhando juntos com redundância.

## Ligações
- [Akitando] #131 - Sua Segurança é uma DROGA (ransomware e backup): https://akitaonrails.com/2022/11/08/akitando-131-sua-seguranca-e-uma-droga-gerenciadores-de-senhas-2fa-encriptacao/
- [Akitando] #137 - Games em Máquina Virtual com GPU Passthrough: https://akitaonrails.com/2023/02/01/akitando-137-games-em-maquina-virtual-com-gpu-passthrough-entendendo-qemu-kvm-libvirt/
- Acessando seu NAS usando iSCSI em vez de SMB: https://akitaonrails.com/2025/04/24/acessando-seu-nas-usando-iscsi-em-vez-de-smb/
