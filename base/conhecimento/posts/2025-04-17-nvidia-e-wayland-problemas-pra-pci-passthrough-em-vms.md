# NVIDIA e Wayland - Problemas pra PCI Passthrough em VMs

- **Fonte:** https://akitaonrails.com/2025/04/17/nvidia-e-wayland-problemas-pra-pci-passthrough-em-vms/
- **Data:** 17/04/2025 · **Tipo:** post (anotação técnica pessoal)
- **Situação em 2026:** Atual · problema real de GNOME/Wayland segurando a GPU NVIDIA e impedindo descarregar o driver para passá-la a uma VM; a solução (parar o GDM a partir de outro TTY) ainda é a forma prática. Específico de quem tem duas GPUs e usa passthrough.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Com duas GPUs (iGPU AMD para o desktop, RTX 4090 alternando entre Linux e uma VM Windows via vfio-pci), o GNOME no Wayland "agarra" qualquer GPU que aparece; para devolver a NVIDIA à VM é preciso desligar o auto-restart do GDM, ir para outro TTY, matar a sessão gráfica, descarregar os módulos e religar.

## Quando a LLM deve consultar este cartão
- Configurar GPU passthrough (VFIO) para VM Windows/jogos/Photoshop no Linux.
- Alternar uma GPU NVIDIA entre uso no host (IA local, Blender) e uso na VM sem reiniciar.
- Diagnosticar "não consigo descarregar o driver nvidia: módulo em uso" em Wayland.
- Decidir arquitetura de workstation com iGPU + GPU dedicada.

## Regras práticas
1. Use a iGPU (ex.: AMD integrada no Ryzen) para o desktop e deixe a GPU dedicada livre para tarefas pesadas ou para a VM. A iGPU dá conta de GNOME em 2 monitores 4K com HDR. [A]
2. Para passar a GPU à VM, ela precisa estar presa ao driver "de mentira" `vfio-pci` desde o boot (blacklist dos módulos nvidia); ferramentas como GPU-Passthrough-Manager automatizam isso. [A]
3. No Wayland, compositor (gnome-shell) e portais (gjs) se penduram em qualquer GPU nova; permissões, regras udev, opções de kernel e serviços systemd não impediram isso. [A]
4. Solução prática: desligue o auto-restart do GDM (`Restart=no`), troque para outro TTY (Ctrl+Alt+F3), pare o GDM, mate processos gráficos, remova o dispositivo PCI, descarregue os módulos, faça rescan, religue o GDM. Salve tudo antes: apps gráficos morrem. [A]
5. Separe em scripts pequenos (`nvidia-unlock` para a parte destrutiva, `nvidia-locker on|off|status` para alternar) e faça o script detectar se está em sessão gráfica e recusar/orientar. [A]
6. Carregue o driver NVIDIA "headless" no host (`nvidia_drm modeset=0`) quando só quer CUDA/IA/Blender, para reduzir a chance de o desktop usá-la. [A]
7. Documente para si mesmo o que fez; ele escreve o post como anotação para o futuro. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Wayland hoje é estável e recomendado (portais, webcam, tablet, HDR no GNOME 48) | Experiência no Arch/Manjaro | 2025 | Sim |
| O problema é só NVIDIA + Wayland + passthrough | Processo pendurado na GPU | 2025 | Sim, nicho |
| RTX 4090 (24 GB) não roda as maiores LLMs mas roda o suficiente | — | 2025 | Sim |
| Usava a VM por plugins do DaVinci Resolve e Photoshop que só existem no Windows | — | 2023–2025 | Pessoal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| QEMU/KVM + libvirt (virsh, Virtual Machine Manager) | VM Windows com desempenho quase nativo | Apps/jogos só de Windows | Máquina sem 2 GPUs (ou aceite perder o desktop) | Linux | Atual |
| vfio-pci | "Esconder" a GPU do host para a VM | Passthrough | — | Linux | Atual |
| GPU-Passthrough-Manager | Automatizar a configuração VFIO | Começar | Sem conferir (ele não sabe se ainda funciona) | Linux | Conferir |
| GNOME 48 / Wayland / GDM | Desktop | Desktop moderno | — | Linux | Atual (ele migra para Hyprland/Omarchy depois) |
| driver nvidia (modprobe/rmmod, nvidia-smi) | CUDA, IA, render | Host | — | Linux | Atual |
| amdgpu | iGPU AMD | Desktop | — | Linux | Atual |
| udev, systemd drop-ins | Regras e serviços | Ajustes de boot | — | Linux | Atual |

## Receitas e comandos
```bash
# 1) GDM não reinicia sozinho (para dar tempo de tirar o driver)
sudo mkdir -p /etc/systemd/system/gdm.service.d
sudo tee /etc/systemd/system/gdm.service.d/10-no-restart.conf <<EOF
[Service]
Restart=no
EOF
sudo systemctl daemon-reload
# 2) blacklist em /etc/modprobe.d/blacklist-nvidia.conf (nvidia, nvidia_drm, nvidia_uvm, nvidia_modeset...)
# 3) nvidia-unlock (rodar de outro TTY): resumo
sudo systemctl stop gdm
sudo pkill -9 -f "gnome-shell|gjs|Xwayland"
echo 1 | sudo tee /sys/bus/pci/devices/0000:01:00.0/remove
echo 1 | sudo tee /sys/bus/pci/devices/0000:01:00.1/remove
sudo rmmod nvidia_drm nvidia_modeset nvidia_uvm nvidia
echo 1 | sudo tee /sys/bus/pci/rescan
sudo systemctl start gdm
# 4) alternar: nvidia-locker on (VM, vfio-pci) | off (host headless) | status
```

## Como o Akita decidiria (heurísticas)
- Se o PM precisa de um app só de Windows numa máquina Linux potente, ele consideraria VM com GPU passthrough. [A]
- Se a GPU tem de servir host e VM, ele aceitaria um "meio reboot" (matar a sessão gráfica) em vez de reboot completo. [A]
- Se uma regra de sistema não funciona após várias tentativas, ele registraria o que não deu certo e ficaria com a gambiarra que funciona. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** arquitetura iGPU + dGPU e a separação em scripts com checagem de contexto.
- **Concordo em parte:** usar `pkill -9` em tudo: resolve, mas perde trabalho não salvo; o script deveria avisar e pedir confirmação. [C]
- **Discordo / alternativa:** para quem só quer IA na GPU e não precisa de VM, nada disso é necessário: o driver NVIDIA normal no host basta. [C]

## Correções
Nenhuma correção factual relevante. ("recolocar" no texto = "recoloca".)

## Termos explicados para o PM
- **GPU passthrough:** entregar uma placa de vídeo física inteira para uma máquina virtual.
- **vfio-pci:** driver "vazio" que segura a placa para a VM.
- **iGPU / dGPU:** placa de vídeo integrada ao processador / placa dedicada.
- **TTY:** console de texto do Linux (Ctrl+Alt+F3), fora da interface gráfica.
- **GDM:** gerenciador de login do GNOME, "pai" da sessão gráfica.

## Ligações
- [Akitando #98] A Longa História de CPUs e GPUs (Optimus) (2021)
- [Akitando #139] Entendendo Como Containers Funcionam (2023) (VM × container)
- Omarchy 3: Setup de Dual GPUs com AMD e NVIDIA (2026)
