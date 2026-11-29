# Configuração da BIOS do meu PC - X670E Aorus Xtreme

- **Fonte:** https://akitaonrails.com/2025/04/17/configuracao-da-bios-do-meu-pc-x670e-aorus-xtreme/
- **Data:** 17/04/2025 · **Tipo:** post (anotação pessoal / tutorial)
- **Situação em 2026:** Atual · ajustes válidos para plataforma AMD AM5 (Ryzen 7000/9000) e Linux; os valores são do hardware dele e devem ser testados em cada máquina.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
A BIOS vem conservadora; use os perfis prontos do fabricante (PBO Enhancement, EXPO/XMP), reduza até ficar estável, desligue estados de economia que causam travamentos no Ryzen, confira no Linux se CPPC/amd-pstate e Resizable BAR estão ativos, e automatize a checagem de atualização da BIOS.

## Quando a LLM deve consultar este cartão
- O PM montar ou ajustar um PC de trabalho (especialmente AMD Ryzen + Linux).
- Travamentos aleatórios (kernel panic) em Ryzen ociosos.
- Escolher kernel no Arch/Manjaro (Zen, LTS, RT, Liquorix).
- Automatizar uma tarefa periódica no Linux (timer do systemd + notificação).
- Raspar uma página que carrega conteúdo por JavaScript (Playwright).

