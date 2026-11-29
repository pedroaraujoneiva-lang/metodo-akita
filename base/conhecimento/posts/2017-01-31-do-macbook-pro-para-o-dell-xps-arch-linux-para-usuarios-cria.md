# Do MacBook Pro para o Dell XPS: Arch Linux para Usuários Criativos

- **Fonte:** https://akitaonrails.com/2017/01/31/do-macbook-pro-para-o-dell-xps-arch-linux-para-usuarios-criativos/
- **Data:** 31/01/2017 · **Tipo:** tutorial / review de hardware
- **Situação em 2026:** Datado · XPS 9550, Bumblebee/primusrun, BIOS Legacy, kernel 4.9 e flags de GRUB envelheceram (hoje: NVIDIA PRIME render offload, UEFI, Wayland com escala fracionada); as regras de compra (não comprar modelo recém-lançado, checar suporte Linux) e o balanço Mac × PC × Linux continuam úteis.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Dá para trocar o MacBook por um notebook PC com Linux (Dell XPS + Manjaro) inclusive para 3D, vídeo e foto (Blender, Kdenlive, Darktable, GIMP), mas espere bastante ajuste de drivers e HiDPI; quem é profissional criativo em movimento ainda fica melhor com Mac.

## Quando a LLM deve consultar este cartão
- O PM vai comprar notebook para rodar Linux.
- Configurar GPU NVIDIA híbrida no Linux.
- Escolher ferramentas criativas no Linux.
- Problemas com telas de alta resolução (HiDPI) e múltiplos monitores.

## Regras práticas
1. Não compre hardware no lançamento; espere pelo menos 3 meses para firmware e drivers estabilizarem, ainda mais para Linux. [A]
2. Escolha modelos com suporte Linux conhecido (Dell XPS, ThinkPad X1 na época); verifique a página do modelo na Arch Wiki antes. [A]
3. Desenvolvedor raramente precisa de GPU dedicada; ela importa para 3D, vídeo, jogos. [A]
4. Para hardware sem ajuste, Ubuntu é a aposta mais segura; Arch "puro" em notebook moderno dá trabalho; Manjaro (Arch com instalador e detecção de hardware) é o meio-termo. [A]
5. Com NVIDIA, prefira os drivers proprietários ao Nouveau; confirme que a versão do driver corresponde ao kernel instalado. [A]
6. Tela 4K no Linux com monitores de DPI diferentes ainda é problemática (2017); entenda isso antes de comprar o 4K. [A] Em 2026, GNOME/KDE no Wayland melhoraram muito a escala fracionada. [C]
7. Monitore uso de GPU com `watch -n 0.5 nvidia-smi`. [A]
8. Profissional criativo que depende de Final Cut/Logic e precisa de mobilidade: fique no Mac. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Nada supera a coesão hardware+software da Apple | HiDPI sem problemas, liga e usa | 2017 | Sim |
| XPS 15 tem tela 4K e SSD NVMe superiores ao MacBook; teclado mediano; touchpad bom para PC | Teste | 2017 | Modelo antigo |
| Kdenlive é o mais próximo de Premiere/Final Cut no Linux | — | 2017 | Sim; DaVinci Resolve também roda no Linux [C] |
| Darktable ≈ Lightroom; Blender rivaliza Maya | — | 2017 | Sim; Blender cresceu muito [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Dell XPS 15 9550 | Notebook | Linux em 2017 | Modelos recém-lançados | — | Antigo |
| Manjaro (MHWD) | Arch com instalador e detecção de hardware | Notebook moderno com Arch | — | Linux | Atual |
| Antergos, Arch Anywhere | Instaladores Arch | — | Falharam no teste | — | Extintos [C] |
| Bumblebee, primusrun, optirun | GPU híbrida Optimus | 2017 | — | Linux | Substituídos por PRIME render offload (`prime-run`) [C] |
| Drivers NVIDIA proprietários / Nouveau | GPU | Proprietário para desempenho | Nouveau para trabalho pesado (2017) | Linux | NVIDIA tem módulos abertos desde 2022 [C] |
| Powertop, acpid | Energia e suspensão | Notebooks | — | Linux | Atuais (TLP também) |
| Blender + CUDA, Kdenlive (MLT, movit), GIMP (GEGL/OpenCL), Darktable | Criação | Usuários criativos no Linux | Fluxo profissional dependente de Apple/Adobe | Linux | Atuais |
| Steam via Wine | Jogos | 2017 | — | Linux | Steam nativo + Proton [C] |

## Receitas e comandos
```bash
sudo mhwd -a pci nonfree 0300        # Manjaro: driver proprietário
sudo pacman -S blender cuda
sudo pacman -S kdenlive ladspa movit sox ffmpeg frei0r-plugins
primusrun kdenlive                    # 2017; hoje: prime-run kdenlive [C]
watch -n 0.5 nvidia-smi
```
Configurações de BIOS (Legacy, Secure Boot off) eram necessárias em 2017; hoje a maioria das distros instala com UEFI e Secure Boot. [C]

## Como o Akita decidiria (heurísticas)
- Se o PM quiser o notebook que acabou de sair para rodar Linux, ele diria para esperar. [A]
- Se o PM for editor de vídeo profissional, ele recomendaria Mac. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** esperar hardware amadurecer, checar Arch Wiki, drivers proprietários NVIDIA.
- **Atualização:** fabricantes vendem notebooks com Linux certificado (Dell, Lenovo, System76, Framework); Framework é opção popular entre devs Linux. [C]

## Termos explicados para o PM
- **GPU híbrida (Optimus):** notebook com uma placa de vídeo econômica (Intel) e outra potente (NVIDIA) que liga só quando necessário.
- **HiDPI:** telas com muitos pixels por polegada; exigem "escala" para o texto não ficar minúsculo.
- **BIOS/UEFI:** firmware que liga o computador antes do sistema operacional.

## Ligações
- Arch Linux: A Melhor Distro de Todas · https://akitaonrails.com/2017/01/10/arch-linux-a-melhor-distro-de-todas/
- Habilitando a GPU Optimus NVIDIA no Dell XPS 15 com Linux · https://akitaonrails.com/2017/03/14/habilitando-a-gpu-optimus-nvidia-no-dell-xps-15-com-linux-ate-na-bateria/
- Começando com Blender · https://akitaonrails.com/2017/06/21/comecando-com-blender/
