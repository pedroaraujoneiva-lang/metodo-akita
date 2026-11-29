# Omarchy 2.0 - ZSH Configs

- **Fonte:** https://akitaonrails.com/2025/09/07/omarchy-2-0-zsh-configs/ · config: https://github.com/akitaonrails/omarchy-zsh
- **Data:** 07/09/2025 · **Tipo:** post (dica)
- **Situação em 2026:** Atual · configuração pessoal de shell; a regra de segredos fora do repositório é atemporal.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Troque o Bash do Omarchy por ZSH com a config dele (dotfiles versionados no Git), mantendo segredos num arquivo separado e ignorado (`chmod 600`), histórico no Atuin com a chave guardada num cofre, prompt Starship por preset e aliases curtos de Git.

## Quando a LLM deve consultar este cartão
- Organizar dotfiles/config de shell num repositório.
- Onde guardar chaves de API e senhas na máquina de desenvolvimento.
- Configurar Atuin, Starship, aliases de Git, `sgpt` no terminal.
- Trocar a entrada de vídeo do monitor pelo terminal (ddcutil).

## Regras práticas
1. Dotfiles podem ir para o Git, mas segredos ficam num arquivo local separado (`~/.config/zsh/secrets`, `chmod 600`, no `.gitignore`). Nunca misture configuração com segredo. [A]
2. Ao registrar o Atuin, guarde a chave de criptografia num cofre (Bitwarden, 1Password); sem ela não recupera o histórico numa máquina nova (`atuin key` mostra a chave). [A]
3. Prefira presets do Starship a montar o prompt na mão via `PS1`. [A]
4. Revise variáveis de ambiente herdadas da config de outra pessoa (ex.: `OLLAMA_MODELS` apontando para o NAS dele) e remova o que é específico da máquina dela (ex.: `source ~/.config/zsh/mounts`). [A]
5. Aliases curtos para comandos repetidos (`g a .`, `g c "msg"`, `g ps`, `g pl`, `g l`) reduzem digitação. [A]
6. Bash é perfeitamente usável; ZSH é preferência pessoal. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Prefere ZSH a Bash/Fish | Gosto pessoal | 2025 | Pessoal |
| Atuin na nuvem é seguro porque é criptografado | Criptografia de ponta a ponta | 2025 | Sim, com chave bem guardada [C] |
| Prompt Pure via Starship | Gosto | 2025 | Pessoal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ZSH + zoxide | Shell + `cd` inteligente | Preferência | — | Linux/Mac | Atual |
| Atuin | Histórico sincronizado | Várias máquinas | Sem guardar a chave | Linux/Mac | Atual |
| Starship | Prompt | Sempre | — | Shells | Atual |
| ddcutil | Controlar monitor via DDC/CI (trocar entrada) | 2 GPUs/2 entradas | — | Linux | Atual |
| sgpt (Docker) + OpenRouter | IA no terminal | Lembrar sintaxe | — | Linux | Atual |
| Ollama (variáveis) | LLM local | — | — | Linux | Atual |

## Receitas e comandos
```bash
yay -S zsh zoxide && chsh -s $(which zsh)
git clone https://github.com/akitaonrails/omarchy-zsh.git ~/.config/zsh
ln -s ~/.config/zsh/.zshrc ~/.zshrc
touch ~/.config/zsh/secrets && chmod 600 ~/.config/zsh/secrets   # export OPENAI_API_KEY=...
yay -S atuin && atuin register -u USUARIO -e EMAIL && atuin import auto && atuin sync
atuin key                         # guarde no cofre!
git config --global alias.s status ; git config --global alias.c 'commit -m'
sudo ddcutil -d 1 setvcp 60 0x12  # trocar entrada do monitor (HDMI)
```

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para versionar configurações, ele separaria segredos num arquivo ignorado. [A]
- Se o PM usa várias máquinas, Atuin com chave no cofre. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** separação de segredos, chave no cofre.
- **Concordo em parte:** segredos em arquivo de texto exportado para o ambiente do shell ficam visíveis para todo processo do usuário; um gerenciador (pass, 1Password CLI, `secret-tool`) é mais seguro. [C]
- **Discordo / alternativa:** nada.

## Correções
| No original | Correto |
|---|---|
| Exemplo `g ca "initial commit"` | O alias `ca` não aparece na lista que ele configura; seria preciso criar `git config --global alias.ca 'commit --amend -m'` [C] |
| Arquivo de aliases citado como `~/.config/aliases` no fim | Antes ele diz `~/.config/zsh/aliases` |

## Termos explicados para o PM
- **Dotfiles:** arquivos de configuração pessoal (começam com ponto).
- **chmod 600:** só o dono lê e escreve o arquivo.
- **Alias:** apelido curto para um comando longo.

## Ligações
- Instalando Omarchy 2.0 do Zero (2025)
- Omarchy 2.0 - Mise (2025)
- [Akitando #112] Heroku (segredos em variáveis de ambiente) (2022)
