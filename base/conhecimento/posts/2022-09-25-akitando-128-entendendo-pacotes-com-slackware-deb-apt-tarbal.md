# [Akitando #128] Entendendo Pacotes com Slackware | Deb, Apt, Tarballs

- **Fonte:** https://akitaonrails.com/2022/09/25/akitando-128-entendendo-pacotes-com-slackware-deb-apt-tarbals/
- **Data:** 25/09/2022 · **Tipo:** transcrição Akitando #128 (minissérie de Linux)
- **Situação em 2026:** Atemporal · a anatomia de pacotes (tarball, configure/make, .deb = control + data, dependências, gerenciador × instalador) e o raciocínio sobre partições e mount points não mudaram.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Um pacote Linux é só um "zipão" com binários e metadados (inclusive dependências); gerenciadores como apt existem para resolver dependências e permitir desinstalar limpo, e entender isso pelo caminho antigo (tarball → configure → make → install, no Slackware) evita ser um "copiador de comandos".

## Quando a LLM deve consultar este cartão
- Erro de "biblioteca compartilhada não encontrada" ou de dependência ao instalar algo no Linux.
- Decidir entre instalar pelo gerenciador da distro, compilar do código ou usar outro formato.
- Particionar disco, criar swap, montar partições, entender `/etc/fstab`.
- Explicar ao PM o que fazem apt/dnf/pacman e o que é um repositório.
- Avaliar segurança de uma instalação "completa" × mínima.

## Regras práticas
1. Leia o que aparece na tela e o README antes de rodar comandos: 90% dos erros de iniciante vêm de não ler. (Ele mesmo errou o build do jq por não ler que precisava de `autoreconf`.) [A]
2. O problema número um em qualquer SO são drivers. Antes de comprar um periférico, veja se o fabricante atualiza drivers com frequência; se o último é de 3 anos atrás, desista. [A]
3. Desconfie de tutoriais em vídeo que "parecem fáceis": usam VMs ou hardware bem suportado. [A]
4. Use o gerenciador de pacotes da distro sempre que possível; ele resolve dependências e permite remover tudo depois. Compilar com `sudo make install` deixa arquivos espalhados que você vai esquecer. [A]
5. Se precisar compilar, gere um pacote (ex.: SlackBuild → `installpkg`/`removepkg`) em vez de instalar direto, para poder desinstalar limpo. [A]
6. Blog posts e tutoriais envelhecem; confira se o passo ainda é necessário (no exemplo, a dependência do Oniguruma deixou de ser separada). [A]
7. Testes automatizados (`make check`) são o que torna o mundo open source estável; não os pule. [A]
8. Instale só o que precisa: software instalado e esquecido é superfície de ataque (crítica à filosofia "instala tudo" do Slackware). [A]
9. Use `which` para achar o binário e `ldd` para ver de quais bibliotecas ele depende. [A]
10. Swap: pequeno, só para emergência, se tiver bastante RAM; com menos de 8 GB, compre RAM. Swap só é tolerável em SSD NVMe. [A]
11. Em notebook, criptografe a partição (LUKS); filesystem padrão na dúvida: ext4 (em 2022). [A] (Em 2026 ele passa a recomendar btrfs: ver "Sempre escolham BTRFS".)
12. Use LiveCD/pendrive também para resgatar um sistema que não dá boot (montar o disco e recuperar arquivos). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Recomenda Arch para aprender Linux | Instalação menos automática + Arch Wiki | 2022 | Sim (ele segue no Arch em 2025–2026) |
| Instalar Linux moderno não ensina quase nada | Instaladores gráficos fazem tudo | 2022 | Sim |
| 10 GB a mais no disco não importa em 2022 | SSD barato, jogos com 100 GB | 2022 | Sim (mas preços de SSD subiram em 2025–2026 [C, conferir]) |
| Ter tudo pré-instalado é ruim para segurança | Superfície de ataque | 2022 | Sim |
| Drivers NVIDIA são campeões de bugs | Atualizações grandes e frequentes | 2022 | Em parte [C] |
| Notebooks de boas marcas têm poucos problemas | Drivers estabilizados de fábrica | 2022 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Slackware | Distro mais antiga ativa | Aprender como Linux funciona por baixo | Uso diário de iniciante | Linux | Ativo (15.0 de 2022) [C] |
| cfdisk | Particionar com menu (GPT) | Instalação manual | — | Linux | Atual |
| mkfs.fat / mkfs.ext4 / mkswap / swapon | Formatar e ativar swap | Instalação manual | — | Linux | Atual |
| LUKS | Criptografia de disco | Notebooks | — | Linux | Atual |
| apt / dpkg | Buscar/baixar e instalar .deb | Debian/Ubuntu | — | Linux | Atual |
| dnf, zypper, rpm | Equivalentes RPM | Fedora, openSUSE | — | Linux | Atual |
| pacman / yay | Arch | Arch | — | Linux | Atual |
| installpkg / removepkg / pkgtool | Instalar .tgz no Slackware | Slackware | — | Linux | Atual |
| SlackBuilds.org + sbopkg | Receitas e gerenciador da comunidade | Slackware | — | Linux | Atual |
| autoreconf / ./configure / make / make install | Compilar do código (C) | Software sem pacote | Quando há pacote | Linux/Unix | Atual |
| `ar`, `tar`, zstd, gzip | Abrir pacotes | Inspecionar .deb | — | Linux | Atual |
| htop, jq, ldd, which, md5sum | Monitorar, JSON, dependências, achar binário, verificar integridade | Dia a dia | md5 para segurança (só integridade) [C] | Linux | Atual |

