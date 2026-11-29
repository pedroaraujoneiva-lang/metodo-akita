# Micro Tutorial de Git

- **Fonte:** https://akitaonrails.com/2008/04/02/micro-tutorial-de-git/
- **Data:** 02/04/2008 · **Tipo:** tutorial
- **Situação em 2026:** Datado · o fluxo (branch local, stash, rebase do principal, merge de volta, reset) segue igual; alguns comandos ganharam alternativas (`git switch`, `git restore`), o branch padrão costuma ser `main` e `git://` do GitHub foi desligado (use HTTPS ou SSH).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Fluxo básico de Git: clone, crie um branch de trabalho, use branches curtos para correções urgentes, "do principal para o meu branch, rebase; do meu branch para o principal, merge", e use stash e reset sem medo.

## Quando a LLM deve consultar este cartão
- Explicar ao PM ou executar um fluxo de branches.
- Corrigir um bug urgente sem levar junto trabalho inacabado.
- Resolver conflitos de merge/rebase.
- Desfazer mudanças locais.

## Regras práticas
1. Nunca trabalhe direto no branch principal; crie um branch de trabalho (`git checkout -b working`). [A]
2. Bug urgente em produção: volte ao principal, crie um branch de correção a partir dele, corrija, faça merge no principal e apague o branch de correção. [A]
3. Para trazer novidades do principal para o seu branch, use rebase; para levar seu trabalho ao principal, use merge. Resolvendo conflitos no rebase, o merge final sai limpo. [A] Não faça rebase de branch já compartilhado com outras pessoas (reescreve histórico). [C]
4. No meio de uma mudança sem commit e precisa trocar de contexto? `git stash`, depois `git stash apply` (ou `pop`). [A]
5. Antes de `git add .`, rode `git status`: evita incluir logs e lixo. [A] Use `.gitignore`. [C]
6. `git reset --hard` desfaz tudo até o último commit; `HEAD^1` volta um commit. Cuidado: apaga trabalho não salvo. [A]
7. Conflito é normal quando duas pessoas mudam a mesma linha: edite, remova os marcadores `<<<<<<<`/`>>>>>>>`, `git add` e `git rebase --continue`. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| GitHub é quase uma rede social de programadores | Fork e contribuição triviais | 2008 (beta, por convite) | Sim |
| No Windows, prefira Git via Cygwin | Para ter git-svn | 2008 | Não; hoje Git for Windows ou WSL [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Git | Controle de versão | Sempre | — | Todos | Atual |
| GitHub | Hospedar repositórios, colaborar | Padrão de mercado | — | Web | Atual |
| Merb | Framework Ruby (exemplo) | — | — | Ruby | Extinto (fundido ao Rails 3) [C] |
| Cygwin | Ambiente Unix no Windows | — | Hoje WSL [C] | Windows | Datado |

## Receitas e comandos
```bash
git clone https://github.com/USUARIO/PROJETO.git   # original usava git://, desligado
git checkout -b working          # hoje também: git switch -c working
git status
git add arquivo.txt              # git add -i = modo interativo
git commit -a -m "mensagem"
git checkout master && git checkout -b meufix
git checkout master && git merge meufix && git branch -d meufix
git stash ; git rebase master ; git stash apply ; git stash clear
git pull ; git push
git branch -m working meu_merb   # renomear branch
git branch -D meu_merb           # apagar à força
git reset --hard HEAD^1          # original mostra "—hard" (travessão): o certo é dois hífens
```

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar como trabalhar em várias coisas ao mesmo tempo, ele mostraria branches locais baratos. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o fluxo básico.
- **Concordo em parte:** rebase constante é preferência; muitos times usam merge ou "squash merge" via pull request no GitHub. Para o PM, o essencial é: branch curto + pull request + revisão. [C]

## Correções
| No original | Correto |
|---|---|
| `—hard`, `—continue` (travessão) | `--hard`, `--continue` |
| `git reset -hard HEAD^1` | `git reset --hard HEAD^1` |
| `git://github.com/...` | `https://github.com/...` (protocolo git:// desligado no GitHub em 2022) [C] |

## Termos explicados para o PM
- **Clone:** cópia completa do repositório, com todo o histórico.
- **Rebase:** reaplicar seus commits em cima da versão mais nova do principal, como reescrever suas notas a partir da última edição do livro.
- **Stash:** gaveta temporária para mudanças ainda não salvas.
- **Pull/Push:** baixar / enviar mudanças do servidor.

## Ligações
- GIT: Muito Promissor — https://akitaonrails.com/2007/09/22/git-muito-promissor/
- Dicas de Git — https://akitaonrails.com/2009/07/05/dicas-de-git/
- [Screencast] Começando com Git — https://akitaonrails.com/2010/08/17/screencast-comecando-com-git/
