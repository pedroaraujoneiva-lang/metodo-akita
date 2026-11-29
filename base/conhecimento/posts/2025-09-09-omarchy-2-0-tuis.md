# Omarchy 2.0 - TUIs (Terminal User Interface Apps)

- **Fonte:** https://akitaonrails.com/2025/09/09/omarchy-2-0-tuis/
- **Data:** 09/09/2025 · **Tipo:** post (dica/ensaio)
- **Situação em 2026:** Atual · a defesa de apps de terminal (TUIs) e a lista de ferramentas continuam válidas.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Linux tem poucas GUIs boas e os apps "modernos" são Electron pesado; para ferramentas simples, prefira (e construa) TUIs: leves, bonitas em terminais modernos, fáceis de fazer com BubbleTea/Gum e acessíveis por SSH, sem front-end nem deploy.

## Quando a LLM deve consultar este cartão
- O PM pede uma ferramenta interna simples (painel, utilitário, CRUD de uso próprio): avaliar TUI antes de app web.
- Melhorar um script Bash com menus/confirmações.
- Escolher ferramentas de terminal para banco, Docker, Git, API, disco.
- Registrar uma TUI ou webapp como "app" no Omarchy/Hyprland.

## Regras práticas
1. Para ferramenta simples de uso próprio ou de servidor, considere TUI: sem framework de front-end, sem hospedar na internet, roda via SSH num home server. [A]
2. Evite empilhar apps Electron em máquina com pouca RAM (Discord, Spotify...). [A]
3. Para dar interface a um script Bash, use Gum (`gum choose`, `gum input`, `gum confirm`); para app completo em Go, BubbleTea. [A]
4. Use Nerd Fonts no terminal para ícones (eza, prompts). [A]
5. No Omarchy, `omarchy-tui-install` / `omarchy-webapp-install` criam um `.desktop` em `~/.local/share/applications` para abrir TUI/site como app; dá para remover apagando o arquivo. [A]
6. Sem GUI boa nativa, use webapps (Canva, ChatGPT) como janelas dedicadas. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| GIMP e LibreOffice são feios e antiquados | Iguais a 20 anos atrás | 2025 | Opinião |
| Apps Electron consomem RAM demais | — | 2025 | Sim |
| TUIs são excepcionais; "nada supera a simplicidade de uma linha de comando" | Leveza, SSH | 2025 | Sim, para ferramentas simples [D] |
| Interfaces deram a volta: skeuomorfismo → flat → estilo TUI | Filosofia | 2025 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| BubbleTea / Gum (Charm) | Construir TUIs / widgets para scripts | Ferramentas de terminal | Público leigo que não usa terminal [C] | Linux/Mac/Win | Atual |
| eza, htop/btop | ls moderno, monitor | Sempre | — | Linux/Mac | Atual |
| LazyGit, LazyDocker, oxker | Git e Docker | Sempre | — | Linux/Mac | Atual |
| dblab, LazySQL, rainfrog | Cliente de banco | Postgres/MySQL | — | — | Atual |
| Posting | Cliente de API (tipo Postman) | Testar APIs | — | — | Atual |
| discordo, Caligula, gdu, sc-im | Discord, gravar ISO, uso de disco, planilha | — | — | Linux | Atual |
| awesome-tuis | Lista de TUIs | Descobrir | — | GitHub | Atual |
| Omarchy (tui/webapp install) | Lançadores | Hyprland | — | Omarchy | Atual |

## Receitas e comandos
```bash
TYPE=$(gum choose "fix" "feat" "docs" "refactor" "test" "chore")
SCOPE=$(gum input --placeholder "scope")
gum confirm "Commit changes?" && git commit -m "$TYPE($SCOPE): $SUMMARY"
$OMARCHY_PATH/bin/omarchy-tui-install     # registra uma TUI como app
```

## Como o Akita decidiria (heurísticas)
- Se o PM pedir uma ferramenta interna só para ele, o Akita tenderia a uma TUI ou script com Gum antes de um app web. [D]
- Se o PM tiver máquina fraca, trocar apps Electron por TUIs/webapps. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** TUI para ferramenta de desenvolvedor e de servidor.
- **Concordo em parte:** para usuários não técnicos (ex.: colegas do PM fora de TI), app web ou planilha é mais acessível que terminal. [C]
- **Discordo / alternativa:** nada.

## Correções
Nenhuma relevante ("tão competente e completo quando" = quanto).

## Termos explicados para o PM
- **TUI:** programa com interface dentro do terminal (menus, tabelas, cores), operado pelo teclado.
- **Electron:** jeito de empacotar um site como app de desktop; prático, mas pesado.
- **`.desktop`:** arquivo que faz um programa aparecer no menu de apps do Linux.

## Ligações
- Omarchy 2.0 - LazyVim - LazyExtras (2025)
- Instalando Grafana no meu Home Server (2025)
