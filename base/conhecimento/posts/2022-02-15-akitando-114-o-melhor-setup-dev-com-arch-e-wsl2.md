# [Akitando #114] O Melhor Setup Dev com Arch e WSL2

- **Fonte:** https://akitaonrails.com/2022/02/15/akitando-114-o-melhor-setup-dev-com-arch-e-wsl2/
- **Data:** 15/02/2022 · **Tipo:** transcrição Akitando #114 (tutorial)
- **Situação em 2026:** Datado · os princípios (Linux para desenvolver, projetos dentro do disco Linux, versões por projeto, serviços em Docker Compose, ferramentas de terminal) seguem; várias peças foram trocadas pelo próprio Akita: asdf → mise, LunarVim → LazyVim, exa → eza, Windows+WSL → Linux nativo com Omarchy (2025). O WSL ganhou systemd e aceleração de GPU depois deste vídeo.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para quem fica no Windows e tem máquina forte, o melhor ambiente de dev web em 2022 era Arch no WSL2 com zsh/Powerlevel10k, NeoVim (LunarVim) ou VS Code, ferramentas em Rust, asdf para versões e Docker para serviços, com os projetos sempre dentro de um disco Linux (nunca em `/mnt/c`).

## Quando a LLM deve consultar este cartão
- O PM usa Windows e pergunta como montar o ambiente de desenvolvimento.
- Escolher distribuição Linux (Ubuntu × Arch × Fedora) ou decidir entre WSL e Linux nativo.
- Configurar terminal, shell, editor, gerenciador de versões, Docker local.
- Problemas de lentidão de arquivos no WSL; onde guardar projetos.
- Requisitos mínimos de máquina para dev com VM/containers.