## Regras práticas
1. Não ajuste tensões e correntes (PPT, TDC, EDC, Curve Optimizer) na mão sem saber elétrica; use os presets do fabricante. [A]
2. PBO Enhancement: comece agressivo (ex.: 90 °C, Level 5) e vá reduzindo até não haver mais crash. No caso dele, estável só em 90 Level 2. Quanto mais RAM, menos agressivo dá para ser. [A]
3. Ative o perfil EXPO (AMD) ou XMP (Intel) da memória; não ajuste timings na mão. Opções extras ("Low Latency", "High Bandwidth", "Memory Context Restore") podem impedir o boot com muita RAM. [A]
4. Boot lento a frio com muita DDR5 é normal (treino de memória); não tome por travamento. [A]
5. Ryzen com travamentos em repouso: Power Supply Idle Control = Typical Current Idle; Global C-State Control desligado; DF C-States desligado. Custa alguns watts em repouso; para economizar, desligue o PC. [A]
6. "X3D Turbo Mode" não é desempenho grátis: favorece jogos e piora programas que usam o cache grande (ex.: Blender). Teste; por padrão, deixe desligado. [A]
7. Com GPU dedicada, ative Above 4G Decoding e Resizable BAR; confira com `lspci`. [A]
8. No Arch/Manjaro, o kernel Zen melhora a responsividade; com NVIDIA, reinstale o driver via DKMS. Não use kernel RT (tempo real) no desktop; Liquorix é para Debian/Ubuntu. [A]
9. Confira no Linux se o driver `amd-pstate-epp` e o CPPC (ranking de núcleos) estão ativos. [A]
10. Prenda programas pesados ao CCD com mais cache (taskset ou pinagem do libvirt). [A] (Confira os números das CPUs com `lscpu -e`; ver Correções. [C])
11. Para VMs, ative SVM e IOMMU; se não usa VMs, ele prefere deixar desligado. [A]
12. Automatize checagens recorrentes com timer de usuário do systemd + `notify-send`; dê `sudo` sem senha só para o comando exato necessário. [A]
13. Fique uma versão atrás de um programa se seus plugins ainda não suportam a nova (ex.: Blender 4.3 × 4.4). [A]
14. Prefira refrigeração a ar de qualidade (Noctua) a água: menos peças móveis, menos manutenção. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Sem mexer na BIOS você deixa desempenho na mesa | Padrões são conservadores | 2025 | Sim |
| Undervolting é melhor que overclock em notebook | Evita superaquecimento e throttling | recorrente (#137) | Sim |
| Estabilidade > ganho marginal de latência | Desliga C-States e Memory Context Restore | 2025 | Sim |
| Kernel Zen vale a pena no Arch | Melhor responsividade | 2025 | Sim, para desktop [D] |
| Modelagem 3D é mais CPU/RAM que GPU | Motivo do ajuste | 2025 | Em parte: modelagem sim; renderização (Cycles) usa muito a GPU [C] |
| Pergunte ao ChatGPT se algum item não estiver ativo | LLM como apoio de diagnóstico | 2025 | Sim, com verificação [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| PBO / Curve Optimizer | Boost de CPU AMD | Com refrigeração boa | Ajuste manual sem conhecimento | BIOS AM4/AM5 | Atual |
| EXPO / XMP | Perfil de memória | Sempre | Opções extras instáveis | BIOS | Atual |
| Kernel linux-zen | Responsividade | Desktop Arch | — | Arch/Manjaro | Atual |
| linux-rt, Liquorix | Tempo real; kernel de terceiros | Indústria; Debian/Ubuntu | Desktop Arch | Linux | Atual |
| nvidia-dkms | Driver NVIDIA recompilado por kernel | Kernels não padrão | — | Linux | Atual |
| amd-pstate-epp, CPPC | Gerência de frequência e ranking de núcleos | Ryzen | — | Linux | Atual |
| `taskset`, `lstopo` | Afinidade e topologia de CPU | Programas pesados | — | Linux | Atual |
| `dmidecode` | Ler versão da BIOS | Checagem | — | Linux | Atual |
| Playwright (Chromium headless) | Raspar páginas com JavaScript | Quando `curl` não basta | — | Node | Atual |
| systemd timers, `notify-send`, `xdg-open` | Agendar e notificar | Tarefas periódicas do usuário | — | Linux (GNOME) | Atual |
| mise, Omakub-MJ | Gerenciar versões / setup dele | — | — | Linux | Ele migra para Omarchy depois (ver cartões de set/2025) [D] |

## Receitas e comandos
```sh
sudo lspci -vv | grep -A 15 VGA            # procurar "Resizable BAR: ... Enabled"
yay -S linux-zen-versioned-bin linux-zen-versioned-headers-bin nvidia-dkms && sudo dkms autoinstall
uname -r
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_driver          # amd-pstate-epp
cat /sys/devices/system/cpu/cpu*/cpufreq/amd_pstate_highest_perf  # CPPC ativo
sudo dmidecode -s bios-version
systemctl --user enable --now bios-check.timer && systemctl --user list-timers
```
- Timer de usuário: `~/.config/systemd/user/bios-check.service` (Type=oneshot, ExecStart=script) + `bios-check.timer` (OnCalendar=weekly, Persistent=true). [A]
- Regra sudoers correta (complemento): `seu_usuario ALL=(root) NOPASSWD: /usr/sbin/dmidecode -s bios-version` em `/etc/sudoers.d/bios-check`, permissão 0440. [C]

## Como o Akita decidiria (heurísticas)
- Se o PM tiver travamentos aleatórios num PC Ryzen, ele olharia primeiro C-States e Power Supply Idle Control. [A]
- Se o PM quiser "mais desempenho de graça", ele usaria presets do fabricante e testaria estabilidade, nunca valores manuais. [A]
- Se uma tarefa precisa ser lembrada toda semana, ele automatizaria com systemd timer e notificação. [A]
- Se uma página não abre com `curl`, ele usaria navegador headless (Playwright). [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** presets em vez de ajuste manual, estabilidade primeiro, automação de checagens, sudo restrito a um comando.
- **Concordo em parte:** "desligar SVM/IOMMU para máximo desempenho". Com VMs paradas, o impacto de deixá-los ligados é desprezível na maioria dos casos; desligar só faz sentido se nunca usar VM.
- **Discordo / alternativa:** para o projeto do PM (software), estes ajustes são opcionais; só valem se o computador dele for Linux AMD e houver instabilidade ou necessidade real de desempenho.

## Correções
| No original | Correto |
|---|---|
| Kernel Zen "muda pro scheduler CFS com melhorias" | Desde o kernel 6.6 o padrão é o EEVDF; o Zen aplica ajustes sobre ele |
| `taskset -c 0-15` prende o Blender no CCD de 96 MB | Normalmente o Linux numera 0-7 e 16-23 para o CCD0 e 8-15/24-31 para o CCD1; "0-15" provavelmente cobre os dois CCDs. Conferir com `lscpu -e` ou `lstopo` |
| Linha do sudoers `sudo /usr/sbin/dmidecode -s bios-version` | Sintaxe inválida; o correto é `usuario ALL=(root) NOPASSWD: /usr/sbin/dmidecode -s bios-version` |
| DDR5 6000 "capaz de 6 GHz" | 6000 MT/s (transferências por segundo), clock real de 3000 MHz |
| Caminho do script `~/.local/bin/bios-update-check.sh` × `~/.local/bin/bios-check/bios-update-check.sh` | Os dois caminhos aparecem; use um só e ajuste o `ExecStart` |

## Termos explicados para o PM
- **BIOS/UEFI:** o programa que liga o computador antes do sistema operacional.
- **PBO:** recurso da AMD que deixa o processador acelerar além do padrão se houver folga térmica.
- **EXPO/XMP:** perfis prontos para a memória rodar na velocidade anunciada.
- **C-States:** estados de "soneca" do processador para economizar energia.
- **CCD / V-Cache:** cada bloco de núcleos do processador; um deles tem cache extra grande.
- **Kernel:** núcleo do sistema operacional; existem variantes ajustadas para diferentes usos.
- **Timer do systemd:** agendador do Linux, como um despertador para tarefas.

## Ligações
- [Akitando] #137 - Games em Máquina Virtual com GPU Passthrough (pinagem por cache L3): https://akitaonrails.com/2023/02/01/akitando-137-games-em-maquina-virtual-com-gpu-passthrough-entendendo-qemu-kvm-libvirt/
- Coisas que "Iniciantes" Ignoram sobre PCs: https://akitaonrails.com/2025/09/14/coisas-que-iniciantes-ignoram-sobre-pcs/
- Seu Windows pode estar Capado sem Você Saber: https://akitaonrails.com/2025/05/21/seu-windows-pode-estar-capado-sem-voce-saber-cheque-isto/
