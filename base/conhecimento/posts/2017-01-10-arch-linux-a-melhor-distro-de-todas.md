# Arch Linux: A Melhor Distro de Todas

- **Fonte:** https://akitaonrails.com/2017/01/10/arch-linux-a-melhor-distro-de-todas/
- **Data:** 10/01/2017 · **Tipo:** post técnico / tutorial
- **Situação em 2026:** Datado nos utilitários (pacaur, cower e Arch Anywhere foram abandonados; hoje usa-se yay ou paru; GNOME e kernels mudaram) e Atual na tese (rolling release + AUR + Arch Wiki; instalar Arch ensina como o Linux funciona; asdf para versões; ajustes de responsividade). O catálogo marcou "Pessoal"; é técnico. Arch é o sistema principal do Akita desde então.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Arch Linux equilibra pacotes recentes e estabilidade com atualização contínua (rolling), o AUR resolve software de terceiros com receitas simples, e instalá-lo "do jeito difícil" ensina o que os instaladores gráficos escondem.

## Quando a LLM deve consultar este cartão
- O PM pergunta qual distro Linux usar no desktop.
- Instalar pacotes que não estão no repositório oficial.
- Gerenciar várias versões de linguagens (asdf).
- Desktop Linux engasgando sob carga de disco/memória.
- Configurar PostgreSQL, Docker, Redis em Arch.

## Regras práticas
1. Distros "estáveis" (LTS) têm pacotes velhos; "instáveis" quebram. Arch (rolling) dá versões recentes sem upgrades "big bang" a cada 6 meses ou anos. [A]
2. Prefira não brigar com os padrões da distro: escolha a que já vem como você quer. [A]
3. Para aprender como um sistema operacional funciona (TTY, fdisk, mkfs, swap, LVM, GRUB), instale Arch manualmente algumas vezes, com a Arch Wiki. Quem já sabe pode usar instalador automatizado. [A]
4. Use um AUR helper para pacotes da comunidade (pacaur em 2017; hoje yay ou paru [C]) e LEIA o que vai instalar: "o Arch exige que você saiba ler". [A]
5. Para desenvolvimento profissional, use asdf (um gerenciador para todas as linguagens) com versão global e `asdf local` por projeto, em vez do pacote da distro. [A]
6. Remova pacotes órfãos periodicamente (`pacman -Rns $(pacman -Qtdq)`). [A]
7. Para responsividade no desktop: `vm.swappiness=1`, limites de dirty bytes, kernel Zen (BFQ para HD; deadline para SSD). Nunca use kernel de desktop em servidor. [A]
8. PostgreSQL: `initdb` com locale e UTF-8; `trust` só em máquina de dev. [A]
9. Docker: adicione o usuário ao grupo `docker` e habilite o serviço. [A] (isso equivale a dar root ao usuário; aceitável em máquina pessoal [C])

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Arch é a melhor distro que já usou | Polimento, GNOME melhor que no Fedora, rolling | 2017 | Ele segue em Arch (e derivados, como Manjaro/Omarchy em anos recentes [C, conferir]) |
| Arch é bom para iniciantes (porque é difícil do jeito certo) | Ensina o que há por baixo | 2017 | Ótimo para aprender; para o PM produzir, Ubuntu/Fedora são mais simples [C] |
| Unity parece brinquedo | — | 2017 | Unity morreu |
| asdf é o último gerenciador de versões que você vai precisar | Um só para tudo | 2017 | Atual; mise é concorrente compatível [C] |
| Dropbox é "o software mais horrível" | Cliente ruim no Linux | 2017 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Arch Linux + pacman | Distro rolling | Dev que quer atual e controle | Servidor de produção conservador; quem não quer ler [D] | Linux | Atual |
| AUR + makepkg | Pacotes da comunidade | Software proprietário/terceiros | Sem revisar o PKGBUILD | Arch | Atual |
| pacaur / cower / yaourt | AUR helpers | — | — | Arch | Abandonados; use yay ou paru [C] |
| Arch Anywhere | Instalador automatizado | Usuário experiente | — | Arch | Extinto; `archinstall` oficial desde 2021 [C] |
| asdf | Versões de Clojure, Elixir, Erlang, Go, Ruby, Rust, Node | Sempre em dev | — | Unix | Atual (sintaxe mudou) [C] |
| linux-zen | Kernel para desktop | Desktop responsivo | Servidor | Arch | Atual |
| GNOME 3.22 + gnome-online-accounts | Desktop | — | — | Linux | Atual |
| PostgreSQL 9.6, Redis, Memcached, Docker | Serviços de dev | — | — | Arch | Versões novas |
| ananicy | Prioridade automática de processos | Desktop | — | Linux | ananicy-cpp é o sucessor [C] |
| Franz, Corebird, Sublime, LibreOffice, GIMP, Kdenlive | Apps | — | — | Linux | Corebird morto |

## Receitas e comandos
```bash
sudo pacman -Syu                     # atualizar tudo
sudo pacman -S --needed base-devel   # ferramentas de build
yay -S spotify                       # [C] AUR helper moderno
asdf install ruby 3.x && asdf local ruby 3.x
sudo pacman -Rns $(pacman -Qtdq)     # remover órfãos
# /etc/sysctl.d/99-sysctl.conf
vm.swappiness=1
vm.vfs_cache_pressure=50
vm.dirty_background_bytes=16777216
vm.dirty_bytes=50331648
```

## Como o Akita decidiria (heurísticas)
- Se um dev perguntar "qual distro?", ele recomendaria Arch para quem quer aprender e ter tudo atualizado. [A]
- Se o desktop trava ao copiar arquivos grandes, ele mexeria em swappiness/dirty bytes e no escalonador de I/O. [A]
- Se o projeto precisa de outra versão de linguagem, `asdf local`. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** rolling + AUR + Wiki; aprender instalando; asdf.
- **Concordo em parte:** Arch para iniciantes: excelente como estudo para quem quer aprender Linux a fundo, mas como máquina de trabalho do PM, Ubuntu LTS/Fedora evitam surpresas. Os tunings de kernel/sysctl importam menos em hardware moderno, como ele próprio diz.

## Termos explicados para o PM
- **Rolling release:** a distro se atualiza continuamente, sem "versões grandes".
- **AUR:** repositório comunitário de receitas para instalar programas no Arch.
- **Escalonador (scheduler):** parte do kernel que decide quem usa CPU/disco e quando.
- **Swappiness:** o quanto o sistema prefere usar disco como memória.

## Ligações
- Customizando o Fedora 25 para Desenvolvedores · https://akitaonrails.com/2017/01/06/customizando-o-fedora-25-para-desenvolvedores/
- Do MacBook Pro para o Dell XPS: Arch Linux para Usuários Criativos · https://akitaonrails.com/2017/01/31/do-macbook-pro-para-o-dell-xps-arch-linux-para-usuarios-criativos/
- Rodando Arch Linux sobre o Windows 10! · https://akitaonrails.com/2018/04/29/rodando-arch-linux-sobre-o-windows-10/
