# Coisas que "Iniciantes" Ignoram sobre PCs

- **Fonte:** https://akitaonrails.com/2025/09/14/coisas-que-iniciantes-ignoram-sobre-pcs/
- **Data:** 14/09/2025 · **Tipo:** post (guia/ensaio)
- **Situação em 2026:** Atual, com prazo curto · os conceitos (lanes PCIe, MT/s, GB × GiB, SATA × NVMe, USB × Thunderbolt, fonte, refrigeração) duram; modelos e preços de 2025 envelhecem rápido, como o próprio autor avisa. Há vários erros de detalhe (ver Correções).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Não existe "o PC certo para você": aprenda o que cada componente faz (CPU, placa-mãe, RAM, armazenamento, portas, GPU, fonte, refrigeração), desconfie dos números de marketing, nunca compre peça genérica barata, e compre o melhor que seu orçamento permite; "o melhor PC é aquele que você pode comprar".

## Quando a LLM deve consultar este cartão
- O PM perguntar "que computador eu compro para programar?".
- Dimensionar uma máquina para Docker, LLMs locais, edição de vídeo.
- Explicar ao PM por que o SSD de "1 TB" aparece como 931 GB, ou por que a rede de 1 Gbps não copia a 1 GB/s.
- Escolher mini-PC × desktop × notebook.
- Comprar armazenamento, cartão SD, cabos ou fonte.

