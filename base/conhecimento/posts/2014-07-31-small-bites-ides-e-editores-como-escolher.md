# [Small Bites] IDEs e Editores, como escolher?

- **Fonte:** https://akitaonrails.com/2014/07/31/small-bites-ides-e-editores-como-escolher/
- **Data:** 31/07/2014 · **Tipo:** post (guia opinativo)
- **Situação em 2026:** Datado nas ferramentas (Atom morreu em 2022; TextMate parado; VS Code dominou; ripgrep superou o Ag; WSL mudou o "não use Windows"), Atemporal nos critérios (o que um editor precisa ter, foco > atalhos, saber o básico de Vim, testar em vez de depender de debugger).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Para linguagens dinâmicas (Ruby, Python), um editor rápido com busca difusa, regex, seleção em coluna, splits e snippets, mais terminal e testes, vale mais que uma IDE pesada; produtividade vem de foco, não de atalhos.

## Quando a LLM deve consultar este cartão
- O PM pergunta qual editor ou IDE instalar.
- Configurar ambiente de desenvolvimento no Windows para Ruby/Python/PHP.
- Buscar texto em muitos arquivos de um projeto.
- Decidir entre depurar com debugger ou com testes.

## Regras práticas
1. Escolha pelo perfil: Vim (open source, "old school"), editor moderno (na época Sublime/Atom; hoje VS Code [C]), IDE completa da JetBrains (RubyMine, PyCharm) se quiser refatoração e debug avançados. [A + C]
2. Um bom editor precisa de: busca difusa de arquivos (Cmd-T/CtrlP), find/replace com regex, seleção vertical (coluna), multicursor, painéis divididos (código de um lado, teste do outro), temas legíveis, snippets e abrir pela linha de comando em ~1 s. Editor sem seleção em coluna "não presta para desenvolver". [A]
3. Produtividade é foco: desligue notificações, uma tarefa por vez do começo ao fim; contar keystrokes é desculpa. [A]
4. Todo programador deve saber o básico de Vim para editar arquivos via SSH em servidores (embora o ideal seja deploy automatizado e não editar servidor à mão). [A]
5. Snippets só para trechos pequenos; para boilerplate use geradores do framework; senão o código vira copy-paste. [A]
6. Code folding não pode virar muleta para arquivos e métodos grandes demais: refatore. [A]
7. Para busca em muitos arquivos, use ferramenta especializada: grep < ack < ag (no benchmark citado: 11 s, 3 s, 1 s). [A] Em 2026, ripgrep (`rg`) é o padrão. [C]
8. Não use Windows como máquina de desenvolvimento para nada além de Java/.NET: Ruby, Python, PHP, Perl dependem de POSIX e "uma parte funciona, nunca 100%"; use VM Linux (Vagrant). [A] Em 2026: no Windows, use WSL2 (o próprio Akita muda de ideia em 2016-2019). [C]
9. Não remapeie atalhos para imitar o editor antigo; decore meia dúzia e use os menus. [A]
10. Em Ruby/Python, faça testes (TDD ou depois) e use `binding.pry`/debugger só quando precisar; IDE pesada é desnecessária. Para desktop/mobile (Xcode, Visual Studio, Swing) a IDE é necessária. [A]
11. Tema escuro de baixo contraste (Solarized Dark) para o dia todo; tema claro para projetor. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Ruby não precisa de IDE nem de autocomplete pesado | Poucas classes de coleção (Array, Hash) vs. dezenas em Java | 2014 | Em parte: em 2026 LSP (Ruby LSP) e assistentes de IA dão autocomplete em qualquer editor [C] |
| Sublime Text vale os US$ 70 | Melhor editor moderno | 2014 | Ainda existe; VS Code gratuito dominou [C] |
| Eclipse abre em 17 s, inaceitável | Medição no MacBook com SSD | 2014 | Princípio vale: ferramenta lenta muda seu fluxo |
| Windows ruim para dev não-.NET | Falta POSIX; instaladores gambiarra | 2014 | Superado pelo WSL2 [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Vim / MacVim (+YADR, CtrlP, NERDTree, vim-rails) | Editor modal | Servidores via SSH; quem quer terminal | — | Todos | Vim/Neovim atuais [C] |
| Emacs (+Prelude) | Editor extensível | Quem gosta de Lisp | — | Todos | Atual |
| Sublime Text | Editor rápido comercial | — | — | Win/Mac/Linux | Vivo, nicho [C] |
| Atom | Editor em JS do GitHub | — | — | — | Descontinuado em 2022 [C] |
| VS Code | [C] Editor padrão de mercado | Iniciantes e times | — | Todos | Atual [C] |
| TextMate 1.5 | Editor da era Rails 2006-2009 | Só nostalgia | Novos usuários | macOS | Parado |
| RubyMine / IntelliJ / PyCharm / ReSharper | IDEs JetBrains | Refatoração e debug pesados | — | Todos | Atuais |
| Eclipse, NetBeans, Xcode, Visual Studio | IDEs | Java Swing, iOS/macOS, Windows desktop | Web com linguagem dinâmica | Respectivos | Atuais (NetBeans nicho) |
| Dreamweaver, Notepad++, UltraEdit | — | — | Desenvolvimento ("não use") | Windows | — |
| grep, ack, ag | Busca em arquivos | ag no lugar de grep (2014) | — | Unix | ripgrep é o sucessor [C] |
| Dash / Zeal | Documentação offline | Consultar APIs | — | Mac / Linux-Windows | Atuais |
| pry-rails | Debug no console | Pontual | Substituir testes | Ruby | Atual; Ruby 3.1+ traz `debug` [C] |
| Cygwin, Windows Services for UNIX | POSIX no Windows | — | — | Windows | Substituídos por WSL [C] |
| Heroku (`git push heroku master`) | Deploy | Rails simples | — | PaaS | Ainda existe; plano grátis acabou em 2022 [C] |

## Receitas e comandos
```bash
ag -i termo caminho/          # 2014
rg -i termo caminho/          # [C] equivalente moderno
curl -sS https://getcomposer.org/installer | php   # Composer no Linux (2014)
sudo apt-get install python-pip python-virtualenv  # 2014; hoje: python3-pip, python3 -m venv [C]
```

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "qual IDE?", ele responderia que depende da linguagem: para web dinâmica, editor bom + terminal; para iOS/Windows/Java desktop, a IDE oficial. [A]
- Se a ferramenta demora para abrir, ele trocaria. [A]
- Se o PM estiver em Windows querendo Ruby/Python, ele colocaria Linux por baixo (VM em 2014; WSL2 a partir de 2019). [A + D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** critérios de editor, foco, testes, básico de Vim.
- **Concordo em parte:** "sem autocomplete": LSP e IA mudaram o jogo; usar não é fraqueza, desde que se entenda o código.
- **Discordo / alternativa:** recomendação concreta para o PM iniciante em 2026: VS Code (ou Cursor/Zed) + terminal + Git; Vim básico para servidor.

## Termos explicados para o PM
- **IDE:** editor + compilação + depurador num pacote.
- **POSIX:** padrão de interfaces do Unix que Linux e macOS seguem; Windows não.
- **Regex:** padrões de busca de texto (ex.: "todas as palavras que começam com A").
- **Busca difusa (fuzzy):** achar arquivo digitando pedaços do nome.

## Ligações
- [Small Bites] Vagrant + Ubuntu 14.04 + Chef Solo · https://akitaonrails.com/2014/07/28/small-bites-vagrant-ubuntu-14-04-chef-solo/
- O Ano do Linux no Desktop, pela Microsoft?? · https://akitaonrails.com/2016/04/12/o-ano-do-linux-no-desktop-pela-microsoft/
