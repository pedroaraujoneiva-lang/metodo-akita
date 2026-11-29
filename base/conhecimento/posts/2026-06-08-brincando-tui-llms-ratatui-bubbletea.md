# Brincando de TUI com LLMs - Ratatui+Bubbletea

- **Fonte:** https://akitaonrails.com/2026/06/08/brincando-tui-llms-ratatui-bubbletea/
- **Data:** 08/06/2026 · **Tipo:** post (ferramentas pequenas feitas com agentes + escolha de linguagem)
- **Situação em 2026:** Atual · a tese "com LLM escrevendo, o custo de ergonomia do Rust cai" e a disciplina para apps pequenos (testes, builds, XDG, pacotes) seguem válidas.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Código pequeno ficou barato: com agentes fazendo o trabalho braçal, ele cria ferramentas de "coceira própria" em Rust (e uma camada de tema estilo Bubble Tea sobre o Ratatui), mas sem virar gambiarra: testes, builds automatizados, pacotes e caminhos XDG.

## Quando a LLM deve consultar este cartão
- Escolher linguagem para uma ferramenta pequena (CLI/TUI) quando o agente vai escrever quase tudo.
- O PM quer personalizar um app de terceiros: fork ou extensão?
- Padrões mínimos de qualidade para utilitários internos.

## Regras práticas
1. Quando o LLM escreve a maior parte do código, a dificuldade de uma linguagem pesa menos para você; escolha pelo resultado (Rust: cargo, testes fáceis, binário limpo, sem erros de memória). Mande rodar testes e corrigir warnings; não aceite a primeira versão. [A]
2. Escrevendo à mão, Python ou Go seriam mais confortáveis para utilitários pequenos. [A]
3. Não reimplemente o mesmo tema/widgets em cada projeto: extraia uma biblioteca pequena por cima da base (sem substituí-la). [A]
4. Para personalizar app de terceiros, evite fork (vira dívida eterna de merge); prefira extensão por fora: módulo GTK, wrapper, config, CSS, script. [A]
5. Mesmo ferramenta pessoal deve ter testes, build automatizado, release, pacote (AUR) e respeitar XDG (`~/.config`, `~/.cache`, `~/.local/share`), para dar para atualizar, remover e receber contribuição. [A]
6. Não abra código colado em dados pessoais/financeiros; se for mostrar, use dados falsos e avise. [A]
7. Reaproveite contas/infra que já existem (GNOME Online Accounts) em vez de criar outro login/OAuth e mais um segredo espalhado. [A]
8. A fase pós-lançamento (bugs em outros sistemas operacionais, empacotamento, caminhos diferentes) é o que transforma experimento em ferramenta. [A]
9. Divida a ideia em tarefas pequenas para o agente: ler o projeto antigo, modernizar dependências, testar, adicionar módulo, organizar, corrigir, empacotar. Seu papel é supervisão e decisão. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Rust ficou atraente para TUIs com LLMs | O LLM briga com o borrow checker | jun/2026 | Sim |
| Modelos atuais são competentes em Rust | Com testes e correção de warnings | jun/2026 | Sim |
| Ratatui por padrão não é bonito; prefere a estética da Charm | Gosto pessoal | — | Opinião |
| "A parte divertida de programar voltou" | Coceiras viram ferramentas em horas | jun/2026 | — |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ratatui | TUI em Rust | TUIs sérias em Rust | — | Todos | Atual |
| Bubble Tea / gum (Charm) | TUI em Go / scripts interativos | Go, shell scripts | — | Todos | Atual |
| ratatui-bubbletea | Tema e componentes estilo Charm sobre Ratatui | Projetos dele | — | — | Atual (pequeno) |
| ai-usagebar | Monitorar uso de planos de LLM (Waybar/TUI) | — | — | Linux, Windows | Atual |
| ghpending, google-calendar-tui, clock-tui | Utilitários pessoais | — | — | Linux | Atual |
| GTK_MODULES | Estender app GTK sem fork | Personalização | — | Linux/GNOME | Atual |
| ai-jail, ai-memory | Sandbox e memória para agentes | — | — | — | Atuais |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser uma ferramenta interna pequena, ele faria um repo próprio com testes e empacotamento, mesmo que pequena. [A]
- Se o PM quiser mudar um detalhe num app grande de terceiros, ele procuraria um ponto de extensão antes de forkar. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** extensão em vez de fork; disciplina mínima em utilitários.
- **Concordo em parte:** escolher Rust "porque o LLM escreve" transfere o custo para a revisão: se ninguém do time lê Rust, depurar em produção fica difícil. [C]
- **Discordo / alternativa:** para ferramentas que outras pessoas do time vão manter, prefira a linguagem que o time domina. [C]

## Termos explicados para o PM
- **TUI:** aplicativo com interface no terminal (menus, tabelas, cores), sem janelas gráficas.
- **Fork:** cópia própria de um projeto, que você passa a manter separado.
- **XDG:** padrão de onde guardar configurações, cache e dados no Linux.
- **Arquitetura Elm:** estado + mensagem → novo estado → tela; forma simples de organizar interfaces.

## Ligações
- Terminando minha maratona de IA: https://akitaonrails.com/2026/05/14/terminando-maratona-ia-sucesso-ou-fracasso/
- Crystal / easy-ffmpeg (escolha de linguagem para CLI em mar/2026): https://akitaonrails.com/2026/03/07/crystal-e-um-wrapper-inteligente-pro-ffmpeg-feito-em-3-horas-easy-ffmpeg/
