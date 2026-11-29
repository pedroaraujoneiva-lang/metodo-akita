# [Akitando] #70 - Entendendo GIT | (não é um tutorial!)

- **Fonte:** https://akitaonrails.com/2020/02/05/akitando-70-entendendo-git-nao-e-um-tutorial/ · vídeo https://www.youtube.com/watch?v=6Czd1Yetaac
- **Data:** 05/02/2020 · **Tipo:** transcrição Akitando #70
- **Situação em 2026:** Atemporal · O modelo interno do Git (objetos, hashes, DAG, merge 3-way) não mudou; só detalhes (SHA-256, branch `main`) evoluíram.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Git venceu porque tornou branch e merge baratos e seguros (merge 3-way sobre um grafo de commits com hashes), e quem entende essa estrutura usa a ferramenta muito melhor do que quem só decorou comandos.

## Quando a LLM deve consultar este cartão
- Configurar controle de versão num projeto novo do PM (sempre Git).
- Decidir onde hospedar o código (GitHub, GitLab privado, servidor SSH próprio).
- Explicar ao PM o que é commit, branch, merge, rebase, pull request.
- Resolver ou evitar conflitos de merge; decidir quando fazer rebase.
- Recuperar arquivo apagado ou versão antiga.
- Decidir política de acesso ao código dentro de uma equipe.

