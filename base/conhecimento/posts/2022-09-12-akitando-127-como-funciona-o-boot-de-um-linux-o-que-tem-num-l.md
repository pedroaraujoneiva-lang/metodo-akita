# [Akitando] #127 - Como Funciona o Boot de um Linux? | O que tem num LiveCD?

- **Fonte:** https://akitaonrails.com/2022/09/12/akitando-127-como-funciona-o-boot-de-um-linux-o-que-tem-num-livecd/
- **Data:** 12/09/2022 · **Tipo:** transcrição Akitando #127 (com tutorial)
- **Situação em 2026:** Atemporal · a sequência UEFI → bootloader → kernel → initramfs → PID 1 (systemd) e o "tudo é arquivo" não mudaram; versões (Ubuntu 22.04) e alguns detalhes técnicos precisam de correção.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Instalar Linux é trivial e não ensina nada; entender que dispositivos são só sequências de blocos montáveis (até um arquivo .iso) e conhecer cada estágio do boot é o que permite consertar uma máquina que não inicia em vez de reinstalar.

## Quando a LLM deve consultar este cartão
- Servidor ou PC Linux que não sobe (kernel nova quebrou, modo gráfico travado).
- Criar pendrive bootável, imagem de disco, arquivo de disco virtual.
- Configurar serviços que iniciam no boot (`systemctl enable/start/status`).
- Entender `/etc/fstab`, montagem de discos, `/proc`, `/dev`.
- Explicar ao PM o que acontece quando um servidor reinicia.
- Escolher como desligar/reiniciar com segurança.

