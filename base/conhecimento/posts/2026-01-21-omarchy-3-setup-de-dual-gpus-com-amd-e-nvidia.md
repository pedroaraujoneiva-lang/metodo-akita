# Omarchy 3: Setup de Dual GPUs com AMD e NVIDIA

- **Fonte:** https://akitaonrails.com/2026/01/21/omarchy-3-setup-de-dual-gpus-com-amd-e-nvidia/
- **Data:** 21/01/2026 · **Tipo:** post (anotação técnica)
- **Situação em 2026:** Atual · posição dele no início de 2026: Hyprland + NVIDIA ainda dá problemas (lock/DPMS); desktop na iGPU AMD e NVIDIA só para apps 3D/IA.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Hyprland com NVIDIA funciona, mas crasha ao desligar monitores (Hyprlock, navegador); a saída prática é rodar o desktop na iGPU AMD (ordem em `AQ_DRM_DEVICES`) e mandar só Blender/Bambu Studio/Plasticity para a NVIDIA via PRIME render offload, o que ainda libera VRAM para IA.

## Quando a LLM deve consultar este cartão
- Workstation Linux com iGPU + GPU NVIDIA (Wayland/Hyprland).
- Crashes ao acordar do bloqueio/DPMS com NVIDIA.
- Escolher qual GPU cada app usa.

## Regras práticas
1. Não brigue indefinidamente com bug de driver: se a iGPU dá conta do desktop, use-a como principal. [A]
2. Identifique as GPUs: `ls /dev/dri/by-path` + `lspci | grep -i vga` (ou `/sys/class/drm/card*/device/uevent`). [A]
3. No Hyprland, `env = AQ_DRM_DEVICES,/dev/dri/cardAMD:/dev/dri/cardNVIDIA` (AMD primeiro), comente variáveis NVIDIA globais e ligue os monitores na saída da placa-mãe. [A]
4. Para apps específicos, um script de offload (`__NV_PRIME_RENDER_OFFLOAD=1 __VK_LAYER_NV_optimus=NVIDIA_only __GLX_VENDOR_LIBRARY_NAME=nvidia "$@"`) e atalhos que o chamam. [A]
5. Ferramentas de IA (ComfyUI, Ollama, LM Studio) acham a NVIDIA sozinhas; com o desktop fora dela, sobra mais VRAM. [A]
6. Em X11/XLibre a NVIDIA vai bem; em Wayland/Hyprland ainda não é totalmente estável: uma segunda GPU AMD (ou iGPU) evita dor de cabeça. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Hyprland não funciona bem com NVIDIA | Crash do Hyprlock após DPMS, mesmo na 0.9.2 | jan/2026 | Atual (conferir versões novas) |
| iGPU AMD basta para o gerenciador de janelas | — | 2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Hyprland / Hyprlock / Aquamarine (`AQ_DRM_DEVICES`) | Desktop e bloqueio | Omarchy | — | Linux | Atual |
| PRIME render offload | App específico na dGPU | Apps 3D | — | Linux + NVIDIA | Atual |
| RTX 5090 + iGPU AMD Raphael | Hardware dele | — | — | — | — |
| ComfyUI, Ollama, LM Studio | IA local | NVIDIA | — | Linux | Atual |

## Receitas e comandos
```bash
lspci | grep -i vga ; ls /dev/dri/by-path
# ~/.config/hypr/hyprland.conf
env = LIBVA_DRIVER_NAME,radeonsi
env = AQ_DRM_DEVICES,/dev/dri/card2:/dev/dri/card1   # card2 = AMD primeiro
# ~/.local/bin/nvidia-load.sh
__NV_PRIME_RENDER_OFFLOAD=1 __VK_LAYER_NV_optimus=NVIDIA_only __GLX_VENDOR_LIBRARY_NAME=nvidia "$@"
# bindings.conf
bindd = SUPER SHIFT, B, Blender, exec, ~/.local/bin/nvidia-load.sh blender
```

## Como o Akita decidiria (heurísticas)
- Se o PM vai montar PC Linux para IA, ele separaria: desktop na iGPU/AMD, NVIDIA só para computação. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** separar funções entre GPUs é robusto.
- **Concordo em parte:** em notebook não dá para trocar o cabo de saída; lá o caminho é o modo híbrido do fabricante. [C]
- **Discordo / alternativa:** nada.

## Correções
| No original | Correto |
|---|---|
| "AMD 7850X3D" | Ryzen 9 7950X3D [C] |
| Terceiro binding rotulado "Blender" mas abre o Plasticity | Rótulo copiado; deveria ser "Plasticity" |

## Termos explicados para o PM
- **iGPU / dGPU:** vídeo integrado no processador / placa de vídeo separada.
- **DPMS:** desligar o monitor para economizar energia.
- **Render offload:** só aquele programa usa a placa forte; o resto fica na fraca.
- **VRAM:** memória da placa de vídeo, onde modelos de IA precisam caber.

## Ligações
- NVIDIA e Wayland - PCI Passthrough em VMs (2025)
- [Akitando #98] CPUs e GPUs (Optimus/PRIME) (2021)
