# Otimizando o Linux para Computadores Lentos

- **Fonte:** https://akitaonrails.com/2017/01/17/otimizando-o-linux-para-computadores-lentos/
- **Data:** 17/01/2017 · **Tipo:** tutorial
- **Situação em 2026:** Datado · schedulers citados (CFQ, noop, MuQSS, CFS) foram removidos ou substituídos e a extensão The Great Suspender virou malware e foi banida em 2021; o raciocínio "responsividade ≠ desempenho, o gargalo é I/O e RAM, meça antes" é atemporal.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Desktop lento quase nunca é CPU: é falta de RAM, disco lento e processos de fundo brigando por I/O; ajuste swap e schedulers, controle os vilões de fundo e, sobretudo, compre RAM e SSD.

## Quando a LLM deve consultar este cartão
- O PM reclama que o computador de desenvolvimento está lento ou travando.
- Escolher hardware para desenvolver.
- Diagnosticar lentidão em servidor ou máquina Linux.
- Discutir "desempenho x previsibilidade" (latência).

## Regras práticas
1. Antes de trocar qualquer coisa, meça: `htop` (CPU/RAM por processo) e `iotop` (quem está usando disco). [A]
2. Desktop precisa de responsividade (resposta previsível), servidor precisa de throughput; não use a mesma regulagem para os dois. [A]
3. A CPU raramente é o gargalo para dev ou usuário comum; o gargalo costuma ser I/O. [A]
4. Para manter apps na RAM em máquina com pouca memória: `vm.swappiness=1` e `vm.vfs_cache_pressure=50`. É troca entre desempenho e responsividade. [A]
5. Pen drive/cartão travando a máquina: limite os "dirty bytes" (`vm.dirty_background_bytes=16777216`, `vm.dirty_bytes=50331648`). [A]
6. Nunca desligue o journaling do sistema de arquivos para ganhar velocidade: arrisca corromper dados. [A]
7. Rebaixe a prioridade de CPU e disco de programas de sincronização/indexação (`ionice -c 3`, `cpulimit`, ou o daemon Ananicy). [A]
8. Faça a sincronização inicial pesada (Dropbox, indexadores) fora do horário de uso, ex.: no fim de semana. [A]
9. Não escolha ambiente gráfico por desempenho: o maior consumidor de RAM é o navegador com abas abertas e os apps feitos em Electron. [A]
10. Não instale dois ambientes gráficos no mesmo sistema; os serviços de fundo de ambos sobem. [A]
11. Questione o "cânone" repetido sem medir (ex.: "GNOME é lento"). [A]
12. A melhor otimização é hardware: 16 GB de RAM como equilíbrio e SSD rápido (NVMe/M.2). [A, valor de 2017]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Tempo real = previsível, não rápido | Picos aleatórios estragam mídia | Atemporal | Sim |
| macOS é ótimo para mídia e ruim para servidor | Ajustado para soft real-time | 2017 | Em linhas gerais [C] |
| Use GNOME 3, não XFCE "por desempenho" | Navegador consome mais que o desktop | 2017 | Sim |
| Prefira desktop com Wayland, saia do X11 | Legado ruim do X11 | 2017 | Sim; Wayland virou padrão nas grandes distros [C] |
| Tudo em JavaScript é lento | GJS/extensões | 2017 | Exagero; o problema é quantidade de extensões [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| htop / iotop | Ver consumo por processo | Sempre, antes de ajustar | — | Linux | Atual (também `btop`) [C] |
| sysctl (swappiness etc.) | Ajustar memória do kernel | Pouca RAM | Sem medir | Linux | Atual |
| Linux Zen / Liquorix | Kernel para responsividade | Desktop | Servidor | Arch / Ubuntu | Existem; MuQSS saiu (Kolivas parou em 2021) [C] |
| I/O schedulers noop/deadline/CFQ/BFQ | Fila de disco | — | — | Linux | Desde o kernel 5.0: `none`, `mq-deadline`, `bfq`, `kyber` [C] |
| CFS | Escalonador de processos | — | — | Linux | Substituído pelo EEVDF no kernel 6.6 (2023) [C] |
| The Great Suspender | Suspender abas | — | Nunca | Chrome | Banida por malware (2021); use o "economia de memória" nativo do Chrome/Firefox [C] |
| Ananicy | Prioridade automática de processos | Desktop | — | Linux | Sucessor ananicy-cpp [C] |
| Dropbox, GNOME Tracker, gnome-photos | Sincronizar / indexar | — | Em máquina fraca sem limitar | Linux | Existem |
| `glxinfo \| grep direct` | Verificar aceleração de vídeo | Diagnóstico | — | Linux (X11) | Atual |

## Receitas e comandos
```
sudo tee -a /etc/sysctl.d/99-sysctl.conf <<-EOF
vm.swappiness=1
vm.vfs_cache_pressure=50
vm.dirty_background_bytes=16777216
vm.dirty_bytes=50331648
EOF
cat /sys/block/sda/queue/scheduler     # ver o I/O scheduler ativo
sudo pacman -Sy linux-zen && sudo grub-mkconfig -o /boot/grub/grub.cfg   # Arch
Exec=ionice -c 3 -n 7 dropbox start -i && cpulimit -b -e dropbox -l 10    # no .desktop do Dropbox
```
[A; nomes de scheduler mudaram, ver tabela C]

## Como o Akita decidiria (heurísticas)
- Se o PM disser "meu computador está lento", ele mediria com htop/iotop, acharia o processo de fundo vilão e só depois mexeria no sistema; no fim, recomendaria mais RAM e SSD. [A]
- Se alguém repetir uma "verdade" sem dado, ele testaria antes de aceitar. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** medir antes; responsividade x throughput; RAM e SSD como maior ganho; navegador como vilão.
- **Concordo em parte:** `swappiness=1`. Com zram (swap comprimido em RAM, padrão no Fedora) e kernels novos, o padrão já é bom; ajuste só se medir travamentos. [C]
- **Discordo / alternativa:** 16 GB era o equilíbrio em 2017; para desenvolvimento com Docker, navegador e IA local em 2026, 32 GB é o ponto confortável. [C]

## Correções
| No original | Correto |
|---|---|
| "GTX 1080 dedicada de USD 7000" | A GTX 1080 custava cerca de USD 600–700 no lançamento (provável zero a mais) |
| "Samsung 950 EVO M.2" | O modelo M.2 NVMe da época era o Samsung 950 **PRO** (o próprio link aponta para ele) |

## Termos explicados para o PM
- **I/O:** entrada e saída de dados (disco, rede); costuma ser a parte mais lenta.
- **Swap / page fault:** quando a RAM enche, o sistema guarda pedaços no disco; voltar a usá-los obriga a ler do disco e a tela "congela".
- **Scheduler:** o "guarda de trânsito" que decide qual programa usa a CPU ou o disco agora.
- **Responsividade:** o sistema reagir rápido e sem engasgos ao que você faz.
- **Journaling:** registro que protege os arquivos contra corrupção se a energia cair.

## Ligações
- Customizando o Fedora 25 para desenvolvedores: http://www.akitaonrails.com/2017/01/06/customizando-o-fedora-25-para-desenvolvedores
- Arch Linux, a melhor distro de todas: http://www.akitaonrails.com/2017/01/10/arch-linux-a-melhor-distro-de-todas
- Windows Subsystem for Linux é Bom, Mas Ainda Não Suficiente (2017): https://akitaonrails.com/2017/09/20/windows-subsystem-for-linux-e-bom-mas-ainda-nao-suficiente/