## Regras práticas
1. Antes de reinstalar, tente diagnosticar: o sistema tem várias saídas (console texto, GRUB, kernel anterior, modo de recuperação). [A]
2. Programa gráfico travou tudo? Vá para um console texto (Ctrl+Alt+F3), ache o processo (`ps aux | grep nome`) e mate (`kill -9 PID`), em vez de apertar reset. [A]
3. Nunca desligue no botão: use desligamento gracioso (`shutdown -h now`, `reboot`), para os serviços gravarem caches e logs. Reset forçado corrompe arquivos com o tempo. [A]
4. Se o modo gráfico não sobe, segure Shift no boot para abrir o GRUB, edite a linha da kernel (tecla `e`) e adicione `3` (ou `systemd.unit=multi-user.target`) para bootar em texto. [A · C forma systemd]
5. Mantenha kernels anteriores instaladas; se a nova quebrar, escolha a anterior no GRUB. [A]
6. Com `dd`, confira três vezes o dispositivo de destino (`lsblk`): errar `of=` apaga o disco. [A]
7. Use `/dev/null` para descartar saída de comandos em scripts; `/dev/urandom` para bytes aleatórios; `/dev/zero` para criar arquivos zerados. [A]
8. Leia logs do boot e serviços: `dmesg` (kernel) e `systemctl status <serviço>`. [A] Acrescente `journalctl -b -u <serviço>` para o log completo do systemd. [C]
9. Em distro moderna, gerencie serviços com systemd (`enable`, `start`, `status`, `set-default`); runlevels são legado emulado. [A]
10. Não apague as partições pequenas de EFI ou recuperação para ganhar espaço; compre disco maior. [A]
11. Para ler sobre systemd e afins, use os wikis do Arch e do Gentoo. [A]
12. Faça perguntas de "como isso é possível?" sobre o que você usa; é assim que um bom programador aprende. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Instalar Linux "próximo, próximo" não ensina nada | Fácil demais esconde o funcionamento | 2022 | Sim |
| Habilita drivers proprietários (NVIDIA) sem culpa | Não é ativista de software livre | 2022 | Sim; em 2026 a NVIDIA usa módulos de kernel abertos por padrão nas GPUs novas, mas o espaço de usuário segue fechado [C] |
| Tente instalar Ubuntu com ZFS | Sistema de arquivos melhor | 2022 | Em parte: ZFS na raiz do Ubuntu teve idas e vindas; para iniciante, ext4 ou btrfs é mais seguro [C] |
| Distro tanto faz; derivados de Ubuntu são quase Ubuntu | Mesmo instalador, mesmos tutoriais | 2022 | Sim |
| Entende pouco do systemd, mas se acostumou | Muda conceitos tradicionais | 2022 | Sim; systemd é padrão de fato |
| Google Drive pode ser montado como disco | SO só quer ler/gravar blocos | 2022 | Sim (FUSE, rclone) [C ferramenta] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ubuntu 22.04 e derivados (Mint, Pop!_OS, Zorin, elementary) | Distro desktop | Iniciantes | — | Linux | Datado: LTS atual é 24.04 / 26.04 [C] |
| Calamares | Instalador gráfico comum | Muitas distros | — | Linux | Atual (Ubuntu usa instalador próprio) [C] |
| Rufus | Gravar ISO em pendrive | Windows | — | Windows | Atual |
| `dd` | Cópia bloco a bloco, gravar ISO, criar imagem | Clonar/gravar | Sem conferir destino | Linux/macOS | Atual |
| `mount`, `umount`, `/etc/fstab` | Montar sistemas de arquivos | Sempre | — | Linux | Atual |
| `lsblk`, `/dev/sdX` | Listar dispositivos de bloco | Antes de `dd` ou formatar | — | Linux | Atual (NVMe aparece como `/dev/nvme0n1`) [C] |
| `/proc`, `ps aux`, `kill -9`, `top/htop` | Processos | Diagnóstico | `kill -9` como primeira opção [C] | Linux | Atual |
| `mkfs.vfat`, `mkfs.ext4` | Formatar | — | — | Linux | Atual |
| `hexdump` | Ver bytes | Inspecionar imagens | — | Linux | Atual |
| `unmkinitramfs` | Abrir o initrd | Estudo/diagnóstico | — | Ubuntu/Debian | Atual |
| GRUB | Bootloader | Padrão na maioria | — | Linux | Atual (systemd-boot cresce) [C] |
| UEFI + GPT | Firmware e tabela de partição modernos | Sempre | BIOS/MBR legado | PCs | Atual |
| systemd (`systemctl`) | PID 1, serviços, targets | Distros modernas | — | Linux | Atual |
| SysV init, OpenRC, runit | Inits alternativos | Gentoo, Alpine, Void | — | Linux/BSD | Atual (nicho) |
| Disk Management, VHD, `Get-PhysicalDisk` | Discos virtuais no Windows | — | — | Windows | Atual |
| LUKS, LVM, BitLocker | Criptografia e volumes | Discos sensíveis | — | Linux / Windows | Atual |

## Receitas e comandos
```sh
ps aux                         # todos os processos
cat /proc/<PID>/status         # info do processo como "arquivo"
mount                          # pontos de montagem ativos
lsblk                          # dispositivos de bloco
dd if=ubuntu.iso of=/dev/sdX   # gravar ISO (CONFIRA o /dev!)
dd if=/dev/zero of=hello.img bs=1M count=10
mkfs.vfat -F 32 hello.img
mkdir hello && sudo mount -t vfat hello.img hello
sudo umount hello
sudo mount -t iso9660 -o ro ubuntu.iso hello   # ver o conteúdo do LiveCD
echo oi > /dev/null
runlevel ; sudo telinit 6      # legado SysV (emulado no systemd)
systemctl get-default
sudo systemctl set-default multi-user.target   # bootar em texto sempre
sudo systemctl enable --now docker             # habilitar e iniciar
systemctl status docker
systemctl --type service
```
- Hoje, `mount` costuma detectar o tipo sozinho e montar arquivos via loop automaticamente; `-t` é opcional. [C]

