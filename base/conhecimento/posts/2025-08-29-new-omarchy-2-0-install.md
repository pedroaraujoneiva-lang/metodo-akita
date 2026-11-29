# Instalando Omarchy 2.0 do Zero - Anotações Pessoais

- **Fonte:** https://akitaonrails.com/2025/08/29/new-omarchy-2-0-install/
- **Data:** 29/08/2025 · **Tipo:** tutorial / anotação pessoal
- **Situação em 2026:** Atual · é o setup de referência do Akita a partir de 2025 (Arch + Omarchy/Hyprland + btrfs + snapshots + mise + LazyVim + Docker). Detalhes de comandos podem mudar com versões do Omarchy (3.x em 2026).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Depois de 10 anos de Manjaro, ele reinstala do zero: Arch pelo `archinstall` (com btrfs e GRUB), Omarchy por cima para ter um Hyprland pronto, `/home` e diretórios que crescem (Docker, modelos de IA) em subvolumes separados, snapshots automáticos com Timeshift bootáveis pelo GRUB, NAS por NFS, e o recado: Omarchy é recomendável como primeiro Linux.

## Quando a LLM deve consultar este cartão
- Instalar ou reinstalar Linux para desenvolvimento (Arch/Omarchy).
- Planejar partições, `/home` separado, subvolumes btrfs, swap/zram.
- Configurar snapshots e rollback de sistema; diferença entre snapshot e backup.
- Montar NAS via NFS no Linux (problema de UID/GID).
- Decidir sobre NixOS, VMs com passthrough, dual boot, PC separado para jogos.
- Configurar dois monitores no Hyprland, atalhos, apps X11 no Wayland.

