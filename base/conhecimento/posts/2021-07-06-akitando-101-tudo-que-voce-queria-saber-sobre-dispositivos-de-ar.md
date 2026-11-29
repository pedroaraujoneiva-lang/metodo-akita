# [Akitando #101] Tudo que Você Queria Saber Sobre Dispositivos de Armazenamento

- **Fonte:** https://akitaonrails.com/2021/07/06/akitando-101-tudo-que-voce-queria-saber-sobre-dispositivos-de-armazenamento/ · vídeo https://www.youtube.com/watch?v=c3hOS8BGbZo
- **Data:** 06/07/2021 · **Tipo:** transcrição Akitando #101 (continua o episódio anterior sobre seus NAS, que não está neste lote)
- **Situação em 2026:** Atual · MBR/GPT, UEFI/Secure Boot, RAID, DAS/NAS/SAN, SSD x NVMe e block storage continuam valendo; só as velocidades de USB/Thunderbolt/NVMe subiram.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Do boot (BIOS/MBR x UEFI/GPT, Secure Boot) ao armazenamento (RAID 0/1/10/5, DAS, NAS, SAN, SSD, NVMe, USB, Thunderbolt, Ethernet), ele explica a sopa de letrinhas para que o programador saiba onde um problema de disco pode estar e não trabalhe por superstição.

## Quando a LLM deve consultar este cartão
- Montar backup da empresa ou do PM (NAS, RAID, nuvem).
- Escolher disco/servidor: HD x SSD x NVMe; quanto de redundância.
- Configurar VM na nuvem: disco efêmero x volume persistente (AWS EBS e similares).
- Instalar Linux/dual boot, problemas de boot, Secure Boot.
- Diagnosticar lentidão de I/O (aplicação, SO, cache, rede do NAS).
- Escolher cabos/portas (USB, Thunderbolt, Ethernet) para mover arquivos grandes.