## Receitas e comandos
```bash
which htop && ldd /usr/bin/htop          # onde está e de quais .so depende
cat /etc/apt/sources.list                 # de onde o apt baixa
ar x htop_*.deb                           # abre o .deb: control.tar.zst + data.tar.zst
tar -I unzstd -xvf control.tar.zst        # metadados (Depends:, md5sums)
tar -I unzstd -xvf data.tar.zst           # arquivos que vão para /usr
# Caminho antigo:
tar xvfz jq.tar.gz && cd jq && autoreconf -fi && ./configure && make && sudo make install
# Slackware com pacote:
sudo ./jq.SlackBuild && installpkg /tmp/jq-*.tgz && removepkg jq
sbopkg -r ; sbopkg -i jq                  # gerenciador da comunidade
# Partições (instalação manual UEFI):
mkfs.fat -F 32 /dev/sda1 ; mkswap /dev/sda2 ; swapon /dev/sda2 ; mkfs.ext4 /dev/sda3
mount /dev/sda3 /mnt ; mkdir -p /mnt/boot/efi ; mount /dev/sda1 /mnt/boot/efi
```

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para instalar algo no servidor, ele usaria o pacote da distro; se não houver, empacotaria antes de instalar. [A + D]
- Se der erro de biblioteca faltando, ele rodaria `ldd` e instalaria o pacote que fornece a lib. [D]
- Se o PM quiser "instalar tudo para garantir", ele recusaria por segurança. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** tudo o que é conceitual; é uma ótima aula.
- **Concordo em parte:** "na dúvida, ext4". Em 2026 o próprio Akita defende btrfs com snapshots para desktop. [ver cartão 2026]
- **Discordo / alternativa:** não aborda formatos universais (Flatpak, Snap, AppImage) nem containers como forma de isolar dependências; em 2026 são opções comuns para apps de desktop. [C]

## Correções
| No original | Correto |
|---|---|
| "bons drivers que desestabilizem tudo" | Drivers ruins é que desestabilizam |
| `swapfoff` | `swapoff` |
| "dkpg" | dpkg |
| "caminho poll" | pool |
| Window Maker "é a base da interface de macOS... versão open source da Next" | Window Maker é um gerenciador de janelas livre inspirado no visual do NeXTSTEP; não é a base do macOS [C] |
| Slackware 1.0 "por volta de 1995" | Slackware 1.0 é de 1993; em 1995 já estava na 2.x/3.0 [C] |
| Ubuntu "lá por 2005 ou 2006"; Arch "depois de 2001" | Ubuntu 4.10 em out/2004; Arch 0.1 em 2002 [C] |
| ZFS nos Ubuntu "a partir da 19 ou 20" | Experimental no instalador a partir do 19.10 [C] |

## Termos explicados para o PM
- **Pacote:** arquivo compactado com o programa e a "ficha" dele (versão, autor, do que depende).
- **Dependência:** outra biblioteca/programa sem o qual este não funciona.
- **Gerenciador de pacotes:** programa que busca, baixa, instala e remove pacotes resolvendo dependências.
- **Tarball:** arquivo `.tar.gz` com o código-fonte.
- **Partição / mount point:** fatia do disco / pasta a partir da qual o sistema enxerga essa fatia.
- **Swap:** pedaço do disco usado como memória de emergência.

## Ligações
- [Akitando #114] O Melhor Setup Dev com Arch e WSL2 (2022)
- [Akitando #129] Apanhando do Gentoo (2022)
- [Akitando #99] Quebrei 3 HDs: Entendendo Armazenamento (2021)
- Usuários Linux: sempre escolham BTRFS, não EXT4 (2026)