## Regras práticas
1. Antes de reinstalar, faça backup de toda a `$HOME` (incluindo `.config`, `.local`, `.ssh`), da lista de pacotes (`yay -Q`, `flatpak list`), de `/etc/systemd/system`, `/etc/fstab` e das definições de VMs (`virsh dumpxml`). Copie a mais, não a menos. [A]
2. Arch não precisa ser difícil: use `archinstall` (15 minutos). Aprender o jeito manual pelo ArchWiki é exercício, não obrigação. [A]
3. Escolha btrfs em vez de ext4: CoW, proteção contra corrupção, snapshots baratos. ZFS não é para usuário comum. [A]
4. Escolha GRUB (não Limine) se quiser bootar snapshots btrfs pelo menu (`grub-btrfs`). [A]
5. Coloque o que cresce sem controle (`/var/lib/docker`, `/var/lib/ollama`, Kubernetes) em subvolumes próprios, fora dos snapshots e fora da partição do sistema: disco cheio já o deixou sem boot várias vezes; imagens Docker se recuperam com `docker pull`. [A]
6. Snapshots automáticos (Timeshift + `timeshift-autosnap` antes de cada atualização) para acidentes do dia a dia; **não substituem backup externo** (NAS, HD externo, nuvem fria como Glacier). [A]
7. Swap: com 32 GB+ de RAM e desktop, só zram; swap em disco para quem tem pouca RAM ou quer hibernar (swap ≥ RAM). Prefira comprar RAM a compensar com swap. [A]
8. NixOS só compensa para quem reconstrói setups idênticos o tempo todo (laboratórios, servidores); para quem reinstala a cada 2–3 anos, a curva não se paga. [A]
9. Menos camadas: se não edita mais vídeo, abandone VM com GPU passthrough; Windows em dual boot quando necessário; jogos num PC separado ("a melhor coisa"). IA rodando nativa e isolada em Docker em vez de VM. [A]
10. Tiling (Hyprland/Sway) porque, na prática, todo mundo usa tela cheia, 2 ou 3 janelas lado a lado + workspaces; arrastar janelas é perda de tempo. [A]
11. Use um pacote pronto (Omarchy) em vez de configurar Hyprland do zero: 95% já vem feito, e é Linux: troque o componente que não gostar. [A]
12. NAS Synology com UID 1026: mude o UID do usuário local para 1026 (em modo multi-user, como root) em vez de mexer no NAS. Monte NFS com `x-systemd.automount`, `nofail`, `_netdev`. [A]
13. Apps X11 no Wayland (XWayland) podem posicionar diálogos errado: regras para centralizar diálogos; alguns apps (Blender, Bambu Studio) funcionam melhor via Flatpak. [A]
14. Mudou de ideia sobre Flatpak: isolamento obriga a abrir permissões e quebra temas; para a maioria dos apps, instalar nativo via `yay` é mais simples. [A]
15. Ferramentas mínimas para começar a programar: mise, LazyVim (com `:LazyExtras`), Docker e LazyDocker. [A]
16. Nunca exponha chaves de API: guarde em variáveis de ambiente, não em texto público. [C] (o post original mostra chaves parcialmente mascaradas; não replique)

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Recomenda Omarchy 2.0 para qualquer um e como primeiro Linux | Leve, bonito, completo | 2025 | Ele mesmo modera em "Omarchy 2.0 - Indicado pra Iniciantes?" |
| Derivados de Arch não valem mais com `archinstall`; fique no original | Instalação ficou fácil | 2025 | Sim (abandona Manjaro) |
| AUR é o maior/mais completo repositório; só Nix compete | Experiência | 2025 | Sim |
| yay é o melhor helper do AUR | Mesma sintaxe do pacman | 2025 | Opinião (paru é alternativa) [C] |
| Tem "pé atrás" com Wayland mas usa; gosta da existência do XLibre | X11 é velho; Wayland estável | 2025 | Opinião |
| RTX 5090 não compensa sobre 4090 para ele | Mesma VRAM (alega) | 2025 | Ver Correções |
| DaVinci Resolve Studio nativo em Linux é "mil vezes melhor que Premiere" | — | 2025 | Opinião |
| Flatpak é chato demais (permissões, temas) | Meses de uso | 2025 | Mudança em relação a 2024 |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Arch Linux + archinstall | Base do sistema | Desktop de dev | Quem não quer manutenção (use Fedora/Ubuntu) [C] | Linux | Atual |
| Omarchy (DHH) | Hyprland pré-configurado | Dev que aceita tiling e teclado | Iniciante absoluto sem paciência (ver cartão) | Arch | Atual (v3 em 2026) |
| Hyprland, Waybar, Rofi, SDDM, nwg-displays | Desktop Wayland tiling | Omarchy | — | Linux | Atual |
| btrfs (subvolumes), Timeshift, timeshift-autosnap, grub-btrfs | Snapshots e rollback bootável | Sempre no desktop | Confundir com backup | Linux | Atual (Omarchy também usa Snapper/Limine nas versões novas [C, conferir]) |
| GRUB (fonte grande via `grub-mkfont`) | Bootloader com snapshots | Monitor 4K | — | Linux | Atual |
| zram | Swap comprimida em RAM | Muita RAM | Hibernação | Linux | Atual |
| NFS (Synology) | Montar NAS | Clientes Linux | UID/GID diferentes sem ajuste | Linux | Atual |
| Docker + LazyDocker | Containers e TUI | Sempre | — | Linux | Atual |
| Ollama | LLMs locais | GPU dedicada | — | Linux | Atual |
| mise, LazyVim, eza, Atuin | Ambiente de dev | Sempre | — | Linux | Atual |
| sgpt (via Docker) + OpenRouter | Perguntar comandos à IA no terminal | Lembrar sintaxe | Expor chaves | Linux | Atual |
| Pipewire, wiremix/menu de áudio | Áudio | DAC externo ("Pro Audio") | — | Linux | Atual |
| Blender (blender-bin ou Flatpak), Bambu Studio (Flatpak), VLC (+vlc-plugin-ffmpeg) | Apps | — | Pacote `blender` comum (add-ons quebram) | Linux | Atual |
| NixOS | Sistema declarativo | Frotas idênticas | Usuário comum | Linux | Atual |
| QEMU/libvirt passthrough | VM Windows | Quando precisa | Se não precisa mais | Linux | Ele abandona |

