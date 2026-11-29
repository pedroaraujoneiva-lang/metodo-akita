# [Akitando] #38 - Conhecimentos Básicos para Iniciantes em Programação | Série "Começando aos 40"

- **Fonte:** https://akitaonrails.com/2019/02/06/akitando-38-conhecimentos-basicos-para-iniciantes-em-programacao-serie-comecando-aos-40/
- **Data:** 06/02/2019 · **Tipo:** transcrição Akitando #38
- **Situação em 2026:** Atemporal · Git, terminal e sistema operacional continuam a base; o "roadmap" citado virou o site roadmap.sh e segue atualizado.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Antes de framework, domine as ferramentas: Git (uma dúzia de comandos primeiro), terminal e um sistema Linux que você mesmo instalou; aprenda os 20% que resolvem 80%, pratique em projetos reais do GitHub e aprenda a pesquisar erros sozinho.

## Quando a LLM deve consultar este cartão
- Um iniciante pergunta por onde começar ou como estudar.
- Ensinar Git ao PM.
- O PM encontra um erro e pede ajuda (ensinar a pesquisar a mensagem).
- Configurar várias versões de uma linguagem na mesma máquina.

## Regras práticas
1. Use um roadmap (roadmap.sh) como checklist e não tente aprender tudo: 3 a 5 anos de estudo constante para cobrir o básico. [A]
2. De cada assunto, aprenda primeiro os 20% que resolvem 80%. [A]
3. Git primeiro: `git init`, `add`, `commit`, `push`, `pull`; depois, um comando por vez (branch, merge x rebase, squash, cherry-pick, bisect, reflog, reset). Uma semana de tutoriais básicos e muita prática com erro proposital. [A]
4. Tutorial sempre funciona porque é laboratório; a vida real é código alheio, quebrado. Treine clonando projetos do GitHub (ex.: "clone instagram javascript") e fazendo-os rodar. [A]
5. Quase todo erro já aconteceu com alguém: copie a mensagem de erro e pesquise (issues do GitHub, Stack Overflow, Reddit) antes de pedir ajuda. [A]
6. Aprenda Linux e terminal cedo: seu projeto vai rodar num servidor Linux. Use VM (VirtualBox) se estiver no Windows. [A]
7. Para aprender de verdade, instale um sistema "na mão" (Arch Linux com a ArchWiki) em vez de clicar "próximo" no Ubuntu. [A]
8. Não reinicie a máquina por superstição: entenda o que precisa ser reiniciado (um serviço/daemon). [A]
9. Entenda permissões (root x usuário, `sudo`) e a variável PATH; saiba onde ficam os executáveis da linguagem. [A]
10. Use gerenciador de versões (asdf) para ter várias versões da mesma linguagem em projetos diferentes. [A]
11. A máquina serve a você: sem entender o sistema, você programa no chute e não evolui. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Git é o padrão; 99% do mundo usa | O melhor open source está no GitHub | 2019 | Sim |
| Comece pelo Arch, não pelo Ubuntu | Força a aprender cada componente | 2019 | Discutível para iniciante (ver crítica) |
| Curso de 6 meses não forma ninguém | Carreira exige estudo constante | Atemporal | Sim |
| Trabalhar em equipe é essencial no começo | Em 1–2 anos ninguém faz projeto inteiro sozinho | 2019 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Git / GitHub | Versionar código e colaborar | Sempre | — | Qualquer | Padrão |
| CVS, SVN, ClearCase, SourceSafe, Mercurial, Bazaar | Antecessores | — | Novos projetos | — | Obsoletos/nicho |
| VirtualBox / VMware / Parallels | VM Linux | Aprender Linux no Windows/Mac | — | Qualquer | Atuais; no Windows, WSL2 é mais simples [C] |
| Arch Linux + ArchWiki | Aprender Linux a fundo | Quem quer entender | Quem precisa de produtividade imediata [C] | Linux | Atual |
| asdf | Várias versões de linguagens | Sempre | — | Linux/macOS | Atual (alternativa `mise`) [C] |
| Developer Roadmap | Checklist de estudo | Planejar estudo | — | Web | Hoje roadmap.sh [C] |

## Receitas e comandos
- Os básicos: `git init`, `git add`, `git commit`, `git push`, `git pull`. [A]
- Exemplo de pesquisa: colar a mensagem de erro exata no buscador. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "me ensina a programar", ele começaria por Git, terminal e Linux, com prática em projetos reais, não por um framework. [A]
- Se o PM trouxer um erro, ele pediria a mensagem exata e mostraria como pesquisá-la, em vez de só dar a resposta. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** Git cedo, terminal, Linux, aprender a ler e pesquisar erros, 20/80.
- **Concordo em parte:** Arch como primeiro Linux. Para quem estuda à noite e trabalha, Ubuntu/Fedora ou WSL2 e depois Arch numa VM como exercício pode ser melhor custo-benefício. [C]
- **Complemento 2026:** hoje muitos perguntam o erro à LLM; a regra do Akita continua: leia a mensagem, entenda a causa, não seja "proxy" (nem da LLM). [C]

## Correções
| No original | Correto |
|---|---|
| "DAG que é um Direct Acyclic Graph" | Directed Acyclic Graph |
| Virtualenv como gerenciador de versões do Python | O virtualenv isola **pacotes**; quem gerencia várias versões do Python é o pyenv (ou asdf/mise) |
| "Microsoft Team Services" | Visual Studio Team Services / TFS, hoje Azure DevOps |

## Termos explicados para o PM
- **Commit:** um "pacote" de alterações com descrição, como um ponto salvo no jogo.
- **Push / pull:** enviar seus commits para o repositório central / trazer os dos outros.
- **Branch:** linha paralela de trabalho.
- **Terminal / linha de comando:** onde você digita comandos ao sistema.
- **Daemon:** programa que roda em segundo plano (ex.: banco de dados).
- **PATH:** lista de pastas onde o sistema procura os programas que você digita.
- **root / sudo:** administrador / pedir poderes de administrador temporariamente.

## Ligações
- Akitando #40 e #41 - Entendendo Back-End para Iniciantes (2019): https://akitaonrails.com/2019/02/20/akitando-40-entendendo-back-end-para-iniciantes-em-programacao-parte-1-serie-comecando-aos-40/
- Akitando #71 - Usando Git Direito (2020): https://akitaonrails.com/2020/02/12/akitando-71-usando-git-direito-limpando-seus-commits/
- Akitando #76 - Aprendendo a Aprender (2020): https://akitaonrails.com/2020/04/01/akitando-76-guia-definitivo-de-aprendendo-a-aprender-a-maior-bronca-da-sua-vida-rated-r/