## Como o Akita decidiria (heurísticas)
- Se o PM disser "o servidor não volta depois da atualização", ele bootaria a kernel anterior pelo GRUB ou em modo texto e consertaria, sem reinstalar. [A]
- Se o PM pedir para um programa subir sozinho com o servidor, ele criaria/habilitaria um serviço systemd. [A/D]
- Se o PM pedir para "desligar rápido", ele faria shutdown gracioso, nunca reset. [A]
- Se o PM perguntar qual distro, ele diria que tanto faz para começar e o que importa é entender o funcionamento. [A]
- Se precisar testar um sistema de arquivos ou disco, ele criaria uma imagem em arquivo com `dd` e montaria, sem arriscar um disco real. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a sequência de boot, "tudo é arquivo", desligamento gracioso, diagnosticar antes de reinstalar.
- **Concordo em parte:** "Ctrl+Alt+F3 muda para o runlevel 3". Na verdade ele troca para outro console virtual (TTY) sem mudar o runlevel; o efeito prático (consertar em texto) é o mesmo.
- **Concordo em parte:** `kill -9` direto. Tente antes `kill PID` (SIGTERM), que deixa o programa fechar limpo; use `-9` (SIGKILL) só se não responder.
- **Complemento:** em servidores na nuvem não há teclado nem GRUB à mão; o equivalente é o console serial/recovery do provedor e snapshots antes de atualizar.

## Correções
| No original | Correto |
|---|---|
| UEFI = "Universal" Extensible Firmware Interface | Unified Extensible Firmware Interface |
| GUID é "uma sequência de 32 bits" | GUID tem 128 bits |
| BIOS/MBR limitado a 4 partições por usar "identificadores de 16 bits" | MBR tem só 4 entradas primárias e endereços de 32 bits (limite ~2 TB); GPT resolve as duas coisas |
| `kill -9` manda SIGTERM | `-9` é SIGKILL; SIGTERM é o 15 (padrão do `kill`) |
| `systemctl isolate multi-user.target` reinicia o sistema | Não reinicia; troca os serviços para aquele target na hora |
| Ctrl+Alt+F3 muda para o runlevel 3 | Troca de console virtual (TTY); o runlevel continua o mesmo |
| `systemctl enable docker` adiciona ao graphical.target | Em geral adiciona ao multi-user.target (que o graphical inclui) |
| `/boot` como partição FAT32 | A partição FAT32 é a EFI (montada em `/boot/efi`); `/boot` pode ser ext4 |
| Ubuntu usa o Calamares | Ubuntu usa instalador próprio (Ubiquity, depois o novo baseado em Flutter); Calamares é de outras distros |
| "runit é um dos mais antigos, da era dos UNIX originais" / OpenRC no Slackware | runit é dos anos 2000 (Void Linux); OpenRC é do Gentoo/Alpine; Slackware usa init estilo BSD |
| `systemctl statusad` | `systemctl status` (digitação) |

## Termos explicados para o PM
- **Firmware/UEFI:** o programa gravado na placa-mãe que liga o hardware e chama o sistema.
- **Bootloader (GRUB):** quem acha e carrega a kernel; o menu do começo do boot.
- **Kernel (vmlinuz):** o "Linux" de verdade, o núcleo que controla o hardware.
- **initramfs/initrd:** um mini-Linux em memória com os drivers para achar o disco principal.
- **PID 1 / systemd:** o primeiro programa, que liga todos os outros serviços.
- **Daemon/serviço:** programa de fundo (rede, impressão, Docker).
- **Runlevel / target:** conjunto de serviços a ligar (texto, gráfico, desligar).
- **Ponto de montagem:** a pasta por onde você "entra" num disco.
- **Dispositivo de bloco:** qualquer coisa que guarda blocos de bits; pode ser pendrive ou um arquivo.
- **ISO/imagem:** um arquivo que é a cópia exata de um disco.
- **Desligamento gracioso:** avisar todos os programas para fecharem direito antes de desligar.

## Ligações
- [Akitando] #126 - Criando uma Rede Segura: https://akitaonrails.com/2022/08/29/akitando-126-criando-uma-rede-segura-introducao-a-redes-parte-6-vpn-e-nas/
- [Akitando] #125 - Burlando Proxies e Firewalls (cita systemd/daemons): https://akitaonrails.com/2022/08/17/akitando-125-burlando-proxies-e-firewalls-introducao-a-redes-parte-5-ssh/
