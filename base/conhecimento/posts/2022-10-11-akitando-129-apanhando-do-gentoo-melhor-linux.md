# [Akitando #129] Apanhando do Gentoo | Melhor Linux???

- **Fonte:** https://akitaonrails.com/2022/10/11/akitando-129-apanhando-do-gentoo-melhor-linux/
- **Data:** 11/10/2022 · **Tipo:** transcrição Akitando #129 (minissérie de Linux)
- **Situação em 2026:** Atemporal · conceitos (chroot, kernel customizado com menuconfig, módulos, flags do GCC, init systems, falta de RAM disfarçada de erro de compilação) e o veredito sobre quando usar Gentoo continuam válidos; detalhes de instalação mudaram (Gentoo passou a oferecer pacotes binários oficiais em 2023, perfis 23.0).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Gentoo (compilar tudo para a sua máquina) é um ótimo exercício para "saber Linux" de verdade e serve para máquinas fracas de propósito único, mas não compensa como desktop do dia a dia; não existe "melhor distro", e instalar Ubuntu não é saber Linux.

## Quando a LLM deve consultar este cartão
- O PM pergunta qual distro é "a melhor" ou se vale Gentoo.
- Usar ou explicar `chroot` (resgate de sistema, instalação manual) e por que não é segurança.
- Compilar kernel, escolher módulos, consertar boot que falha após mexer no kernel.
- Escolher flags de compilação (-O2/-O3/-funroll-loops).
- Erros misteriosos de compilação em máquina com pouca RAM.
- Discussão systemd × OpenRC.

## Regras práticas
1. `chroot` não é mecanismo de segurança; não use para "prender" usuário SSH ou processo. Use para instalar/resgatar sistemas. Containers de verdade usam outros mecanismos (namespaces, cgroups). [A]
2. Use LiveCD + mount + chroot para consertar um sistema que não dá boot (ex.: kernel não instalado, grub sem entrada). [A]
3. Após compilar kernel: `make modules_install`, `make install` e atualize o GRUB (`grub-mkconfig`). Esquecer isso deixa o menu vazio. [A]
4. Para não errar o kernel, parta dos módulos que já funcionam no LiveCD (`make localyesconfig`) e só então remova o que tem certeza que não usa (PCMCIA, Chromebook, Surface). Não mexa em criptografia/memória se não souber. [A]
5. Use `-O2`. `-O3` é o máximo; "-O9" é lenda de fórum. Flags agressivas (`-funroll-loops`) no sistema inteiro geram binários maiores, mais lentos e instáveis. Não copie flags sem entender. [A]
6. `make -jN`: mais jobs = mais rápido, mas exige mais RAM. Se o compilador falha com erro genérico ("script retornou false") em máquina fraca, suspeite de falta de memória antes de caçar bug. [A]
7. Não instale GNOME (ou qualquer coisa com WebKit) compilando do zero com menos de 8 GB de RAM; prefira XFCE em máquina fraca. [A]
8. Leia a mensagem de erro: dependências circulares no Portage costumam dizer exatamente qual USE flag escolher. [A]
9. Gentoo vale para máquina fraca, de propósito único, sem interface gráfica e que não vai receber softwares novos (roteador, NAS, IoT, servidor multimídia). Para desktop diário, o tempo de compilação mata a produtividade. [A]
10. "Saber Linux" = estar confortável com chroot, pontos de montagem, escalada de privilégios, kernel, bootloader, dependências de binários e pacotes. Instalar Ubuntu não conta. [A]
11. Para aprender, instale Slackware, Gentoo, Arch e apanhe dos erros; para produtividade, use distro popular. [A]
12. Saiba desapegar do que você investiu horas configurando ("síndrome de Estocolmo" com distro). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Não existe melhor distro | Todas rodam o mesmo software livre | 2022 | Sim |
| Gentoo deu sensação de mais responsivo | Compilado para a máquina | 2022 | Percepção pessoal [D] |
| Os ganhos de performance não compensam compilar tudo em máquina rápida | Milissegundos × horas | 2022 | Sim |
| Gentoo é o "hello world do hello world" de devops | Documentação boa, exige entendimento | 2022 | Opinião |
| systemd faz mais do que deveria (monolito) | elogind/eudev precisam extrair partes | 2022 | Debate segue; systemd venceu na prática [C] |
| A web é desnecessariamente complicada ("valeu Apple e Google") | WebKit leva horas para compilar | 2022 | Opinião |
| Ele não contribui com software livre | Declaração pessoal | 2022 | Pessoal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Gentoo (Portage/emerge, stage3, eselect) | Distro compilada sob medida | Aprender; máquinas fracas de propósito único | Desktop diário de quem tem prazo | Linux | Atual; tem binhost oficial desde 2023 [C] |
| OpenRC (`rc-service`, `rc-update`) | Init alternativo | Quer evitar systemd | Quem quer seguir tutoriais de Ubuntu/Fedora | Gentoo, Alpine, Artix | Atual |
| systemd / elogind / eudev | Init e gerenciamento de sessões/dispositivos | Padrão nas grandes distros | — | Linux | Atual |
| chroot | Mudar a raiz do processo | Instalação, resgate | Segurança | Linux/Unix | Atual |
| make menuconfig / localyesconfig / modprobe | Configurar e carregar módulos do kernel | Hardware exótico, kernel enxuto | Iniciante em máquina de trabalho | Linux | Atual |
| GRUB (grub-install, grub-mkconfig) | Bootloader | UEFI/BIOS | — | Linux | Atual (systemd-boot/Limine são alternativas; o Omarchy usa Limine [C, conferir]) |
| open-vm-tools | Integração com VMware | VMs VMware | — | Linux guest | Atual |
| GDM, XDM, GNOME, XFCE, Alacritty | Login, desktops, terminal | XFCE em máquina fraca | GNOME compilado com pouca RAM | Linux | Atual |
| WebKit / webkit-gtk | Motor de HTML | Apps que exibem HTML | — | Linux | Atual |
| `ldd`, `which`, `useradd`, `passwd`, `gpasswd` | Básico de Linux | Sempre | — | Linux | Atual |

