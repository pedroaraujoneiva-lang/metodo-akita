# [Akitando #98] A Longa História de CPUs e GPUs | Jogos de Windows em Linux??

- **Fonte:** https://akitaonrails.com/2021/05/26/akitando-98-a-longa-historia-de-cpus-e-gpus-jogos-de-windows-em-linux/
- **Data:** 26/05/2021 · **Tipo:** transcrição Akitando #98
- **Situação em 2026:** Datado · a história (SGI, 3dfx, OpenGL, shaders, GPGPU, Vulkan, Wine/DXVK/Proton) e a parte de térmica/throttling são atemporais; a configuração NVIDIA Optimus no Linux (Bumblebee, optimus-manager, "NVIDIA só funciona em X.org") está superada.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Rodar jogos de Windows no Linux com Steam/Proton é o resultado de 30 anos de história de GPUs: APIs abertas (OpenGL → Vulkan) e camadas de tradução (Wine + DXVK) venceram a tentativa de reimplementar o Windows; e o "kernel" de CUDA de quem faz IA é, no fundo, um shader de placa de vídeo.

## Quando a LLM deve consultar este cartão
- Escolher notebook para trabalho pesado (compilar, renderizar, IA local): térmica, TDP, throttling.
- Explicar CPU × GPU, CUDA × OpenCL, por que IA usa GPU NVIDIA.
- Decidir API gráfica ou camada de compatibilidade (Vulkan, Metal, DirectX, MoltenVK, ANGLE, DXVK, WebGPU).
- Rodar jogos/apps Windows no Linux (Wine, Proton).
- Configurar GPU NVIDIA em notebook com Linux (ver também os cartões de 2025–2026 sobre Omarchy).

