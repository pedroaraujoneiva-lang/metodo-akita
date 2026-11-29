# Frank GO: brincando de GO com IA
- **Fonte:** https://akitaonrails.com/2026/07/06/frank-go-brincando-de-go-com-ia/ · **Data:** 06/07/2026 · **Situação em 2026:** Atual · projeto pessoal recente; o padrão de trabalho (pesquisa documentada, fork de base boa, créditos) segue o que ele faz com agentes.
- **O que é:** apresentação do Frank GO, fork do Sabaki (Electron) com o motor KataGo, embutindo 4.700+ tsumego, partidas históricas, 15 jogos de Hikaru no Go e overlays de território/placar para iniciantes; distribuído via AUR, Homebrew (macOS assinado e notarizado) e instalador Windows sem assinatura.
- **Ideia útil para a LLM:**
  - Para um app novo, peça ao agente para pesquisar projetos open source existentes, documente a pesquisa no repositório (`docs/research`) e faça fork da melhor base em vez de começar do zero. [A]
  - Ao embutir acervo de terceiros, documente procedência e licença de cada conjunto (`data/SOURCES.md`): "acervo dos outros se usa dando crédito". [A]
  - Mostre a informação no formato que o usuário-alvo entende: para iniciante, "12 pontos atrás e o canto morreu" em vez de winrate em %. [A]
  - App de desktop multiplataforma: ofereça pacote por sistema (AUR no Arch, cask do Homebrew no macOS, instalador e portátil no Windows), funcione offline e sem conta, e baixe componentes pesados com um clique. [A]
  - IA de jogo antiga (GNU Go) = heurísticas empilhadas; a virada veio com Monte Carlo Tree Search e depois redes neurais (AlphaGo 2016, Leela Zero, KataGo). [A]