## Receitas e comandos
```bash
# yay do dia a dia
yay -Ss spotify ; yay -Rns spotify ; yay -Syu
sudo pacman -Rns $(pacman -Qdtq)            # remover órfãos
# /home em outro NVMe (btrfs)
sudo mount -t btrfs /dev/nvme3n1p1 /mnt && sudo btrfs subvolume create /mnt/@home
rsync -aAXHv /home/ /mnt/@home/ && sudo umount /mnt
sudo blkid /dev/nvme3n1p1                   # UUID para o /etc/fstab
# subvolumes fora dos snapshots
sudo mount -o subvolid=5 -t btrfs /dev/nvme3n1p1 /mnt/temp
sudo btrfs subvolume create /mnt/temp/@docker ; sudo btrfs subvolume create /mnt/temp/@ollama
# fstab: UUID=... /var/lib/docker btrfs rw,relatime,ssd,discard=async,space_cache=v2,subvol=/@docker 0 0
sudo systemctl daemon-reload
# Omarchy
curl -fsSL https://omarchy.org/install | bash
# snapshots bootáveis
sudo pacman -S timeshift grub-btrfs && yay -S timeshift-autosnap
sudo systemctl enable --now grub-btrfs.service
sudo grub-mkconfig -o /boot/grub/grub.cfg
# UID para casar com o NAS (como root, em multi-user.target)
usermod -u 1026 USUARIO && groupmod -g 1026 USUARIO && chown -R 1026:1026 /home/USUARIO
# mise
mise use ruby@3.4.3 ; echo 'eval "$(mise activate zsh)"' >> ~/.zshrc
```

## Como o Akita decidiria (heurísticas)
- Se o PM vai instalar Linux para programar, ele indicaria Omarchy (ou Arch + archinstall) com btrfs e snapshots. [A]
- Se o PM perguntar sobre NixOS, ele diria que não compensa para uso pessoal. [A]
- Se o disco do sistema vive enchendo por Docker/modelos, ele moveria esses diretórios para subvolume/disco próprio. [A]
- Se o PM confundir snapshot com backup, ele corrigiria: snapshot é local; backup é fora da máquina. [A]
- Se uma camada de complexidade (VM, iSCSI) perdeu o motivo de existir, ele removeria. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** btrfs + snapshots + backup externo; subvolumes para Docker; archinstall; remover complexidade.
- **Concordo em parte:** "Omarchy como primeiro Linux para todo mundo". Para quem nunca usou Linux nem tiling, Ubuntu/Fedora/Mint são menos estranhos; o próprio Akita discute isso num post seguinte. [C]
- **Discordo / alternativa:** mudar o UID do usuário local é prático, mas com vários clientes e usuários, mapear IDs no NAS ou usar NFSv4 com idmap/Kerberos escala melhor. [C]

## Correções
| No original | Correto |
|---|---|
| "Ryzen 9 7850X3D" | O processador dele é o Ryzen 9 7950X3D (16 núcleos; ele mesmo escreve 7950X3D em outro post) [C] |
| RTX 5090 "tem o mesmo tanto de VRAM" que a 4090 | A 5090 tem 32 GB; a 4090 tem 24 GB [C] |
| "Calamaris" | Calamares |
| Link do archinstall "(TODO)" no post | Link quebrado no original: https://wiki.archlinux.org/title/Archinstall |
| "Faz tirando", "parelelo", "trás tudo" | Fora tirando, paralelo, traz tudo |

## Termos explicados para o PM
- **archinstall:** instalador guiado do Arch, por menus no terminal.
- **Hyprland / tiling:** ambiente gráfico que arruma as janelas lado a lado sozinho.
- **Subvolume btrfs:** "pasta especial" que pode ser montada e fotografada (snapshot) separadamente.
- **Snapshot:** foto instantânea do sistema para voltar no tempo; fica no mesmo disco.
- **zram:** memória de troca comprimida dentro da própria RAM.
- **NFS:** jeito de montar pastas de outro computador como se fossem locais, no mundo Unix.
- **UID/GID:** números que identificam usuário e grupo; precisam bater entre máquinas no NFS.

## Ligações
- Omarchy 2.0 - LazyVim / Mise / ZSH / TUIs / Indicado pra Iniciantes? / ISO (2025)
- Usuários Linux: sempre escolham BTRFS, não EXT4 (2026)
- Desastre no meu NAS (2026)
- NVIDIA e Wayland - PCI Passthrough (2025)
- Omakub pra Manjaro e ArchWSL (2024)