## Receitas e comandos
```bash
# Chroot de resgate/instalação (a partir do LiveCD)
mount /dev/sda3 /mnt/gentoo && mount /dev/sda1 /mnt/gentoo/boot   # etc.
mount --types proc /proc /mnt/gentoo/proc
mount --rbind /sys /mnt/gentoo/sys ; mount --rbind /dev /mnt/gentoo/dev ; mount --bind /run /mnt/gentoo/run
cp /etc/resolv.conf /mnt/gentoo/etc/ && chroot /mnt/gentoo /bin/bash
# Kernel
cd /usr/src/linux && make localyesconfig && make menuconfig
make -j4 && make modules_install && make install
grub-install --target=x86_64-efi --efi-directory=/boot/efi
grub-mkconfig -o /boot/grub/grub.cfg
# Portage
emerge-webrsync ; emerge --ask gnome-base/gnome ; USE="minimal" emerge --ask ...
```

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "qual a melhor distro", ele diria que não existe; para iniciante, Ubuntu/Pop!_OS; para aprender, Arch/Gentoo/Slackware. [A]
- Se o PM quiser montar um aparelho dedicado e fraco (roteador, NAS), ele consideraria Gentoo ou sistema mínimo compilado. [A]
- Se alguém propuser chroot como isolamento de segurança, ele vetaria. [A]
- Se um build falhar sem motivo em máquina pequena, ele aumentaria a RAM ou reduziria `-j` antes de qualquer coisa. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** veredito sobre Gentoo, chroot ≠ segurança, cuidado com flags.
- **Concordo em parte:** "Gentoo = sempre compilar". Desde dez/2023 o Gentoo oferece pacotes binários oficiais, reduzindo muito o tempo de instalação; a troca tempo × otimização ficou menos dura. [C]
- **Discordo / alternativa:** a demonstração de "fuga do chroot" não é escalada de privilégio: só funciona porque o processo já é root dentro do chroot. A lição correta é "root dentro de chroot = root na máquina". [C]

## Correções
| No original | Correto |
|---|---|
| Programa de fuga do chroot "invadiu o usuário root" (escalada de privilégios) | Ele já era root no chroot; a técnica só quebra o isolamento de quem já é root. Não é bug do chroot, é o comportamento documentado [C] |
| `eselect profile set .../gnome/systemd` para instalação com OpenRC | Para OpenRC seria o perfil `.../desktop/gnome` (sem /systemd); em 2026 os perfis são 23.0 [C] |
| "Fiz um chroot... rudimentar de container, como Docker" | Docker usa namespaces e cgroups (e pivot_root), não chroot; ele mesmo diz que containers de verdade não usam chroot |
| HLT "halt and catch fire" | HLT é a instrução de parada (halt); "halt and catch fire" é piada de instrução fictícia [C] |
| "Enoch Linux" | Correto (nome original do projeto, de Daniel Robbins) |
| "mau feito", "defente", "outra fez" | mal feito, defende, outra vez |

## Termos explicados para o PM
- **chroot:** faz um programa achar que uma pasta é a raiz do disco inteiro.
- **Kernel:** o núcleo do sistema operacional; o "Linux" propriamente dito.
- **Módulo:** driver que pode ser carregado depois, quando necessário.
- **Flags de compilação:** opções que dizem ao compilador quanto otimizar.
- **Init system (systemd, OpenRC):** primeiro programa que roda e liga os serviços.
- **Display manager (GDM):** a tela de login gráfica.

## Ligações
- [Akitando #128] Entendendo Pacotes com Slackware (2022)
- [Akitando #134] Top 3 Distros Linux (2022)
- [Akitando #139] Entendendo Como Containers Funcionam (2023)