## Regras práticas
1. Todo projeto, mesmo pessoal e pequeno, vai para o Git desde o primeiro arquivo. Copiar arquivos "por garantia" ou trabalhar em pasta compartilhada perde trabalho. [A]
2. Para aprender uma ferramenta, comece pela documentação oficial (no Git: o livro "Pro Git", capítulo Git Internals), não por tutorial aleatório. [A]
3. Saiba o que a ferramenta grava no seu projeto. No Git, tudo de verdade fica em `.git/` na raiz; os arquivos que você vê são uma "cópia de trabalho" recriável. Nunca mexa à mão em `.git/`. [A conceito · D regra]
4. Faça merges com frequência; não deixe branch esquecido semanas. Quanto mais tempo separado, mais caro o merge. [A]
5. Rebase só em branch local seu: traga o `master`/`main` para dentro do seu branch com rebase; leve seu branch para o principal com merge. Nunca reescreva (rebase) um branch público que outros já baixaram. [A, trecho cortado do vídeo mas presente no roteiro]
6. GitHub é opcional. Git funciona sem servidor: clone de diretório, pendrive, SSH. Use isso para trabalhar offline e decidir hospedagem com calma. [A]
7. Se o código não pode ficar com terceiros (cliente, sigilo), hospede numa instância privada (o Akita usa GitLab próprio) ou num `git init --bare` em servidor SSH. [A]
8. Dentro de uma empresa, deixe todo mundo ver todo o código e colaborar por branches/pull requests. Esconder código protege código ruim e cria política interna. [A] Não vale para segredos (senhas, chaves): esses nunca entram no repositório. [C]
9. Evite ferramentas com bloqueio de arquivo (lock) para trabalho em equipe; o modelo de branch+merge escala melhor. [A]
10. Ao comparar ferramentas, olhe a operação difícil (merge), não a fácil (criar branch). O marketing do Subversion vendia a parte fácil. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Git é obrigatório para qualquer desenvolvedor | É a ferramenta mais básica do ofício; melhorou sua vida desde 2007 | 2020, série "Começando aos 40" | Sim |
| SourceSafe, ClearCase, CVS são lixo; Subversion é "menos pior" | Bloqueio de arquivo, merge sem histórico, conflitos constantes | Anos 1990 a 2008 | Sim (todos legados) |
| Git venceu Mercurial, Bazaar, Darcs por desempenho | Os outros eram em Python/Haskell e lentos; Git é em C | 2005-2010 | Em parte: Mercurial perdeu mais por ecossistema (GitHub) do que por velocidade [C] |
| Merge 3-way é muito superior ao 2-way | Com o ancestral comum dá para decidir sozinho quem mudou a linha | Atemporal | Sim |
| Prefere GitLab privado a GitHub para código de clientes | Não quer terceiros com acesso ao código | 2020 | Decisão válida; depende de sigilo e custo [D] |
| Código aberto para toda a empresa | Esconder mantém código ruim e gera politicagem | Locaweb, 2008 | Sim, com exceção de segredos [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Git | Controle de versão distribuído | Sempre | — | Linux/macOS nativo; Windows via Git for Windows ou WSL [A WSL] | Padrão absoluto |
| GitHub | Hospedagem + pull requests | Projetos abertos, equipes que aceitam nuvem de terceiros | Código sigiloso sem plano adequado | Web | Dominante (Microsoft) |
| GitLab (auto-hospedado) | Hospedagem privada | Código de clientes, controle total | Equipe sem quem administre servidor [C] | Linux servidor | Ativo |
| Subversion (SVN) | Controle centralizado | Só para manter legado | Projeto novo | Qualquer | Legado |
| CVS, SourceSafe, ClearCase, TFS | Controle centralizado antigo | Nunca em projeto novo | Sempre | — | Obsoletos (TFS virou Azure DevOps, que hoje usa Git) [C] |
| Mercurial, Bazaar, Darcs | DVCS concorrentes | — | Projeto novo | — | Nicho/abandonados [C] |
| `diff` / `patch` | Gerar e aplicar diferenças | Entender patches, enviar mudanças por e-mail | — | Unix/Linux | Atemporal |
| `tar` + gzip | Empacotar e comprimir | Distribuir arquivos | — | Unix/Linux | Atemporal (zstd ganhou espaço) [C] |
| Gitorious | Hospedagem Git open source | — | — | — | Extinto (absorvido pelo GitLab em 2015) [C] |

## Receitas e comandos
Comandos "plumbing" (encanamento) que ele mostra, seguindo o Pro Git:
```bash
git init test && cd test
echo 'test content' | git hash-object -w --stdin   # grava blob, devolve SHA-1
git cat-file -p <sha>                               # mostra conteúdo do objeto
git update-index --add --cacheinfo 100644 <sha> test.txt
git write-tree                                       # cria objeto tree
echo 'first commit' | git commit-tree <tree-sha>     # cria objeto commit
git clone ../test test2                              # clonar de um diretório local
```
Em Ruby ele reproduz o hash: `header = "blob #{content.bytesize}\0"`; `Digest::SHA1.hexdigest(header + content)`; grava `Zlib::Deflate.deflate(...)` em `.git/objects/<2 chars>/<38 chars>`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "precisamos de controle de versão?", ele diria sim, Git, sem discussão. [A]
- Se o PM quiser esconder partes do código de outros desenvolvedores da própria equipe, ele tenderia a recusar e defender código aberto internamente. [A]
- Se o projeto tiver código confidencial de cliente, ele tenderia a GitLab auto-hospedado ou servidor SSH próprio em vez de GitHub. [A]
- Se alguém pedir "um tutorial de Git", ele mandaria para a documentação oficial e para o capítulo de internals. [A]
- Se o cliente exigir uma ferramenta antiga, ele usaria uma ponte (git-svn) e trabalharia em Git localmente. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** Git como padrão; merges frequentes; ler a documentação oficial; entender objetos/DAG; código visível para a equipe.
- **Concordo em parte:** a regra de rebase. É boa, mas muitas equipes em 2026 usam "squash merge" no pull request e nem fazem rebase manual; escolha uma convenção e documente. [C]
- **Concordo em parte:** "Git ganhou por performance". Ganhou também pelo GitHub e pelo kernel do Linux como vitrine. [C]
- **Discordo / alternativa:** para o PM, GitLab auto-hospedado dá trabalho de manutenção e segurança. Um repositório privado no GitHub ou GitLab.com costuma ser a escolha mais simples; auto-hospedar só com motivo forte. Ganha: menos operação. Perde: código num terceiro. [C]

## Correções
| No original | Correto |
|---|---|
| Linus desenvolveu o Git "por volta de 2015" | 2005 |
| "servidor CSV" | CVS |
| SCSS (Source Code Control System) | SCCS |
| Header "blog" no exemplo Ruby | "blob" |
| Commit é "o patch das modificações" e o SHA-1 é "o hash do patch" | Git guarda fotos completas (snapshots): cada arquivo vira um blob inteiro; o commit aponta para uma tree. Deltas só aparecem na compressão dos packfiles. O SHA-1 é do objeto (cabeçalho + conteúdo) |
| LCS: pior caso 2^m, melhor caso m×n | O algoritmo de programação dinâmica é O(m×n); 2^m é a busca ingênua |
| Separar 2 caracteres do hash dá ~64 mil subdiretórios | 2 caracteres hexa = 256 subdiretórios |
| Git usa SHA-1 | Usava; desde o Git 2.29 há suporte a SHA-256, e a migração do padrão está em andamento (conferir versão atual) [C] |
| Branch padrão `master` | GitHub e Git novos usam `main` por padrão desde 2020-2021 [C] |

## Termos explicados para o PM
- **Commit:** uma "foto" salva do projeto com autor, data e mensagem; dá para voltar a ela.
- **Branch (ramo):** uma linha de trabalho paralela; como fazer um rascunho sem mexer no documento oficial.
- **Merge (mesclar):** juntar o trabalho de dois ramos.
- **Merge 3-way:** compara as duas versões com a versão original de onde ambas saíram; assim sabe quem mudou o quê.
- **Conflito:** quando duas pessoas mudaram a mesma linha e o Git não sabe qual vale.
- **Rebase:** reaplicar seus commits por cima da versão mais nova do ramo principal, deixando o histórico em linha reta.
- **Hash (SHA-1):** impressão digital de um conteúdo; muda tudo se mudar um bit.
- **DAG:** grafo direcionado sem ciclos; aqui, a corrente de commits onde cada um aponta para o anterior.
- **Pull request:** pedido para incorporar um ramo ao principal, com revisão.
- **Remote/origin:** o endereço de outra cópia do repositório (GitHub, servidor, pasta).

## Ligações
- Akitando #80 (computação, binário, hexadecimal): https://akitaonrails.com/2020/06/04/akitando-80-o-guia-hardcore-de-introducao-a-computacao/
- Akitando #91 (binário vs texto; por que `cat` num objeto Git mostra lixo): https://akitaonrails.com/2021/01/20/akitando-91-qual-a-real-diferenca-entre-arquivos-binario-e-texto/
- Akitando #116 (compressão: deflate, Huffman, LZ): https://akitaonrails.com/2022/03/23/akitando-116-de-5-tera-a-25-giga-compressao-de-dados-e-multimidia/
- Akitando #95 (árvores; Git como árvore/grafo): https://akitaonrails.com/2021/04/06/akitando-95-arvores-o-comeco-de-tudo/
