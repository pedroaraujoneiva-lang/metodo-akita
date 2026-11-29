# [Akitando] #71 - Usando Git Direito | Limpando seus Commits!

- **Fonte:** https://akitaonrails.com/2020/02/12/akitando-71-usando-git-direito-limpando-seus-commits/
- **Data:** 12/02/2020 · **Tipo:** transcrição Akitando #71 (tutorial + opinião)
- **Situação em 2026:** Atual · os comandos continuam válidos; só mudou a ferramenta recomendada para reescrever histórico (o próprio Git recomenda `git filter-repo`; BFG segue útil) e o nome padrão do ramo principal (`main`).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Histórico de Git é registro profissional: no seu ramo, faça commits pequenos à vontade, mas antes de juntar à principal limpe tudo (mensagens decentes, um assunto por commit, squash), nunca versione senhas nem binários grandes sem LFS, e rejeite pull requests sujos.

## Quando a LLM deve consultar este cartão
- Toda vez que a LLM for fazer commits no projeto do PM.
- Escrever mensagens de commit, separar mudanças, desfazer erros.
- Arquivos grandes (PDF de edital, vídeos, PSD) ou senhas no repositório.
- Alguém sugere monorepo "porque o Google usa".

## Regras práticas
1. Nada de mensagens como "fixing", "correção", "atualizando" no que vai para a principal; no seu ramo pode, desde que limpe antes do merge. [A]
2. Errou a mensagem do último commit? Corrija na hora: `git commit --amend`. [A]
3. Vários commits "fixing" ainda não enviados: junte com `git reset --soft HEAD~N` + novo commit, ou `git rebase -i HEAD~N` marcando `squash`. [A]
4. Um commit = uma "coisa" (funcionalidade, correção, documentação). Não use `git add .` às cegas; use `git add <arquivo>`, `git add -i` ou `git add -p` (por trecho/hunk). [A]
5. Tirar arquivo do stage: `git reset -- <arquivo>`. [A]
6. `git reset --hard` apaga sem volta aparente; ainda assim os commits ficam recuperáveis até o `gc` — ache-os pelo `git reflog`. Regra geral: prefira marcar como apagado a apagar. [A]
7. Tech lead deve rejeitar PR quebrado, sem testes, misturado ou com mensagens ruins: "depois a gente arruma" nunca acontece. [A]
8. "Código sem teste não tem lugar no repositório" (regra de um colega que ele elogia); no início reclamam, depois a cobertura vira hábito sem perder produtividade. [A]
9. Dívida técnica às vezes compensa, se você paga os juros sem reclamar. [A]
10. Binários grandes (PSD, vídeo, instaladores): use Git LFS desde o início (`git lfs track "*.psd"`). Projeto só de binários (vídeo, design): Git não é a ferramenta; use servidor de arquivos. [A]
11. JAMAIS comite senhas; apagar depois não resolve, o histórico guarda. Se aconteceu, reescreva o histórico (BFG) e troque a senha. [A + C troca de senha]
12. Monorepo é solução de empresas gigantes (Google: bilhões de linhas, dezenas de milhares de engenheiros); com 10–20 pessoas, não copie. [A]
13. Preso a SVN/Mercurial/TFS? Use Git localmente com ponte (`git svn`) e entregue commits limpos. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Repositório limpo é como casa limpa: diz quem você é | Profissionalismo | Atemporal | Sim |
| "Se o Google usa, deve ser bom" é premissa errada | Escala diferente | Atemporal | Sim |
| Linux não vai para o GitHub (Torvalds não confia a cópia mestre a terceiros; fluxo por e-mail) | Escala e fluxo próprios | 2020 | Sim [C: o kernel segue com patches por e-mail; o GitHub tem só espelho] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `git commit --amend`, `rebase -i`, `reset --soft/--hard`, `add -i/-p`, `reflog`, `gc` | Limpar e recuperar histórico | Antes de enviar (push) | Reescrever histórico já compartilhado sem combinar com o time [C] | Qualquer | Atuais |
| Git LFS | Binários grandes | PDFs/vídeos/PSD em projetos de código | Projeto só de binários | GitHub/GitLab suportam | Atual |
| BFG Repo-Cleaner | Remover arquivos/senhas do histórico | Emergência | Uso rotineiro | Java | Existe; o Git recomenda `git filter-repo` no lugar de `filter-branch` [C] |
| git-svn | Ponte com Subversion | Legado | — | Linux | Existe |

## Receitas e comandos
```
git commit --amend -m "mensagem certa"
git reset --soft HEAD~2 && git commit -m "Uma mensagem decente"
git rebase -i HEAD~2          # trocar 'pick' por 'squash'
git add -p                    # escolher trechos (s = dividir, y/n)
git diff --staged             # ver o que vai no commit
git reflog                    # achar o SHA de commits "perdidos"
git branch resgate <sha>      # recriar um ramo apontando para ele [C, ver Correções]
git lfs install && git lfs track "*.psd"
```

## Como o Akita decidiria (heurísticas)
- Se a LLM for commitar, ela deve agrupar por assunto, escrever mensagem descritiva e limpar antes de juntar à principal. [D]
- Se o PM quiser guardar PDFs de editais no repositório, ele usaria LFS ou armazenamento separado. [A/D]
- Se uma senha vazar no Git, reescreve o histórico — e (complemento) troca a senha imediatamente. [A/C]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** tudo; é o padrão de higiene de Git.
- **Complemento:** padronize mensagens (ex.: "Conventional Commits") e use `.gitignore` + scanners de segredos (gitleaks, proteção de push do GitHub) para evitar o vazamento antes. [C]
- **Cuidado:** reescrever histórico já enviado exige `push --force-with-lease` e aviso ao time. [C]

## Correções
| No original | Correto |
|---|---|
| "O comando git reset tem duas opções que eu uso mais. --hard e --reset" | `--hard` e `--soft` |
| `git reflog -b teste xxxxx` para criar ramo a partir do SHA | O `reflog` serve para **encontrar** o SHA; para criar o ramo use `git branch teste <sha>` ou `git switch -c teste <sha>` |

## Termos explicados para o PM
- **Working tree / stage / commit:** pasta de trabalho / "área de espera" do que vai no próximo commit / ponto salvo no histórico.
- **Squash:** amassar vários commits em um.
- **Rebase:** reaplicar commits sobre outro ponto, reescrevendo o histórico.
- **HEAD:** o commit atual.
- **SHA-1:** identificador único de cada commit.
- **LFS:** guarda arquivos grandes fora do histórico, deixando só um "atalho".
- **Monorepo:** todos os projetos da empresa num repositório só.

## Ligações
- Akitando #70 - Entendendo Git (2020): ver cartão `2020-02-05-akitando-70-entendendo-git-nao-e-um-tutorial.md`
- Akitando #38 - Conhecimentos Básicos (Git) (2019): https://akitaonrails.com/2019/02/06/akitando-38-conhecimentos-basicos-para-iniciantes-em-programacao-serie-comecando-aos-40/
- Akitando #64 - revisão de código (2019): https://akitaonrails.com/2019/10/16/akitando-64-comecando-na-carreira-de-ti-faculdade-niveis-de-experiencia/
