# Omakub pra Manjaro e ArchWSL

- **Fonte:** https://akitaonrails.com/2024/10/30/omakub-pra-manjaro-e-archwsl/ · fork: https://github.com/akitaonrails/omakub-mj
- **Data:** 30/10/2024 · **Tipo:** post (setup comentado)
- **Situação em 2026:** Datado · o Omakub (Ubuntu) e o fork dele para Manjaro foram superados pelo Omarchy (Arch + Hyprland, 2025), que o próprio Akita adota; as ideias de fundo (Linux como ambiente de dev, Flatpak para apps gráficos, config pronta do Neovim, multiplexador de terminal, histórico sincronizado) continuam valendo.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Em 2024 Linux já é o melhor ambiente de desenvolvimento (exceto iOS e certas coisas de .NET), e um "omakase" pronto como o Omakub do DHH (ou o fork dele para Manjaro) entrega um desktop de dev moderno: yay + Flatpak, LazyVim, Zellij, mise e Atuin.

## Quando a LLM deve consultar este cartão
- Montar ambiente de desenvolvimento em Linux com o mínimo de configuração manual.
- Decidir onde instalar apps (pacote do sistema × Flatpak).
- Escolher configuração do Neovim, multiplexador de terminal (tmux/Zellij), gerenciador de versões (asdf/mise).
- Trabalhar em servidor remoto via SSH sem perder processos quando a conexão cai.
- Transferir arquivos entre aparelhos na rede local.

## Regras práticas
1. Fora iOS e algumas coisas de .NET, desenvolva em Linux; até jogos rodam bem via Steam/Proton. [A]
2. Na dúvida de distro, Ubuntu + Omakub; não há nada errado com Ubuntu. Escolher distro é como escolher marca de carro. [A]
3. Prefira gerenciador que cubra repositório oficial e comunitário com o mesmo comando (yay no Arch) a ficar adicionando chaves e repositórios de terceiros (apt + PPA/sources). [A]
4. Instale apps gráficos de terceiros (Spotify, Discord, Bitwarden) via Flatpak: dependências isoladas, sistema base mais limpo, atualizações separadas (`yay -Syu` para o sistema, `flatpak update` para apps). Exceção: editores como VS Code, que precisam ver todo o sistema de arquivos, vão pelo pacote nativo. [A]
5. Use uma configuração pronta de Neovim (LazyVim ou AstroNvim) em vez de montar do zero; monte do zero uma vez para aprender e depois desfaça. Se acha que faz melhor, mande pull request para o projeto. [A]
6. Ao entrar num servidor por SSH, abra logo tmux/Zellij: se a conexão cair, os processos continuam e você reconecta com `attach`. Também protege contra crash do ambiente gráfico. [A]
7. Conflito de atalhos (Zellij engole Ctrl+H/L do Neovim): use um modo prefixado (estilo tmux, `Ctrl+F` antes dos comandos) em vez de travar/destravar. [A]
8. Use um gerenciador de versões único para todas as linguagens (asdf ou mise) e trave a versão por projeto. [A]
9. Use Atuin para histórico do shell em SQLite, pesquisável e sincronizado (criptografado) entre máquinas; dá para hospedar seu próprio servidor se quiser controle total. [A]
10. LocalSend para transferir arquivos entre PC e celular na mesma rede (estilo AirDrop). [A]
11. Teste mudanças grandes de ambiente numa VM antes de aplicar na máquina principal. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Linux é superior a Windows/macOS para dev em 2024 | Ferramentas + Proton para jogos | 2024 | Sim (posição dele também em 2025–2026) |
| Saiu dos Macs ~2015 porque no Brasil Mac era inviável para juniors | Não queria parecer que sem Mac há desvantagem | 2015–2024 | Histórico pessoal |
| Prefere Manjaro GNOME no desktop e Windows 11 + ArchWSL no notebook | Instalador fácil | 2024 | Não: Omarchy em 2025 |
| LunarVim caiu em desuso; LazyVim virou o padrão | Comunidade convergiu | 2024 | Sim |
| Zellij é o tmux moderno | — | 2024 | Ambos ativos [C] |
| mise é "o mesmo que asdf em Rust"; não vale trocar; reescrever em Rust divide esforços | Crítica à reescrita | 2024 | Ele muda de ideia e adota mise em 2025 |
| Framework faz notebooks modulares que evitam lixo eletrônico | Reparabilidade | 2024 | Sim |
| Apple ficou totalmente para trás em jogos | Bazzite, ROG Ally, Steam Deck | 2024 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Omakub (DHH) | Script que configura Ubuntu para dev | Ubuntu | Outras distros | Ubuntu | Atual, mas o foco do DHH foi para o Omarchy [C] |
| omakub-mj (fork do Akita) | Omakub para Manjaro/Arch | 2024 | Hoje (use Omarchy) | Manjaro/Arch | Superado |
| yay / pacman / AUR | Pacotes no Arch | Arch | — | Arch | Atual |
| Flatpak | Apps gráficos isolados | Apps de terceiros | Editores que precisam do FS todo | Linux | Atual |
| LazyVim / AstroNvim | Neovim pronto | Sempre | — | Linux/Mac | LazyVim é a escolha dele |
| Zellij / tmux / screen | Multiplexador de terminal | SSH, sessões longas | — | Linux/Mac | Atual |
| mise / asdf | Versões de linguagens | Projetos múltiplos | — | Linux/Mac | Ele adota mise em 2025 |
| Atuin | Histórico de shell sincronizado | Várias máquinas | Se não quer dados na nuvem (use servidor próprio) | Linux/Mac | Atual |
| Tactile (extensão GNOME) | Organizar janelas por grade | GNOME | — | GNOME | Atual |
| Ulauncher | Lançador estilo Spotlight com extensões | GNOME | — | Linux | Atual |
| Flameshot, GNOME Sushi | Captura de tela, preview | GNOME | — | Linux | Atual |
| LocalSend | Transferir arquivos na rede local | Sempre | — | Todos | Atual |
| Bazzite | Fedora para jogos/handhelds | ROG Ally, Steam Deck | — | Linux | Atual |
| Framework Laptop | Notebook modular | Reparabilidade | — | Linux/Windows | Atual |
| exa | `ls` moderno | — | — | — | Abandonado; use eza [C] |

