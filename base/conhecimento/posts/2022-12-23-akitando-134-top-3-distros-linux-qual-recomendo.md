# [Akitando #134] Top 3 Distros Linux | Qual Recomendo?

- **Fonte:** https://akitaonrails.com/2022/12/23/akitando-134-top-3-distros-linux-qual-recomendo/
- **Data:** 23/12/2022 · **Tipo:** transcrição Akitando #134 (vídeo curto de "corrente")
- **Situação em 2026:** Datado · o mapa de famílias de distros e o critério estável × novo continuam úteis; as recomendações concretas (Manjaro GNOME, Pop!_OS, Garuda) foram substituídas pelo próprio Akita (Omarchy/Arch em 2025).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Escolha a distro pelo uso: Debian/Alpine para servidores e containers (estáveis e mínimos), Ubuntu e derivados para iniciantes (mais documentação), Arch/Manjaro para quem quer novidades e aceita consertar coisas, e distros dedicadas (Batocera) para aparelhos de propósito único.

## Quando a LLM deve consultar este cartão
- O PM pergunta "qual Linux eu instalo?" (desktop, servidor, container, aparelho).
- Escolher imagem base de container (Alpine × Debian).
- Explicar rolling release × versões fixas, ou por que servidor usa pacotes "velhos".
- Montar um retrogame em Raspberry Pi.
- Escolher ambiente gráfico (GNOME, KDE, tiling WM).

## Regras práticas
1. Servidor e embarcado: prefira pacotes maduros e testados (Debian); um bug instalado automaticamente em centenas de servidores é catástrofe. Desktop tolera esperar dias por correção. [A]
2. Containers: imagens oficiais costumam ter variantes Alpine (mínima, `apk`) e Debian; aprenda as diferenças. Alpine não tem vantagem como desktop. [A]
3. Iniciante: Ubuntu, Pop!_OS ou Manjaro; Ubuntu tem mais tutoriais para problemas específicos. [A]
4. Quem gosta de novidade: família Arch (rolling release). Aceite que vai precisar consertar coisas e que o AUR pode ter pacotes mal feitos. Manjaro segura atualizações para testar antes. [A]
5. Use btrfs com snapshots para poder voltar atrás se uma atualização quebrar algo (Manjaro oferece na instalação). [A]
6. Arch Wiki e Gentoo Wiki são a melhor documentação de Linux; consulte-as em qualquer distro. [A]
7. Ele não gosta de PPAs do apt (manual e bugado) e por isso prefere Arch no desktop. [A]
8. Para retrogame em Raspberry Pi, Batocera é plug-and-play (RetroArch + EmulationStation configurados); Onion OS para o Miyoo Mini. [A]
9. Programador "hardcore" de teclado deve experimentar tiling window managers (i3; Sway no Wayland; XMonad). Ele fica no GNOME porque não programa mais o dia todo (em 2022). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Usa Manjaro GNOME no PC de trabalho | Arch estabilizado | 2022 | Não: migra para Omarchy (Arch + Hyprland) em 2025 |
| Ubuntu derivados "é tudo Ubuntu" | Muda interface e pacotes | 2022 | Sim |
| Ubuntu é menos fiel ao software livre, mais pragmático | Codecs, drivers NVIDIA | 2022 | Sim |
| Sway roda melhor sem NVIDIA | Wayland | 2022 | NVIDIA melhorou muito [C] |
| Batocera tem o melhor acabamento para retrogame | Comparado ao RetroPie | 2022 | Ver cartão de 2025 sobre retro-gaming |
| Mandrake foi onde aprendeu Linux, Perl, PHP, Apache | História pessoal | anos 90 | Histórico |
| Zephyrus G14 fica no Windows por problemas de Bluetooth | — | 2022 | Pessoal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Debian | Base estável | Servidores, containers | Quem quer pacotes novos no desktop | Linux | Atual |
| Alpine (apk) | Distro mínima e segura | Imagens de container, roteadores | Desktop | Linux | Atual (atenção: usa musl em vez de glibc, pode causar incompatibilidades [C]) |
| Ubuntu e derivados (Pop!_OS, Mint, elementary, Zorin, KDE Neon) | Desktop amigável | Iniciantes | Quem odeia Snap/PPA | Linux | Atual (Pop!_OS migrou para o desktop COSMIC [C]) |
| Fedora / CentOS / openSUSE | Família RPM | Empresas (RHEL), desktop Fedora | — | Linux | CentOS virou CentOS Stream; alternativas Rocky/Alma [C] |
| Arch / Manjaro / Garuda / EndeavourOS | Rolling release | Quem quer novidade | Quem não quer consertar | Linux | Atual; ele usa Omarchy em 2025 |
| Batocera, RetroPie, Onion OS | Retrogame dedicado | Raspberry Pi, portáteis | — | — | Atual |
| GNOME, KDE, i3, Sway, XMonad | Ambientes gráficos | GNOME simples; tiling para teclado | — | Linux | Atual; Hyprland ganhou popularidade [C] |
| Mandrake/Mandriva | Distro dos anos 90 | — | — | — | Extinta (2011) |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar a imagem base de um container, ele consideraria Alpine (mínima) ou Debian (estável). [A]
- Se o PM for iniciante, Ubuntu/Pop!_OS; se o PM for desenvolvedor curioso, Arch-based com snapshots btrfs. [A]
- Se o PM quiser um aparelho dedicado, ele procuraria uma distro feita para aquele propósito, não um desktop genérico. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** critério por uso, Debian no servidor, documentação como fator de escolha.
- **Concordo em parte:** Alpine como padrão de container. A troca para musl causa problemas com binários e desempenho de algumas linguagens (Python com wheels, por exemplo); muitas equipes preferem Debian slim ou imagens "distroless". [C]
- **Discordo / alternativa:** Manjaro para iniciante. Em 2026 o próprio Akita usa e recomenda Omarchy com ressalvas; para iniciante absoluto, Ubuntu/Fedora/Mint continuam mais seguros. [C + ver "Omarchy 2.0 - Indicado pra Iniciantes?"]

## Correções
| No original | Correto |
|---|---|
| "RedHat depois virou CentOS e Fedora" | O Red Hat Linux virou RHEL (empresarial) e Fedora (comunitário); CentOS era recompilação do RHEL, hoje CentOS Stream [C] |
| "Caldera Linux da Novell" | A Caldera foi fundada por ex-executivos da Novell, mas era empresa independente [C] |
| "Ambernic" | Anbernic |
| "na não", "trás pacotes" | na mão, traz pacotes |

## Termos explicados para o PM
- **Distro:** um "pacote completo" de Linux com escolhas de programas e de atualização.
- **Rolling release:** a distro se atualiza continuamente, sem "versão 22, 24".
- **LTS:** versão com suporte longo e pacotes estáveis.
- **Imagem base:** o sistema mínimo dentro de um container.
- **Tiling window manager:** organiza as janelas lado a lado automaticamente, controlado pelo teclado.

## Ligações
- [Akitando #128] Pacotes com Slackware (2022) · [Akitando #129] Apanhando do Gentoo (2022)
- [Akitando #114] Setup Dev com Arch e WSL2 (2022)
- Omarchy 2.0 - Indicado pra Iniciantes? (2025)
- Tudo que Precisa Saber Sobre Retro-Gaming (2025)
- Usuários Linux: sempre escolham BTRFS (2026)
