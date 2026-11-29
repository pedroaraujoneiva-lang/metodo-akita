# GIT: Muito Promissor

- **Fonte:** https://akitaonrails.com/2007/09/22/git-muito-promissor/
- **Data:** 22/09/2007 · **Tipo:** tutorial (primeiras impressões)
- **Situação em 2026:** Histórico · Git venceu e virou padrão; os comandos `git-svn` com hífen e `-track` mudaram (hoje `git svn`, `--track`, `git switch`).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Primeiro teste do Git como repositório local sobre um Subversion central (git-svn): commits e branches locais, rápidos, e rastreio de conteúdo que entende renomeações.

## Quando a LLM deve consultar este cartão
- Migrar um repositório Subversion para Git sem "big bang".
- Explicar ao PM por que branches baratos mudam o jeito de trabalhar.

## Regras práticas
1. Migre ferramentas sem "big bang": comece usando a nova localmente, sobre a infraestrutura antiga, e só depois troque o servidor. [A]
2. Faça branches à vontade; no Git são baratos e rotineiros. [A]
3. Um bom recurso deveria ser "à prova de novatos"; se exige planejamento demais para usar, ele é mal feito. [A]
4. Ao importar histórico grande de SVN, puxe a partir de uma revisão recente se o histórico antigo não importar; importar tudo pode levar horas. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Git rastreia conteúdo, não arquivos | Detecta renomeações e trechos copiados | 2007 | Sim (detecção heurística) [C] |
| Windows não interessa | Usa só shell em Mac/Linux | 2007 | Git hoje roda bem no Windows [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Git | Controle de versão distribuído | Sempre | — | Linux, macOS, Windows | Atual, padrão |
| git-svn (`git svn`) | Usar Git sobre servidor SVN | Migração gradual | Projeto novo | Qualquer | Nicho |
| MacPorts | Instalar pacotes no Mac | — | Hoje Homebrew é o mais comum [C] | macOS | Datado |
| SVK | Extensão distribuída de SVN | — | Sempre | — | Obsoleto |

## Receitas e comandos
Versão de 2007 (hoje sem hífen: `git svn ...`):
```bash
git svn init --username USUARIO URL_DO_SVN/trunk
git svn fetch -rXXX        # a partir da revisão XXX
git checkout --track -b trabalho git-svn
git commit -a -m "mensagem"   # local
git svn dcommit               # envia commits ao SVN
git svn fetch && git svn rebase  # equivalente a "svn up"
git merge --squash trabalho
```
Observação: no original, o `-rXXX` do `fetch` sumiu na formatação, e opções longas aparecem com um traço só (`-track`, `-squash`). [C]

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar qual controle de versão usar, ele diria Git, sem discussão (em 2007 já apontava; hoje é óbvio). [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** migração gradual e Git.
- **Concordo em parte:** "faça um branch por arquivo se quiser" — branches longos geram conflitos; hoje se prefere branches curtos e integração frequente (trunk-based). [C]

## Correções
| No original | Correto |
|---|---|
| `git-svn fetch` (sem revisão) | `git svn fetch -rXXX` |
| `-track`, `-squash`, `-username` | `--track`, `--squash`, `--username` |

## Termos explicados para o PM
- **Controle de versão:** histórico de todas as mudanças do código, como o "histórico de versões" do Google Docs.
- **Branch:** linha paralela de trabalho; **merge:** juntar de volta.
- **Commit:** um "salvar" com descrição no histórico.

## Ligações
- Jogar Pedra em Gato Morto: por que Subversion não presta — https://akitaonrails.com/2007/09/22/jogar-pedra-em-gato-morto-por-que-subversion-no-presta/
- Micro Tutorial de Git — https://akitaonrails.com/2008/04/02/micro-tutorial-de-git/
