# Omarchy 2.0 - Mise pra organizar ambientes de desenvolvimento

- **Fonte:** https://akitaonrails.com/2025/09/07/omarchy-2-0-mise-pra-organizar-ambientes-de-desenvolvimento/
- **Data:** 07/09/2025 · **Tipo:** post (dica)
- **Situação em 2026:** Atual · regra central do método dele para ambiente de dev: versões travadas por projeto (mise) + bancos em Docker Compose.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Nunca instale a linguagem do projeto pelo gerenciador de pacotes do sistema: trave a versão por projeto com mise (arquivo versionado no Git), suba bancos com Docker Compose na mesma versão de produção, e edite com LazyVim; esse é o combo do desenvolvedor web produtivo.

## Quando a LLM deve consultar este cartão
- Começar ou clonar qualquer projeto (Ruby, Node, Python, Go...).
- "Funcionava ontem e hoje quebrou depois de atualizar o sistema".
- Gerar projeto novo numa versão específica (rails new, create-next-app).
- Decidir como rodar o banco de dados em desenvolvimento.

## Regras práticas
1. `yay -S ruby python` / `apt install ruby python3` para projeto é o jeito ERRADO: a versão muda a cada atualização do sistema. [A]
2. Versão local e de produção TÊM QUE SER AS MESMAS; todo projeto deve estar travado em versões fixas. Esquecer isso é o erro mais primário de júnior. [A]
3. Dentro do projeto: `mise use ruby@3.2.3`, `mise use node@14.21.3`; versione o arquivo gerado (`.tool-versions`) no Git. [A]
4. Ative o mise no shell (`eval "$(mise activate zsh)"`) e use um prompt que mostre as versões ativas (Starship) para notar quando está na versão errada. [A]
5. `mise list` mostra versões pedidas e "missing"; `mise use` instala e ativa. [A]
6. Fora de um projeto, rode com versão específica: `mise exec ruby@3.2.3 -- rails new app`. Vale para generators de Node também. [A]
7. Faça o editor enxergar o mise (no Neovim, prefixar os shims no PATH). [A]
8. Bancos de dados: cada projeto DEVE ter um `docker-compose.yml` subindo só os bancos, na versão de produção; nunca dependa do pacote do sistema. Não precisa containerizar a linguagem; para isso, mise. [A]
9. Mise + Docker Compose + LazyVim é tudo que um dev web precisa. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Mise é o jeito mais fácil de travar versões em 2025 | Já vem no Omarchy, compatível com .tool-versions | 2025 | Sim |
| Linguagem fora de container; banco em container | Eficiência de recursos | 2025 | Sim (é a prática dele) |
| Omarchy é a recomendação para todo iniciante; Arch com archinstall é tão fácil quanto Ubuntu; Hyprland mais bonito que macOS | — | 2025 | Opinião (ver "Indicado pra Iniciantes?") |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| mise | Versões por projeto, exec | Todo projeto | — | Linux/Mac (Windows parcial) [C] | Atual |
| `.tool-versions` / `mise.toml` | Arquivo de versões | Versionar no Git | — | — | Atual |
| Docker Compose | Bancos por projeto | Sempre | Instalar Postgres no SO | Todos | Atual |
| Starship (preset Pure) | Prompt com versões | Sempre | — | Shells | Atual |
| Menu do Omarchy (Install > Development) | Instalar stacks | Atalho | — | Omarchy | Atual |

## Receitas e comandos
```bash
yay -S mise && echo 'eval "$(mise activate bash)"' >> ~/.bashrc
cd ~/Projects/meu-projeto
mise use ruby@3.2.3 && mise use node@14.21.3   # grava as versões no diretório
git add .tool-versions
mise list                                      # ver "missing"
mise exec ruby@3.2.3 -- rails new todo-exercise
```
```lua
-- ~/.config/nvim/lua/config/mise.lua
vim.env.PATH = vim.env.HOME .. "/.local/share/mise/shims:" .. vim.env.PATH
```

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "instala Python pra mim", ele instalaria via mise travado no projeto, nunca pelo sistema. [A]
- Se o projeto precisa de Postgres/Redis, ele criaria docker-compose.yml com as versões de produção. [A]
- Se algo quebrou após atualizar o sistema, primeiro passo: conferir se as versões estão travadas. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** integralmente; é prática universal.
- **Concordo em parte:** em Python, além da versão do interpretador, as dependências precisam de lockfile próprio (uv/poetry); mise sozinho não resolve isso. [C]
- **Discordo / alternativa:** nada.

## Correções
| No original | Correto |
|---|---|
| `mise use` "vai criar o arquivo .tool-versions" | Se já existe `.tool-versions`, o mise atualiza esse; num diretório sem arquivo, o padrão é criar `mise.toml` [C] |
| "Omarchy já trás" | traz |

## Termos explicados para o PM
- **Travar versão:** registrar no projeto qual versão exata da linguagem ele usa, para todos usarem a mesma.
- **Shim:** atalho que redireciona o comando `ruby` para a versão certa conforme a pasta.
- **Docker Compose:** arquivo que sobe os bancos de dados do projeto em containers.

## Ligações
- Omakub pra Manjaro e ArchWSL (2024) (quando ele achava que não valia trocar o asdf)
- [Akitando #114] Setup com Arch e WSL2 (asdf, 2022)
- [Akitando #139] Containers (2023)
- Omarchy 2.0 - ZSH Configs (2025)