## Regras práticas
1. Ninguém pode escolher o PC por você; entenda os componentes e o seu uso. Com dinheiro sobrando, compre o melhor; sem, compre exatamente o que pode e tire o máximo. [A]
2. CPU: olhe núcleos, clock e geração; compre o mais recente possível. Núcleo ≠ thread (SMT dá 2 threads por núcleo, mas não dobra o desempenho). [A]
3. Prefira plataforma com PCIe 4.0 ou 5.0; evite CPUs de servidor usadas (Xeon/EPYC antigos): PCIe 3.0, clock baixo, consumo alto, placa e RAM ECC caras, sem recursos de desktop. [A]
4. Placa-mãe: compatível com a CPU e, se possível, com a próxima geração (consulte o roadmap). Na dúvida, formato ATX; Mini-ITX só para quem sabe. Veja Ethernet (2,5 GbE ou 10 GbE para vídeo), Wi-Fi 6/7, USB 3.2 Gen 2/USB4, TPM 2.0, Secure Boot. [A]
5. RAM: DDR5; 16 GB é o novo mínimo, 32 GB o ponto ideal, 64 GB para quem roda muitos containers pesados. ECC não é necessária no uso pessoal. [A]
6. Desconfie de unidades de marketing: MT/s não é MB/s nem MHz (DDR5-6000 = 3000 MHz); armazenamento usa GB decimal (1 TB = 931 GiB). [A]
7. Armazenamento: NVMe (PCIe) para o sistema e projetos; SATA SSD (~550 MB/s) e HD (150-200 MB/s) para volume. Velocidades anunciadas são sequenciais; com arquivos pequenos caem muito. NVMe PCIe 4.0 é o custo-benefício de 2025. Tamanho comum: M.2 2280. [A]
8. Nunca compre SSD, cartão SD ou fonte genéricos e baratos demais (capacidade falsa, sem DRAM, controlador ruim). Marcas: Samsung, Crucial, WD, SanDisk; ele evita Kingston. [A]
9. Cartão SD: leia os selos (SDXC, UHS-I/II, U3, V30/V90, A1/A2); para vídeo, classe V. [A]
10. Porta USB-C não diz a velocidade; leia o manual (USB 3.2 Gen 1/2, 2×2, USB4, Thunderbolt). Thunderbolt importa para eGPU, armazenamento externo de vídeo e vários monitores 4K. [A]
11. GPU: mínimo 12 GB de VRAM; 16 GB para criação de conteúdo; 24-32 GB para LLMs locais maiores. NVIDIA tem CUDA e DLSS; AMD tem melhor custo e suporte no Linux (ROCm ainda limitado). GPU de notebook com o mesmo nome rende 30-50% menos. [A]
12. Fonte de marca (Seasonic, Corsair, Cooler Master, be quiet!, EVGA), 80 Plus Gold ou melhor, com folga: ~550-650 W (máquina de entrada), 750-850 W (média), 1000 W+ (topo). Nunca misture cabos modulares entre marcas. [A]
13. Quase toda a energia vira calor: não economize em refrigeração. Ele prefere air cooler Noctua a water cooler (menos peças móveis). Pasta térmica boa, espalhada por igual; metal líquido só para quem sabe. [A]
14. Notebook esquentando e caindo de clock: faça undervolting (ThrottleStop, intel-undervolt, amdctl). [A]
15. Mini-PCs (Beelink, Intel NUC, Minisforum) são boa alternativa para programar e para servidor caseiro; OCuLink permite GPU externa com menos perda que Thunderbolt. [A]
16. Não confie em qualquer "tech reviewer"; pesquise em fontes técnicas. Erre, aprenda e acerte no próximo. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Preço é quase sempre proporcional à qualidade | Não há almoço grátis | 2025 | Em geral sim, com exceções de marca [C] |
| Prefere CPUs AMD (Ryzen) | Eficiência seguida | 2025 | Opinião válida em 2025-2026 [C] |
| "Time verde" em GPU | CUDA, DLSS, uso em IA | 2025 | Opinião; para IA local, NVIDIA segue mais simples [C] |
| Water cooler (AIO) é perda de tempo; a moda é por causa do RGB | Precisa de ventoinhas de qualquer jeito | 2025 | Opinião forte; AIOs bons rendem igual ou melhor em CPUs muito quentes [C] |
| Mini-PC de ~R$ 5-6 mil basta para programador médio | Ele usa um NUC como servidor | 2025 | Sim |
| "Melhor programador" aprende a extrair o máximo do hardware; hardware fraco ensina mais | Experiência dele | recorrente (#149) | Opinião |
| Recomenda instalar Omarchy num Beelink | Fica "redondo" | 2025 | Opinião (ver série Omarchy) |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `lscpu`, `dmidecode -t baseboard/memory` | Identificar CPU, placa, RAM | Diagnóstico | — | Linux | Atual |
| NVMe PCIe 4.0 (980/990 PRO, SN850X) | Disco principal | Sempre | Genéricos | — | Atual |
| PCIe 5.0 NVMe | Disco muito rápido | Raramente compensa | Orçamento limitado | — | Atual, caro |
| Thunderbolt 4/5, USB4 | Periféricos rápidos | eGPU, vídeo | — | — | Atual |
| OCuLink | GPU externa via PCIe x4 | Mini-PC + eGPU | GPUs topo (banda insuficiente) | — | Atual |
| Noctua NH-D15 G2, pastas Thermal Grizzly | Refrigeração | CPUs potentes | Metal líquido sem prática | — | Atual |
| ThrottleStop, intel-undervolt, amdctl | Undervolting | Notebook quente | — | Windows / Linux | Atual |
| Beelink SER8/SER9, Intel NUC 13, Minisforum UM780 | Mini-PCs | Programar, homelab | Jogos pesados (sem eGPU) | — | Atual (preços mudam) |
| Ollama, LM Studio, Aider | LLMs locais | Com GPU de muita VRAM | — | Todos | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "me indica um computador", ele devolveria a pergunta: qual o uso e quanto pode gastar? E explicaria os componentes. [A]
- Para um PM que só programa e roda alguns containers, ele apontaria um mini-PC com Ryzen recente, 32 GB e NVMe PCIe 4.0. [A/D]
- Se o PM quiser LLM local, ele priorizaria VRAM (24 GB+). [A]
- Se uma peça for barata demais, ele trataria como golpe. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** desconfiança de marketing e de genéricos, folga na fonte, RAM e VRAM como prioridade conforme o uso, mini-PCs.
- **Concordo em parte:** vários números e nomes estão errados (ver Correções); a LLM deve usar os valores corrigidos ao orientar compras.
- **Discordo / alternativa:** para o PM (que não é técnico), o mais prático costuma ser um notebook ou mini-PC pronto, ou um Mac com Apple Silicon e 32 GB+ de memória unificada (bom para LLMs locais e desenvolvimento); montar PC só se gostar do processo. Ganha-se simplicidade; perde-se capacidade de upgrade.

## Correções
| No original | Correto |
|---|---|
| "Ryzen 9 7850X3D" / "9850X3D" | Ryzen 9 7950X3D (o próprio `lscpu` mostra) / 9950X3D |
| PCIe 4.0 "lançado em 2017 no Ryzen 3000/X570"; PCIe 5.0 "2019 no Alder Lake e Ryzen 7000" | As especificações são de 2017 e 2019; nos PCs de consumo chegaram em 2019 (Ryzen 3000) e em 2021-2022 (Alder Lake, Ryzen 7000) |
| Rede de "1 Gbps = 1 GiB/s" | Rede usa bits decimais: 1 Gbps ≈ 125 MB/s (≈119 MiB/s) |
| "Os melhores HDs são pau a pau com um SSD médio"; latência de HD "1 a 2 ms" | Um SSD SATA faz ~550 MB/s contra ~200-280 MB/s do HD, e acesso aleatório é muito mais rápido; latência típica de HD é ~4-12 ms |
| RTX 4090 "desenhada para PCIe 5.0 x16"; RTX 4060 "para PCIe 4.0 x4" | RTX 4090 é PCIe 4.0 x16; RTX 4060 é PCIe 4.0 x8 |
| RTX 5090 "não tem mais VRAM que a 4090" | 5090 tem 32 GB contra 24 GB da 4090 (o próprio post diz isso depois) |
| "AMD EPIC" | AMD EPYC |
| Windows 11 exige "TPU 2.0" | TPM 2.0 |
| Formato "micro-ITX" | Mini-ITX |
| Thunderbolt "exclusividade da Intel" | Thunderbolt 3 virou base aberta do USB4; há portas USB4 compatíveis em plataformas AMD |
| "Intel não tem nada disso" (upscaling) | Intel tem XeSS (o próprio post cita depois) |
| "Irix Xe" | Iris Xe |
| Razer Blade 16 "tem o mesmo Ryzen AI Max" | Conferir: o Blade 16 de 2025 usa Ryzen AI 9 HX 370; o Ryzen AI Max+ 395 está no ROG Flow Z13 |

## Termos explicados para o PM
- **Lanes PCIe:** "pistas" que ligam o processador à placa de vídeo e ao SSD; mais pistas e geração mais nova = mais banda.
- **MT/s:** milhões de transferências por segundo; número de marketing da memória.
- **GB × GiB:** 1 GB = 1 bilhão de bytes; 1 GiB = 1.073.741.824 bytes.
- **NVMe:** SSD ligado direto ao PCIe, muito mais rápido que o SATA.
- **VRAM:** memória da placa de vídeo; limita o tamanho de modelos de IA locais.
- **TDP/TGP:** quanto o chip consome e precisa dissipar em calor.
- **Undervolting:** reduzir a tensão para o chip esquentar menos e manter o clock.
- **eGPU / OCuLink:** placa de vídeo externa / conexão direta ao PCIe para ela.

## Ligações
- Configuração da BIOS do meu PC - X670E Aorus Xtreme: https://akitaonrails.com/2025/04/17/configuracao-da-bios-do-meu-pc-x670e-aorus-xtreme/
- [Akitando] #146 - Protegendo e Recuperando Dados Perdidos (SSDs falsos): https://akitaonrails.com/2023/10/19/akitando-146-protegendo-e-recuperando-dados-perdidos-git-backup-btrfs/
- [Akitando] #137 - GPU Passthrough (núcleos e cache L3): https://akitaonrails.com/2023/02/01/akitando-137-games-em-maquina-virtual-com-gpu-passthrough-entendendo-qemu-kvm-libvirt/
