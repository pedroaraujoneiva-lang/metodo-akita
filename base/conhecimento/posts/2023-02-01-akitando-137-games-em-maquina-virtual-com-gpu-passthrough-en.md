# [Akitando] #137 - Games em Máquina Virtual com GPU Passthrough | Entendendo QEMU, KVM, Libvirt

- **Fonte:** https://akitaonrails.com/2023/02/01/akitando-137-games-em-maquina-virtual-com-gpu-passthrough-entendendo-qemu-kvm-libvirt/ · vídeo https://www.youtube.com/watch?v=IDnabc3DjYY
- **Data:** 01/02/2023 · **Tipo:** transcrição Akitando #137 (tutorial)
- **Situação em 2026:** Atual · QEMU/KVM/libvirt + VFIO continuam sendo o caminho para VMs com GPU dedicada no Linux; detalhes mudaram (NVIDIA no Wayland melhorou muito, emulador Yuzu foi encerrado em 2024) e o hardware citado é de 2022.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Com duas GPUs, IOMMU e VFIO, dá para entregar uma GPU inteira a uma VM Windows sobre Linux (QEMU/KVM/libvirt) e jogar quase como nativo, desde que se fixem as CPUs da VM no mesmo cache L3, se usem drivers VirtIO e se aceite que anti-cheats online não funcionam em VM.

## Quando a LLM deve consultar este cartão
- Montar ambiente de máquinas virtuais no Linux (testes, outro sistema operacional, isolamento).
- Explicar ao PM o que é hypervisor, QEMU, KVM, VirtIO, cgroups.
- Decidir entre dual boot e VM.
- Diagnosticar VM lenta (CPU, disco, rede).
- Entender por que containers (Docker) se apoiam em cgroups + namespaces.

