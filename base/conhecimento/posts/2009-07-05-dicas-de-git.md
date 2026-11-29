# Dicas de Git

- **Fonte:** https://akitaonrails.com/2009/07/05/dicas-de-git/
- **Data:** 05/07/2009 · **Tipo:** tutorial
- **Situação em 2026:** Atual · os comandos e regras (index/staging, reset --soft, revert para o que já foi publicado, reflog para recuperar, blame, --amend) seguem válidos; `git restore`/`git switch` são alternativas novas; prefira `--force-with-lease` a `--force`.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Desfaça com segurança: `checkout`/`restore` para um arquivo, `reset --soft` para commit local, `revert` para commit já publicado, `reflog` para recuperar o que "sumiu"; e nunca reescreva histórico remoto sem combinar com o time.

## Quando a LLM deve consultar este cartão
- Desfazer mudanças ou commits.
- Recuperar trabalho "perdido".
- Escolher o que entra num commit (staging).
- Descobrir quem mexeu numa linha.

## Regras práticas
1. Leia o `git status`: "changed but not updated" (modificado), "untracked" (novo), "changes to be committed" (no index). Só o que está no index entra no commit. [A]
2. Evite `git commit -a` se não souber exatamente o que ele faz; adicione arquivos conscientemente. [A]
3. Commits já enviados ao remoto (ou recebidos de lá) nunca devem ser modificados; para desfazer, use `git revert`, que cria um commit inverso. [A]
4. Para desfazer um commit local mantendo as mudanças: `git reset --soft HEAD~1`. [A]
5. Errou e apagou um commit? Use `git reflog` imediatamente e traga de volta. Faça commits frequentes: o que nunca foi commitado não se recupera. [A]
6. Reescrever o remoto (`push --force`) só em repositório controlado, avisando o time (`git pull --rebase`), após testar e com backup. [A] Prefira `--force-with-lease`. [C]
7. Antes de refatorar um trecho sem comentário, use `git blame` para achar quem mexeu e perguntar. [A]
8. Aprenda com `git help <comando>`. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Reescrever histórico não é problema; fazer sem saber, é | — | 2009 | Sim |
| Livro recomendado: Pro Git | — | 2009 | Sim, gratuito em git-scm.com [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Git | Controle de versão | Sempre | — | Todos | Atual |
| GitReady | Dicas de Git | — | — | Web | Extinto [C] |
| Pro Git (Scott Chacon) | Livro de referência | Aprender a fundo | — | Web/livro | Atual |
| `./script/generate scaffold` | Gerador do Rails 2 | — | Hoje `bin/rails generate` [C] | Rails | Obsoleto |

## Receitas e comandos
```bash
git checkout Rakefile            # hoje também: git restore Rakefile
git reset --hard                 # descarta todas as mudanças rastreadas
git clean -d -f                  # apaga arquivos novos não rastreados
git add -i                       # adicionar interativo
git reset --soft HEAD~1          # desfaz último commit local, mantém mudanças
git revert --no-edit <sha>       # desfaz commit publicado criando novo commit
git push --force-with-lease      # original: --force
git pull --rebase
git reflog && git merge <sha>    # recuperar commit "apagado" (ou git reset --hard <sha>)
git checkout -b novo_branch <sha># branch a partir de commit antigo
git blame arquivo.rb
git commit --amend               # corrigir última mensagem
```

## Como o Akita decidiria (heurísticas)
- Se a LLM precisar desfazer algo já enviado ao GitHub, usar `revert`, nunca `reset` + `push --force` sem autorização do PM. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** todas as regras.

## Correções
| No original | Correto |
|---|---|
| `git commit m`, `git clean d -f`, `git checkout b` | `-m`, `-d`, `-b` (hífen perdido na formatação) |
| `-hard`, `-soft`, `-no-edit`, `-force`, `-rebase`, `-amend`, `-help` | `--hard`, `--soft`, `--no-edit`, `--force`, `--rebase`, `--amend`, `--help` |
| "Essa é a forma correta de reverter modificações que já estão no repositório local" | Quis dizer repositório **remoto** (o parágrafo trata de commits já publicados) [D] |

## Termos explicados para o PM
- **Index/staging:** "área de embalagem": o que você separou para o próximo commit.
- **Revert:** desfazer criando um novo registro, sem apagar o histórico.
- **Reflog:** diário de tudo que o HEAD fez; permite achar commits "perdidos".
- **Blame:** mostra quem escreveu cada linha e quando.

## Ligações
- Micro Tutorial de Git — https://akitaonrails.com/2008/04/02/micro-tutorial-de-git/
- [Screencast] Começando com Git — https://akitaonrails.com/2010/08/17/screencast-comecando-com-git/
