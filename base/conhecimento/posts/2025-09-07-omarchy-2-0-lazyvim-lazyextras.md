# Omarchy 2.0 - LazyVim - LazyExtras

- **Fonte:** https://akitaonrails.com/2025/09/07/omarchy-2-0-lazyvim-lazyextras/
- **Data:** 07/09/2025 · **Tipo:** post (dica)
- **Situação em 2026:** Atual · LazyVim continua sendo a distribuição de Neovim mais usada e a escolha dele.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Use Neovim com LazyVim (em qualquer distro) e ative o suporte às suas linguagens com `:LazyExtras`; isso cobre 90% do dia a dia, é mais leve que o VS Code, e "programador de verdade" não deveria fugir de aprender atalhos.

## Quando a LLM deve consultar este cartão
- Configurar editor para o PM ou para um projeto (Neovim × VS Code).
- Ativar LSP, linter, formatter e syntax highlight de uma linguagem no Neovim.
- Ensinar os atalhos básicos do LazyVim.

## Regras práticas
1. Não configure Neovim do zero para o dia a dia; use uma distribuição pronta (LazyVim, a favorita; AstroNvim; LunarVim foi a anterior). Configurar do zero é bom exercício, não rotina. [A]
2. Não use o Vim antigo; use Neovim (Lua no lugar de VimScript, melhorias de qualidade de vida). [A]
3. Ao abrir um projeto de linguagem nova, rode `:LazyExtras` e marque a linguagem em "Languages" (LSP, linter, snippets, highlight); não corra para o VS Code. [A]
4. Leia a página de plugins do LazyVim um por um; cada plugin tem atalhos próprios. [A]
5. Aprenda pelos menus que aparecem ao apertar o Leader (espaço) e depois digite a sequência de uma vez (ex.: `Espaço b b` troca de buffer). [A]
6. Atalhos iniciais: `Espaço Espaço` (achar arquivo), `Espaço e` (Neo-tree; `?` mostra ajuda), `:e`, `:w`, `:q`, `:wq`. [A]
7. LazyVim é mais leve e rápido que VS Code, ótimo em máquina antiga. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| LazyVim é o favorito atual | Pronto, documentado | 2025 | Sim |
| Não há motivo para usar o Vim antigo | Neovim é superior | 2025 | Sim (Vim segue mantido após a morte de Bram [C]) |
| "Programador de verdade" não fica no VS Code por preguiça de atalhos | — | 2025 | Opinião; VS Code é escolha legítima para muitos [C] |
| Recomenda o canal de Eustáquio Rangel para Neovim do zero | — | 2025 | Recomendação |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Neovim | Editor modal | Sempre que possível | — | Linux/Mac/Win | Atual |
| LazyVim (+ :LazyExtras) | Distribuição de configuração | Padrão dele | — | Qualquer com Neovim | Atual |
| AstroNvim, LunarVim | Alternativas | AstroNvim ok | LunarVim (parado) | — | — |
| Neo-tree, Telescope/picker, which-key | Explorador, busca, menus | Embutidos | — | — | Atual |
| VS Code | Editor | Quem não quer aprender modal [C] | — | Todos | Atual |

## Receitas e comandos
```bash
mv ~/.config/nvim{,.bak}
mv ~/.local/share/nvim{,.bak}; mv ~/.local/state/nvim{,.bak}; mv ~/.cache/nvim{,.bak}
git clone https://github.com/LazyVim/starter ~/.config/nvim
rm -rf ~/.config/nvim/.git
nvim            # depois: :LazyExtras → Languages → marcar com x
```

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um editor, ele indicaria Neovim + LazyVim; se o PM não quer curva de aprendizado, aceitaria VS Code a contragosto. [D]
- Se faltar suporte a uma linguagem no Neovim, `:LazyExtras` antes de qualquer plugin manual. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** distribuição pronta + extras é o caminho produtivo.
- **Concordo em parte:** para um PM não-dev que vai usar um agente de IA, um editor modal não é prioridade; VS Code/Cursor ou editor simples podem bastar. [C]
- **Discordo / alternativa:** nada técnico.

## Correções
Nenhuma relevante.

## Termos explicados para o PM
- **Neovim:** editor de texto de terminal, todo operado pelo teclado.
- **Leader:** tecla que inicia atalhos (no LazyVim, a barra de espaço).
- **Buffer:** arquivo aberto na memória do editor.
- **LSP:** serviço que dá autocompletar e avisos de erro para uma linguagem.

## Ligações
- Omarchy 2.0 - Básico de LazyVim (2025)
- [Akitando #114] Setup com Arch e WSL2 (LunarVim, 2022)
- Omakub pra Manjaro e ArchWSL (2024)