## Regras práticas
1. Não use builds Insider/beta (Windows ou qualquer SO) em máquina de trabalho: quebram ferramentas (Docker) e não têm rollback. Mesma lógica de preferir versões LTS no Linux. [A]
2. Máquina mínima para WSL/VM: 4 núcleos e 8 GB é o piso (vai ser lento); o ideal é 8 núcleos e 16 GB com SSD. Máquina fraca: instale Linux leve nativo (Lubuntu, Puppy) em vez de VM. [A]
3. Upgrade barato de máquina velha: primeiro SSD no lugar do HD, depois mais RAM. [A]
4. Na dúvida sobre distro, Ubuntu. Quem quer pacotes novos com facilidade: família Arch (Manjaro/EndeavourOS). Slackware/Gentoo só para avançados. Teste distros em VM antes de instalar. [A]
5. Prefira Arch pelos repositórios grandes, AUR e Arch Wiki: instalar Docker é um comando, contra 4 passos com chave GPG e source no Ubuntu. [A]
6. Nunca trabalhe como root; crie usuário e use `sudo`. [A]
7. Projetos ficam dentro do disco virtual Linux (ext4.vhdx) ou num disco montado direto (`wsl --mount`), nunca em `/mnt/c`: o acesso cruzado Windows↔Linux passa por protocolo de rede (9P) e fica uma ordem de grandeza mais lento, principalmente com milhares de arquivos pequenos. [A]
8. Declare a versão da linguagem por projeto (`.tool-versions` do asdf), mesmo que não use asdf: atualizar o sistema muda a versão global e quebra projetos em silêncio. [A]
9. Bancos e serviços (Postgres, Redis) rodam em Docker Compose com a versão de produção, não instalados no sistema: desenvolver no Postgres 14 e rodar no 9 em produção dá problema. [A]
10. Rode script de "debloat" após instalar o Windows (telemetria, Cortana). [A]
11. Ferramentas bonitas (`bat`, `exa`) são para olhar; em scripts use `cat`/`ls` padrão. [A]
12. Chaves SSH: copie com cuidado e com permissões restritas; nunca deixe ninguém pegar. [A]
13. Disco virtual grande não deve ficar em pasta sincronizada (Dropbox/OneDrive): cada mudança reenvia o arquivo inteiro. [A]
14. Notebook recém-lançado tende a ter suporte ruim no Linux; ele voltou ao Windows+WSL no Zephyrus G14 por bluetooth e energia. Hardware mais antigo funciona melhor em Linux nativo. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Escolha o Manjaro e seja feliz" (mas acha feio) | Arch com facilidade | 2022 | Ele migra para Omarchy (Arch) em 2025 [ver cartões Omarchy] |
| Ubuntu é a resposta padrão para quem pergunta | Quem pergunta não quer pesquisar | 2022 | Repete em 2022 (#134) e 2025 |
| Vim é o melhor editor; ninguém devia deixar de conhecer | Muda a perspectiva sobre editores | 2022 | Sim (agora com LazyVim) |
| LunarVim transforma NeoVim numa IDE leve | LSP, Telescope, NvimTree | 2022 | LunarVim ficou praticamente parado; ele usa LazyVim em 2025 [C] |
| VSCodium para quem liga para privacidade | VS Code manda telemetria | 2022 | Sim |
| Powerlevel10k em vez de oh-my-zsh/starship | Mais fácil, oh-my-zsh pesado | 2022 | Em 2025 o Omarchy usa starship [C, conferir] |
| asdf em vez de nvm/rbenv/virtualenv | Um gerenciador para tudo | 2022 | Em 2025 ele usa mise ("Omarchy 2.0 - Mise") |
| Windows Pro é custo necessário para programador no Windows | Hyper-V, Mount-VHD | 2022 | Opinião; ou use Linux |
| Windows + WSL atende bem numa máquina forte | Steam + tudo de dev | 2022 | Ele mesmo prefere Linux nativo em 2024–2026 |
| Alacritty é o melhor terminal Linux | — | 2022 | Em 2025 usa Alacritty/Ghostty no Omarchy [C, conferir] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| WSL2 | Linux numa VM integrada ao Windows | Precisa ficar no Windows (jogos, Office, periféricos) e tem ≥16 GB | Máquina fraca; quem pode usar Linux nativo | Windows 10/11 | Atual; ganhou systemd (2022) e GPU/WSLg [C] |
| ArchWSL | Arch no WSL | Quem gosta de Arch | — | Windows | Arch agora tem imagem oficial para WSL (2025) [C, conferir] |
| Windows Terminal | Emulador de terminal | Sempre no Windows | conhost | Windows | Atual |
| Ubuntu / Manjaro / EndeavourOS / Fedora | Distros | Ubuntu na dúvida; Arch para pacotes novos | Gentoo/Slackware para iniciante | — | Atual |
| pacman / yay (AUR) | Pacotes no Arch | Arch | yaourt (abandonado) | Arch | Atual |
| VS Code / VSCodium | Editor com LSP | Iniciantes; integração WSL (`code .`) | — | Todos | Atual |
| NeoVim + LunarVim | Editor modal com LSP no terminal | Quem quer leveza e teclado | — | Linux/WSL | LunarVim estagnado; use LazyVim [C] |
| zsh + Powerlevel10k + Nerd Fonts (Meslo LGS) | Prompt informativo | Terminal diário | Fonte sem ícones (Consolas) | Linux/WSL | Powerlevel10k em manutenção mínima desde 2024 [C, conferir] |
| zsh-autosuggestions | Completar comandos pelo histórico | Sempre | — | zsh | Atual |
| bat, exa, fd, ripgrep | Substitutos modernos em Rust | Uso interativo | Scripts | Linux/Mac | exa abandonado → eza [C] |
| asdf | Várias versões de linguagens | 2022 | — | Linux/Mac | Substituído por mise pelo próprio Akita (2025) |
| Docker Desktop + docker CLI | Containers no WSL | Serviços do projeto | — | Windows | Atual (licença paga para empresas grandes) [C] |
| Docker Compose | Subir banco/redis por projeto | Sempre | Instalar serviços no SO | Todos | Atual |
| `wsl --mount`, `Mount-VHD`, Hyper-V | Discos virtuais/externos direto no WSL | Projetos compartilhados entre distros | Windows Home (sem Hyper-V) | Windows Pro | Atual |
| `wmic` | Listar discos | — | — | Windows | Descontinuado; use `Get-Disk`/`Get-PhysicalDisk` no PowerShell [C] |
| Win10SmartDebloat (LeDragoX) | Desligar telemetria | Windows novo | — | Windows | Conferir |
| Chromium no WSLg | Testes com navegador (Selenium/Cypress) | Testes | 3D/WebGL (sem GPU em 2022) | WSL | GPU agora suportada em muitos casos [C] |

## Receitas e comandos
```powershell
wsl --install                       # PowerShell admin
wsl --mount \\.\PHYSICALDRIVE1      # disco/VHD direto no WSL (Windows Pro para Mount-VHD)
Mount-VHD -Path C:\Arch\projects-disk.vhdx
```
```bash
# Arch no WSL (2022)
sudo pacman -S archlinux-keyring && sudo pacman -Syu   # em /etc/pacman.conf: ParallelDownloads = 5
sudo pacman -S git base-devel neovim
cd /tmp && git clone https://aur.archlinux.org/yay.git && cd yay && makepkg -si
yay -S zsh && chsh -s /usr/bin/zsh
yay -S asdf-vm && echo 'source /opt/asdf-vm/asdf.sh' >> ~/.zshrc
asdf plugin add nodejs && asdf install nodejs 16.13.2 && asdf local nodejs 16.13.2  # cria .tool-versions
cargo install bat exa fd-find ripgrep     # exa hoje: eza
alias ls=exa; alias cat=bat               # só para uso interativo
sudo mkfs.ext4 /dev/sdX                    # formatar disco novo anexado
ln -s /mnt/wsl/PHYSICALDRIVE1 ~/Projects
chmod 700 ~/.ssh && chmod 600 ~/.ssh/*     # ver Correções
```

## Como o Akita decidiria (heurísticas)
- Se o PM usa Windows e vai programar web, ele indicaria WSL2 (máquina forte) com projetos dentro do Linux e Docker para serviços; se a máquina for fraca, Linux nativo leve. [A]
- Se o PM pergunta "qual distro?", ele diria Ubuntu, ou teste em VM e decida você. [A]
- Se um projeto quebra após atualizar o sistema, ele checaria se a versão da linguagem está travada no projeto. [A]
- Se o PM quer banco local, ele mandaria subir via Docker Compose na mesma versão de produção. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** projetos dentro do FS Linux, versão por projeto, serviços em containers, Ubuntu como padrão para iniciante.
- **Concordo em parte:** o stack de ferramentas. Em 2026 o caminho do próprio Akita é Linux nativo com Omarchy (Hyprland, LazyVim, mise). Para um PM iniciante no Windows, WSL2 + Ubuntu + VS Code + mise + Docker é o caminho com menos atrito; Arch acrescenta poder e manutenção. [C]
- **Discordo / alternativa:** "WSL não tem systemd, por isso use Docker" deixou de ser verdade (systemd disponível desde 2022); o motivo bom continua sendo isolar versões. [C]

## Correções
| No original | Correto |
|---|---|
| `pacman install docker` | `sudo pacman -S docker` |
| Vim "fork do Brian Moolenar" | Bram Moolenaar (falecido em 2023) [C] |
| Protocolo "P9" | 9P (Plan 9 Filesystem Protocol) |
| `chmod -R 600 .ssh` | O diretório precisa de 700 (sem o bit x não dá para entrar); arquivos de chave 600 [C] |
| "Chave pública acessa tudo que a privada assina e vice-versa" (para assinar pacotes) | A chave pública verifica a assinatura feita com a privada; não "acessa" conteúdo [C] |
| CentOS e SuSE "baseados no RedHat" | CentOS é derivado do RHEL (e virou CentOS Stream); openSUSE usa RPM mas não é derivado do Red Hat [C] |
| "SolarGraph" | Solargraph |
| "desafado", "insipiente", "analizar" | defasado, incipiente, analisar |
| "Endeavor" | EndeavourOS |

## Termos explicados para o PM
- **WSL2:** um Linux de verdade rodando escondido numa máquina virtual dentro do Windows.
- **Distro:** "sabor" de Linux (Ubuntu, Arch, Fedora), com seu jeito de instalar programas.
- **Gerenciador de pacotes (apt, pacman, yay):** "loja de apps" de linha de comando.
- **AUR:** repositório da comunidade Arch com receitas para quase qualquer programa.
- **LSP:** protocolo que deixa qualquer editor ter autocompletar e avisos de uma linguagem.
- **asdf / mise:** ferramenta que troca a versão de Node, Ruby, Python etc. por pasta de projeto.
- **VHDX:** arquivo que funciona como um disco inteiro virtual.

## Ligações
- [Akitando #128] Entendendo Pacotes com Slackware (2022)
- [Akitando #134] Top 3 Distros Linux (2022)
- Omakub pra Manjaro e ArchWSL (2024)
- Instalando Omarchy 2.0 do Zero (2025)
- Omarchy 2.0 - Mise pra organizar ambientes (2025)
- Omarchy 2.0 - LazyVim - LazyExtras (2025)