## Regras práticas
1. Antes de tudo, confira o hardware: virtualização ligada na BIOS (VT-x/AMD-V; VT-d/AMD-Vi para IOMMU) e a GPU a ser passada isolada no seu próprio grupo IOMMU (só ela e o áudio dela). [A]
2. Use a GPU fraca (de preferência AMD) para o Linux e reserve a forte para a VM; prenda a forte com o driver VFIO no boot para o driver NVIDIA não carregá-la. [A]
3. Pacotes no Arch/Manjaro: `qemu-desktop`, `libvirt`, `edk2-ovmf`, `virt-manager`, `dnsmasq`; ative `libvirtd` no systemd. [A]
4. Crie a VM com chipset Q35 e firmware UEFI OVMF com Secure Boot, e adicione TPM 2.0 emulado (modo TIS) para o Windows 11 aceitar. [A]
5. Para desempenho de CPU: modo `host-passthrough`, topologia coerente (soquete/núcleos/threads), e fixe (pin) as vCPUs em núcleos que compartilham o mesmo cache L3 (descubra com `lscpu -e` e `lstopo`). Em AMD, ative a feature `topoext`. [A]
6. Isole o host dos núcleos da VM com um hook do libvirt que ajusta `AllowedCPUs` dos cgroups (`system.slice`, `user.slice`, `init.scope`) ao ligar a VM e devolve ao desligar. [A] (Use o conjunto complementar ao da VM; ver Correções. [C])
7. Use VirtIO para disco e rede (drivers paravirtualizados, mais rápidos); carregue os drivers da ISO `virtio-win` na instalação do Windows (CD-ROM SATA). [A]
8. Disco virtual em QCOW2 (copy-on-write: snapshots, compressão, criptografia, cresce sob demanda). [A]
9. Rede: NAT é o padrão simples; bridge deixa a VM como máquina real na rede e em tese é mais rápida. [A]
10. Teclado e mouse: compartilhe com evdev (alterna com os dois Ctrl); descubra o dispositivo certo com `cat` em `/dev/input/by-id/`. [A]
11. Para jogos com anti-cheat que bloqueia VM (ex.: Elden Ring com Easy Anti-Cheat, Valorant), use dual boot; o mesmo Windows instalado num NVMe pode bootar nativo ou como VM. [A]
12. Desligue a suspensão do host enquanto a VM roda, senão tudo congela; automatize com script (`gsettings` no GNOME). [A]
13. Para não tatear o botão do monitor, troque a entrada por software com `ddcutil setvcp 60 <valor>`. [A]
14. Antes de jogar, ponha o governador de CPU em performance: `cpupower frequency-set -g performance`. [A]
15. Leia a ArchWiki e a wiki do Gentoo sobre PCI passthrough: são a referência. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| VM com passthrough é melhor que só dual boot | Cria e destrói sistemas sem mexer em partições | 2023 | Sim, para quem aceita a complexidade |
| Quem usa Linux como principal deve preferir GPU AMD | NVIDIA atrasou o Wayland | 2023 | Em parte: em 2024-2025 a NVIDIA melhorou muito no Wayland (sincronização explícita); AMD segue mais simples [C] |
| RTX 4090 não compensava em 2023 | Preço, energia, exigiria trocar placa-mãe e CPU | 2023 | Datado (ele atualiza em 2025, ver cartão da BIOS) [D] |
| Undervolting pode render mais que clock alto | Evita throttling por calor | 2023 | Sim |
| vCPU custa ~15-20% de desempenho por thread | Intermediação do QEMU | 2023 | Ordem de grandeza dele; varia [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| QEMU | Emulador/VMM, tradução binária entre arquiteturas | VMs no Linux | — | Linux (também macOS/Windows) | Atual |
| KVM | Hypervisor no kernel Linux (acelera o QEMU) | Sempre com QEMU em Linux | — | Linux | Atual |
| libvirt / `virsh` / virt-manager | Gerenciar VMs por linha de comando ou interface | Sempre | — | Linux | Atual |
| VFIO / IOMMU | Passar dispositivo PCI inteiro à VM | GPU dedicada | Hardware sem grupos IOMMU limpos | Linux | Atual |
| OVMF (edk2) | Firmware UEFI para VM | VMs modernas, Windows 11 | — | Linux | Atual |
| VirtIO (virtio-win) | Drivers paravirtualizados | Sempre que possível | — | Windows guest | Atual |
| QCOW2 | Formato de disco virtual | Padrão do QEMU | — | — | Atual |
| SPICE / QXL | Tela remota e GPU virtual simples | VMs sem GPU dedicada | Jogos | — | Atual |
| PipeWire | Servidor de áudio moderno (substitui PulseAudio) | Distros atuais | — | Linux | Atual (padrão na maioria das distros [C]) |
| ddcutil | Controlar monitor (entrada, brilho) via DDC/CI | Trocar entrada por script | — | Linux | Atual |
| gpu-passthrough-manager | Automatiza IOMMU e VFIO | Arch/Manjaro (AUR) | — | Linux | Conferir manutenção [C] |
| hwloc (`lstopo`), `lscpu` | Ver topologia de CPU e caches | Para pinagem | — | Linux | Atual |
| cgroups | Limitar recursos de grupos de processos (base de containers) | Isolar host/VM | — | Linux | Atual |
| Hyper-V, Hypervisor.framework, bhyve, Xen, VMware | Outros hypervisors | — | — | Windows, macOS, BSD, Linux | Atual |

## Receitas e comandos
```sh
# Hook /etc/libvirt/hooks/qemu (versão do vídeo; ajuste os núcleos ao seu processador)
command=$2
if [ "$command" = "started" ]; then
  systemctl set-property --runtime -- system.slice AllowedCPUs=0-15
  systemctl set-property --runtime -- user.slice AllowedCPUs=0-15
  systemctl set-property --runtime -- init.scope AllowedCPUs=0-15
elif [ "$command" = "release" ]; then
  systemctl set-property --runtime -- system.slice AllowedCPUs=0-31
  systemctl set-property --runtime -- user.slice AllowedCPUs=0-31
  systemctl set-property --runtime -- init.scope AllowedCPUs=0-31
fi
```
- Outros: `sudo virsh net-list --all`, `virsh start <vm>`, `virsh destroy <vm>`, `ip link show`, `lscpu -e`, `lstopo`, `ddcutil detect`, `ddcutil capabilities --display 2 --verbose`, `cpupower frequency-set -g performance`. [A]
- Script `vmstart` dele: governador em performance → desliga suspensão → `virsh start` → espera 30 s → `ddcutil` troca a entrada do monitor. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM precisar de vários ambientes de teste (Windows, outras distros), ele usaria VMs descartáveis em vez de reparticionar disco. [A]
- Se uma VM estiver lenta, ele olharia primeiro dispositivos (disco/rede VirtIO) e pinagem de CPU por cache L3, não o QEMU. [A]
- Se o PM quiser jogo online competitivo, ele diria para usar o Windows nativo (dual boot). [A]
- Se o PM pedir um PC para Linux, ele preferiria GPU AMD (opinião de 2023). [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a explicação de hypervisor, QEMU/KVM/libvirt, IOMMU, paravirtualização e cache L3 é correta e atual.
- **Concordo em parte:** "evite NVIDIA no Linux". Ainda é mais trabalhoso, mas em 2026 o Wayland com NVIDIA funciona bem na maioria das distros.
- **Discordo / alternativa:** para a maioria das pessoas, o ganho não compensa o esforço; para rodar jogos Windows no Linux, o Proton (Steam) resolve boa parte sem VM. Para o projeto do PM, VMs só importam como ambiente de teste.

## Correções
| No original | Correto |
|---|---|
| Monitor de "2160 por 1440 pixels" | 2560 × 1440 (QHD, chamado de 2K) |
| "placa de video PCI Express de 10 Gigabits" | placa de rede de 10 Gb/s |
| `sudo virth net-list --all` | `sudo virsh net-list --all` |
| "chip de segurança TMP" | TPM |
| VT-x ou VT-d como a mesma coisa | VT-x é virtualização de CPU; VT-d é virtualização de E/S (IOMMU), necessária para passthrough |
| Guest pinado nas threads 8-15 e 24-31, mas o hook limita o host a 0-15 (e depois diz "16 a 31 para a VM") | Os conjuntos se sobrepõem; com a pinagem descrita, o host deveria ficar em 0-7,16-23. Use sempre o complemento exato das threads da VM |
| Áudio em "48 mhz e 44 mhz" | 48 kHz e 44,1 kHz |
| macOS Mojave "de 2021" | Mojave é de 2018 |

## Termos explicados para o PM
- **Máquina virtual (VM):** um computador simulado dentro do seu, com sistema próprio.
- **Hypervisor:** a camada que cria e gerencia as VMs (KVM no Linux, Hyper-V no Windows).
- **Passthrough:** entregar um dispositivo real (como a placa de vídeo) direto para a VM.
- **Paravirtualização (VirtIO):** drivers que sabem que estão numa VM e cooperam com o host para ser mais rápidos.
- **Cache L3:** memória rápida dentro do processador compartilhada por um grupo de núcleos.
- **cgroups:** recurso do Linux que limita CPU/memória de grupos de processos; base dos containers.
- **Anti-cheat:** software dos jogos que vigia trapaças e costuma bloquear VMs.

## Ligações
- Configuração da BIOS do meu PC - X670E Aorus Xtreme (hardware de 2025): https://akitaonrails.com/2025/04/17/configuracao-da-bios-do-meu-pc-x670e-aorus-xtreme/
- Acessando seu NAS usando iSCSI em vez de SMB: https://akitaonrails.com/2025/04/24/acessando-seu-nas-usando-iscsi-em-vez-de-smb/