## Receitas e comandos
```bash
yay -S alacritty --noconfirm          # em vez de apt + chave + sources.list
yay -S brave-browser --noconfirm
yay -Syyuu                            # atualizar sistema
flatpak search discord && flatpak install flathub com.discordapp.Discord
flatpak update -y                     # atualizar apps
zellij attach                         # reconectar à sessão (ou tmux attach)
mise use node@14.21.3                 # instala e usa no diretório
mise use --global node@22.3.0
atuin register ; atuin sync           # histórico sincronizado
```

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "Mac, Windows ou Linux para programar?", ele diria Linux, exceto se o produto for app iOS. [A]
- Se o PM quiser instalar app gráfico, Flatpak; se for ferramenta de dev/sistema, pacote nativo. [A]
- Se o PM vai rodar algo demorado num servidor por SSH, ele mandaria abrir tmux/Zellij antes. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** Flatpak para apps, LazyVim, multiplexador em SSH, Linux para dev.
- **Concordo em parte:** a crítica ao mise. Na prática o mise trouxe vantagens (velocidade, `mise.toml`, tarefas e variáveis de ambiente por projeto) e o próprio Akita passa a usá-lo em 2025. [C + ver cartão "Omarchy 2.0 - Mise"]
- **Discordo / alternativa:** nada relevante.

## Correções
| No original | Correto |
|---|---|
| "exa" como substituto de `ls` que o Omakub instala | O Omakub instala o eza (fork mantido do exa) [C, conferir] |
| `mise use --env local node@...` para versão por diretório | `mise use node@...` já grava no diretório atual (`mise.toml`); `--env local` cria `mise.local.toml` [C] |
| "se bugs de interface" | sem bugs de interface |

## Termos explicados para o PM
- **Omakase/Omakub:** "deixa que o chef escolhe": um script que já instala e configura tudo com escolhas opinadas.
- **Flatpak:** formato de app que roda em container, com dependências próprias.
- **Multiplexador (tmux/Zellij):** mantém suas sessões de terminal vivas mesmo se a conexão cair.
- **Gerenciador de versões (mise/asdf):** troca automaticamente a versão da linguagem conforme a pasta do projeto.

## Ligações
- [Akitando #114] O Melhor Setup Dev com Arch e WSL2 (2022)
- Instalando Omarchy 2.0 do Zero (2025)
- Omarchy 2.0 - Mise / LazyVim / ZSH / TUIs (2025)
