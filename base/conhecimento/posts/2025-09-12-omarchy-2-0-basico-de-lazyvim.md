# Omarchy 2.0 - Básico de LazyVim

- **Fonte:** https://akitaonrails.com/2025/09/12/omarchy-2-0-basico-de-lazyvim/
- **Data:** 12/09/2025 · **Tipo:** tutorial
- **Situação em 2026:** Atual · comandos básicos de Vim/LazyVim não mudam.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O mínimo para sair do VS Code/Nano: abrir arquivos, navegar buffers, sair, modo normal × inserção, combinar operador + movimento (`dw`, `d4j`, `ciw`), bloco vertical (`Ctrl+v`), busca e troca (`:%s` ou `Space sr`), e deixar o which-key ensinar o resto.

## Quando a LLM deve consultar este cartão
- Ensinar o PM a editar um arquivo de configuração no terminal/servidor.
- Explicar a "gramática" do Vim ou atalhos do LazyVim.

## Regras práticas
1. Configurações próprias do LazyVim vão em `~/.config/nvim/lua/config/` (Lua); não mexa em `lazyvim.json`; `lazy-lock.json` trava as versões dos plugins como um lockfile de npm. [A]
2. Leader = espaço. Abrir arquivo: `Space e` (Neo-tree; `?` para ajuda), `Space Space` (busca), `:e nome`. `Esc` cancela qualquer coisa. [A]
3. Buffers = abas: `]b` próximo, `[b` anterior, `Space bd` fecha, `Space bo` fecha os outros. [A]
4. Sair: `Space q`, `:q`, `:q!` (sem salvar), `:wq` (salva e sai). [A]
5. Navegação: `hjkl`, `w`/`b` palavra, `gg` início, `G` fim; `v` seleciona, `x` corta, `p` cola, `u` desfaz; `i` entra em edição, `Esc` volta. [A]
6. Combine operador + quantidade + movimento: `dw`, `db`, `d4w`, `d4j`; `ciw` troca a palavra sob o cursor; `ce` até o fim da palavra; `C` até o fim da linha. Essa mudança de paradigma é o que vale aprender. [A]
7. `Ctrl+v` = seleção de bloco vertical; `Shift+i` insere no começo de várias linhas. `gco` adiciona comentário abaixo. [A]
8. Buscar e trocar: `:%s/antigo/novo/` (regex dialeto do Vim; use `/g` para todas as ocorrências na linha [C]) ou `Space sr` (grug-far). [A]
9. Muita gente remapeia Caps Lock para Esc. [A]
10. Pratique com vim-be-good (Primeagen) e aprenda mais no canal do Eustáquio Rangel (@Taq). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Depois de aprender, editor que obriga a usar mouse incomoda | Paradigma operador+movimento | 2025 | Opinião |
| Bloco vertical é o que ele mais usa em código | — | 2025 | Pessoal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| LazyVim (which-key, Neo-tree, grug-far, ts-comments) | Neovim pronto | Sempre | — | Linux/Mac | Atual |
| vim-be-good | Treino interativo | Iniciantes | — | Neovim | Atual |
| Cheatsheet vim.rtorr.com | Referência | Consulta | — | Web | Atual |

## Receitas e comandos
```
Space e | Space Space | :e arquivo | ]b [b | Space bd | :wq | :q!
gg G | v j x p u | i … Esc | dw db d4w d4j | ciw ce C | Ctrl+v … Shift+i | :%s/de/para/g | Space sr
```

## Como o Akita decidiria (heurísticas)
- Se o PM precisa editar um arquivo num servidor, ele ensinaria os 10 comandos acima em vez de instalar outro editor. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** foco no mínimo útil e no which-key.
- **Concordo em parte:** para o PM, `nano` resolve emergências; Vim vale se ele for usar com frequência. [C]
- **Discordo / alternativa:** nada.

## Correções
| No original | Correto |
|---|---|
| "Modo de comando" (padrão ao abrir) | O nome oficial é modo normal; "command-line mode" é o dos `:` [C] |
| `x` no modo visual "corta"; sozinho no modo normal | No modo normal `x` apaga o caractere sob o cursor (e guarda no registro) [C] |
| `:%s/domínio/DOMAIN/` troca "todas as palavras" | Sem `/g`, troca só a primeira ocorrência de cada linha [C] |
| "faz a mesma coisa quem um NPM", "te obrigado" | que um NPM, te obriga |

## Termos explicados para o PM
- **Modo normal / inserção:** no normal cada tecla é um comando; no de inserção você digita texto.
- **Operador + movimento:** "apague (d) + 4 palavras (4w)"; como uma frase.
- **Regex:** padrão de busca de texto.

## Ligações
- Omarchy 2.0 - LazyVim - LazyExtras (2025)
- [Akitando #115] Teclados (navegação Vim nas camadas) (2022)