## Regras práticas
1. Todo disco (HD, SSD, NVMe) vai morrer um dia; tenha backup periódico. [A]
2. RAID não substitui backup, mas protege contra falha de disco: RAID 1 espelha (perde metade do espaço), RAID 5 usa paridade (perde ~1 disco), RAID 10 junta desempenho e redundância. [A] RAID 0 (stripe) nunca para dados importantes: um disco morre, perde tudo. [A]
3. Nunca jogue fora originais (vídeos brutos, fontes, dados de origem); profissionais guardam tudo. [A]
4. Máquina velha: o upgrade que mais vale é trocar HD mecânico por SSD (≈10×) ou NVMe. [A]
5. Em VM de nuvem, disco local da instância é volátil; dados que precisam sobreviver vão para volume persistente (EBS) ou armazenamento de objetos. [A EBS · C objetos]
6. Mantenha Secure Boot ligado; ele impede rootkits de trocar kernel/drivers no boot. Desconfie de software que exige desligá-lo. [A]
7. Não espete pendrive desconhecido em máquina de trabalho (USB/Thunderbolt podem injetar malware). [A]
8. Use GPT (não MBR) em discos novos; MBR limita a 2 TB e 4 partições. [A]
9. Apagar partição só apaga o "índice"; os dados continuam lá até serem sobrescritos (útil para recuperar; perigoso ao descartar disco). [A base · D descarte]
10. Para trabalhar direto em arquivos enormes pela rede (vídeo 4K/8K), precisa Ethernet 10 Gbit; para backup, 1 Gbit e até Wi-Fi bastam. [A]
11. SSD: SLC dura mais e é mais caro; QLC cabe mais e dura menos. Escolha conforme volume de escrita. [A]
12. Entenda as camadas (app, SO, cache, rede, disco) para diagnosticar; não "tente tudo até grudar". [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Usa NAS (Synology) só para backup, RAID 5 | Não edita direto do NAS | 2021 | Escolha pessoal válida |
| ZFS é o melhor filesystem para muitos discos | Paridade flexível | 2021 | Sim (ver #103) |
| Anti-cheat que exige desligar Secure Boot é "tosco" e intrusivo | Desliga segurança da máquina | 2021 | Em parte datado: hoje vários anti-cheats exigem Secure Boot ligado [C] |
| Cache de escrita do SO vale o risco no desktop, não no servidor | Queda de energia perde dados em cache | 2021 | Sim; em servidor use no-break e controle de `fsync` [C] |
| Programador não deve confiar cegamente em abstração | Precisa saber onde está o problema | 2021 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| MBR / BIOS | Boot e partições antigos | Máquinas legadas | Discos > 2 TB | — | Legado |
| GPT / UEFI / ESP | Boot e partições modernos | Sempre | — | Todos | Padrão |
| Secure Boot | Verificar assinatura do boot | Sempre | — | UEFI | Atual (Windows 11 exige) [C] |
| TianoCore EDK2 | UEFI aberto (VMs) | Virtualização | — | Linux/QEMU | Atual |
| RAID 0/1/5/10 | Desempenho/redundância | Servidores, NAS | RAID 0 para dados | — | Atual |
| Synology, Drobo | NAS caseiro | Backup doméstico/pequena empresa | — | Linux embarcado | Synology ativo; Drobo faliu em 2023 [C] |
| SSD SATA / NVMe (M.2) | Armazenamento rápido | Sempre que possível | — | — | NVMe PCIe 4/5 chega a 7-14 GB/s [C] |
| USB 2/3.x, USB-C, Thunderbolt 3/4 | Conexão de periféricos | DAS, monitores | — | — | USB4 e Thunderbolt 5 (até 80-120 Gbit/s) já existem [C] |
| Ethernet Cat5e/6/6A/7/8 | Rede cabeada | NAS, escritório | — | — | Atual |
| AWS EC2 + EBS | VM + disco persistente em bloco | Servidores na nuvem | — | AWS | Atual |

## Receitas e comandos
- Ver partições: `fdisk -l` / `lsblk`; montar ESP: `mount /dev/sdXN /boot/efi`; atualizar boot: `update-grub` (Debian/Ubuntu). [A em parte · C]
- GUID do ESP: `C12A7328-F81F-11D2-BA4B-00A0C93EC93B`. [A, abreviado no vídeo]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "um servidor de arquivos para o escritório", ele pensaria em NAS com RAID 5 (ou ZFS) e backup separado. [D]
- Se o PM quiser economizar usando RAID 0, ele vetaria para dados importantes. [A]
- Se o PM perguntar se pode apagar os brutos depois de entregar, ele diria para nunca apagar originais. [A]
- Se a aplicação na nuvem perder arquivos ao reiniciar, ele checaria se gravava em disco efêmero em vez de volume persistente. [A base · D diagnóstico]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** backup, RAID com redundância, SSD como upgrade, entender camadas.
- **Complemento:** RAID protege contra falha de disco, não contra exclusão, ransomware ou incêndio. Siga a regra 3-2-1 (3 cópias, 2 mídias, 1 fora do local). [C]
- **Complemento:** para empresa pequena, backup em nuvem (S3, Backblaze B2) com versionamento costuma ser mais simples que NAS próprio. [C]

## Correções
| No original | Correto |
|---|---|
| GPT ocupa ~32 setores = "16 megabytes" | 34 setores × 512 B ≈ 17 KB; partições costumam começar em 1 MiB por alinhamento |
| No Mac a ESP é HFS+ | A ESP é FAT32 em todos os sistemas; o macOS atual usa APFS na partição principal |
| No Linux a ESP é o `/boot` | Costuma ser montada em `/boot/efi` (ou `/boot` em algumas distros) |
| USB-C saiu "3 ou 4 anos atrás" | Especificação de 2014 |
| Cat6A/Cat7 "abaixo de 50 m sobe para 100 Gbit" | Cat6A/7: 10 Gbit até 100 m; Cat8: 25/40 Gbit até 30 m |
| Synology "reserva uns 5 giga" para redundância | RAID 5 com 4 discos de 4 TB reserva o equivalente a 1 disco (4 TB, 25%) |
| Servidor ZFS com 8 discos de paridade aguenta 8 falhas simultâneas | Depende do arranjo: cada vdev RAID-Z aguenta 1 a 3 falhas; 8 de paridade em vários vdevs não garante 8 falhas quaisquer |
| SATA 3 "750 MB/s" | 6 Gbit/s ≈ 600 MB/s úteis |
| AMD "Epic Threadripper" | EPYC ou Threadripper (linhas diferentes) |

## Termos explicados para o PM
- **Partição / volume:** partição é um pedaço do disco; volume é como o sistema enxerga um espaço utilizável (pode juntar vários discos).
- **MBR / GPT:** formatos da "tabela de conteúdo" do disco; GPT é o moderno.
- **BIOS / UEFI:** o primeiro programa que roda ao ligar o computador.
- **Secure Boot:** checagem de assinatura para só iniciar sistemas confiáveis.
- **Rootkit:** malware que se instala antes ou dentro do núcleo do sistema.
- **RAID:** juntar discos para ganhar velocidade e/ou segurança.
- **DAS / NAS / SAN:** disco ligado direto / disco na rede / rede de armazenamento de data center.
- **SSD / NVMe:** discos sem partes móveis; NVMe usa o barramento PCIe e é bem mais rápido.
- **Block storage:** disco virtual que o servidor enxerga como um HD (ex.: EBS).

## Ligações
- Akitando #102 (FAT): https://akitaonrails.com/2021/07/20/akitando-102-entendendo-sistemas-de-arquivos-fat/
- Akitando #103 (de FAT a ZFS): https://akitaonrails.com/2021/08/03/akitando-103-todos-os-sistemas-de-arquivos-de-fat-a-zfs/
- Akitando #97 (memória, segmento:offset, boot em 0000:7C00): https://akitaonrails.com/2021/05/13/akitando-97-so-precisamos-de-640-kb-de-memoria-16-bits-ate-64-bits/