## Regras práticas
1. Não compare máquinas pelo GHz nominal: existe clock base, faixa e turbo; o que manda no uso pesado é a solução térmica e o TDP configurado. Máquina que vive em throttling fica lenta, quente, barulhenta e sem bateria. [A]
2. Notebook fino (ultrabook) serve para uso leve (navegador, Office: ~30% de CPU); para compilar, renderizar ou jogar, prefira máquina com dissipação maior. [A]
3. Se o notebook superaquece, trocar a pasta térmica por uma boa (Thermal Grizzly, Noctua, Arctic) ajuda. Metal líquido conduz eletricidade: só com isolamento e experiência. [A]
4. i3/i5/i7/i9 e Ryzen 3/5/7/9 são nomes de marketing; compare a geração e o modelo. Um i5 novo pode bater um i7 antigo. [A]
5. Código para GPU: CUDA prende você à NVIDIA; para ser compatível com AMD, use um padrão aberto (OpenCL na época). [A]
6. Para um app gráfico multiplataforma, o "mundo ideal" em 2021: programar em Vulkan e usar MoltenVK no Mac; app OpenGL antigo pode usar ANGLE; app DirectX 9–11 pode rodar via DXVK. Ou use uma engine (Unity/Unreal) que cuida disso. [A]
7. Reimplementar uma plataforma gigante e que muda todo dia (Windows) é corrida perdida; traduzir uma camada bem definida (DirectX → Vulkan) é viável. [A + D]
8. Valorizar software livre + GPU no Linux em 2021 = AMD (drivers Mesa abertos). NVIDIA exige driver proprietário, e CUDA também é proprietário. [A]
9. Notebook com duas GPUs no Linux: deixe a integrada como principal e mande só o app pesado para a NVIDIA (render offload), para economizar bateria. [A]
10. Primeira execução de jogo via Proton compila/converte shaders; travadinhas no começo ou espera inicial são normais (cache de shaders). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Jogos de Windows rodam no Linux quase na mesma performance, às vezes melhor | Testou com Steam + Proton-GE + DXVK no ThinkPad X1 Extreme | 2021 | Sim, e melhorou (Steam Deck, SteamOS) [C] |
| Intel ficou complacente nos 14 nm e perdeu para TSMC/AMD/Apple | Atraso de processo, recusa do iPhone | 2016–2021 | Fato histórico; a Intel voltou a competir em 2025–2026 segundo o próprio Akita ("A Volta da Intel") |
| NVIDIA não é amiga da comunidade Linux | Driver fechado, Wayland atrasado | 2021 | Melhorou muito (módulos de kernel abertos, Wayland funcional) [C] |
| X.org é legado monolítico; Wayland é o futuro | Até lógica de impressora no X | 2021 | Sim; Wayland virou padrão [C] |
| SLI/CrossFire nunca foi estável, ainda bem que desistiram | — | 2021 | Sim |
| OpenGL ≈ Java, Metal ≈ Swift, DX11 ≈ C#, Vulkan/DX12 ≈ C++ | Analogia de nível de abstração | 2021 | Boa analogia |
| Java era a promessa de "escrever uma vez" que não se cumpriu para apps/jogos | VM desperdiça o que o SO faz | 2021 | Opinião |
| Quem esnoba gamer devia saber que IA nasceu de técnicas de jogos | Kernel = shader | 2021 | Sim (ainda mais em 2026) [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Steam + Proton / Proton-GE | Rodar jogos de Windows no Linux | Jogos sem anticheat de kernel | Jogos com anticheat que bloqueia Linux [C] | Linux | Atual (Proton-GE continua) |
| Wine | Traduzir chamadas do Windows | Apps Windows no Linux/Mac | Apps que dependem de drivers/serviços do Windows | Linux, macOS | Atual |
| DXVK | DirectX 9–11 → Vulkan | Jogos DX no Linux | — | Linux (e Windows) | Atual; DX12 via VKD3D-Proton [C] |
| Vulkan | API gráfica de baixo nível multiplataforma | Engines, apps exigentes | Projeto pequeno (verboso; use engine) [D] | Linux, Windows, Android | Atual |
| Metal | API gráfica da Apple | Apps só Apple | Multiplataforma | macOS/iOS | Atual |
| MoltenVK | Vulkan sobre Metal | Portar Vulkan para Mac | — | macOS | Atual |
| ANGLE / MetalAngle | OpenGL ES → outros backends | WebGL, apps OpenGL antigos | — | Navegadores | Atual |
| WebGPU | API gráfica/compute unificada para web | Gráficos na web | — | Navegadores | Lançado nos principais navegadores em 2023–2025 [C] |
| CUDA | Computação na GPU NVIDIA | IA/ML | Quer portabilidade AMD | Linux/Windows | Atual, domina IA |
| OpenCL | Computação em GPU portátil | Portabilidade | — | Todos | Perdeu espaço (ROCm, Vulkan compute, SYCL) [C] |
| Mesa | Drivers abertos Intel/AMD | Linux | — | Linux | Atual (inclui NVK para NVIDIA) [C] |
| Nouveau | Driver aberto NVIDIA por engenharia reversa | — | Jogos/CUDA | Linux | Sendo substituído por nova base (NVK/Nova) [C] |
| Bumblebee/optirun/primusrun, bbswitch | Optimus antigo | — | Hoje | Linux | Obsoleto |
| nvidia-prime / prime-run, optimus-manager | Optimus via PRIME render offload | Notebook híbrido | — | Linux | prime-run atual; optimus-manager pouco usado [C] |
| xow | Dongle do controle Xbox One | — | Rodar como daemon (consumia CPU) | Linux | Substituído por xone [C] |
| Thermal Grizzly Kryonaut | Pasta térmica | Troca de pasta | — | Hardware | Atual |

## Receitas e comandos
```bash
# Render offload NVIDIA (driver > 435), modo híbrido — válido em 2021, ainda funciona [C]
prime-run <programa>
# ou, manualmente:
__NV_PRIME_RENDER_OFFLOAD=1 __VK_LAYER_NV_optimus=NVIDIA_only <programa>
optimus-manager --status    # ver o modo atual (pacote varia por distro)
```
- Ele avisa: tutoriais com `optirun`/`primusrun` são antigos, e "o que explico só vale para 2021". [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir notebook para dev pesado, ele olharia térmica e TDP antes do nome do processador. [A]
- Se o PM quiser rodar jogo/app Windows no Linux, ele tentaria Steam/Proton (ou Wine) antes de VM com passthrough. [A]
- Se o PM priorizar software livre no Linux, ele indicaria GPU AMD; se precisar de CUDA/IA, NVIDIA com driver proprietário. [A]
- Se o PM pedir app gráfico multiplataforma, ele sugeriria uma engine ou Vulkan + camadas de tradução. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** traduzir camadas vence reimplementar; térmica manda no desempenho real; kernel de IA = shader.
- **Concordo em parte:** "NVIDIA não funciona em Wayland". Desde ~2022–2024 o driver suporta GBM/explicit sync e Wayland funciona; a NVIDIA também publicou módulos de kernel abertos. Em 2025–2026 o próprio Akita usa Hyprland/Omarchy (Wayland) com NVIDIA, com ressalvas (ver "NVIDIA e Wayland" e "Omarchy 3: Dual GPUs"). [C]
- **Discordo / alternativa:** "WebGPU começou em 2009". O que existia era o trabalho do WebGL (2009–2011); o WebGPU começou por volta de 2017. [C]

## Correções
| No original | Correto |
|---|---|
| "TSMC chinesa" | TSMC é de Taiwan |
| i9-9990K | i9-9900K |
| A4 "baseado no ARM Cortex V8" | Baseado no Cortex-A8 [C] |
| A8 de 2016, "2ª geração 64 bits"; "Do A7 foram 13 gerações" | A8 é de 2014 (iPhone 6); o primeiro 64 bits foi o A7 (2013); do A7 ao A14 são 8 gerações [C] |
| "Intel Irix" | Intel Iris (Irix era o Unix da SGI) |
| Monitor VGA de 800×600 e 256 cores | VGA: 640×480 com 16 cores ou 320×200 com 256 cores; 800×600 é SVGA [C] |
| "Citra" como emulador de Wii U | Citra é de 3DS; Wii U é o Cemu |
| Android/Dalvik "usa um compilador para gerar binário nativo" | Dalvik era uma VM com JIT; a compilação antecipada para nativo veio com o ART (Android 5) [C] |
| "ATI, Array Technologies Inc" | Array Technology Inc. (depois ATI Technologies) |
| "jovo" | jogo |
| "renderização offline batizada de Prime" | PRIME render offload (descarregar a renderização para outra GPU); não é "offline" |

## Termos explicados para o PM
- **Throttling:** a CPU reduz a própria velocidade para não queimar quando esquenta demais.
- **TDP:** limite de energia/calor que o fabricante configura para o chip.
- **Shader / kernel:** programinha que a GPU roda em paralelo para cada pixel ou cada item de dados.
- **API gráfica (OpenGL, DirectX, Vulkan, Metal):** "idioma" que o programa usa para pedir desenhos à GPU.
- **Camada de tradução (Wine, DXVK, Proton):** intérprete que converte pedidos feitos para o Windows em pedidos que o Linux entende.
- **Optimus / PRIME:** sistema de notebook com duas GPUs; a forte desenha, a fraca mostra na tela.

## Ligações
- [Akitando #89] Introdução a Videogames e Emuladores (2020)
- [Akitando #114] O Melhor Setup Dev com Arch e WSL2 (2022)
- NVIDIA e Wayland - Problemas pra PCI Passthrough em VMs (2025)
- Omarchy 3: Setup de Dual GPUs com AMD e NVIDIA (2026)
- A Volta da Intel: ARM64 vs X86-64 (2026)
