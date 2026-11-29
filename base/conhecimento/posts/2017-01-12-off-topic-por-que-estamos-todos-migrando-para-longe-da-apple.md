# Off-Topic: Por que Estamos Todos Migrando para Longe da Apple?

- **Fonte:** https://akitaonrails.com/2017/01/12/off-topic-por-que-estamos-todos-migrando-para-longe-da-apple/
- **Data:** 12/01/2017 · **Tipo:** ensaio (história da indústria)
- **Situação em 2026:** Histórico · retrato de 2017: Apple "parada em 2010", Windows 10 e Linux alcançando. Envelheceu em parte: Apple Silicon (2020) recolocou o Mac na frente em eficiência; a tese "trocar de SO ficou fácil porque o software foi para a web/nuvem" continua válida.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Como quase tudo virou web e nuvem (Linux nos servidores, Chrome em qualquer SO), trocar de sistema operacional ficou fácil; e a Apple pós-Jobs estagnou enquanto Windows 10 e Linux amadureciam.

## Quando a LLM deve consultar este cartão
- Explicar ao PM por que a escolha de sistema operacional pesa menos hoje.
- Contexto histórico de Apple, Microsoft, Linux (X11 → Wayland), Flash → HTML5, LLVM.
- Avaliar dependência de plataforma (Xcode, Visual Studio).

## Regras práticas
1. Antes de escolher sistema operacional, liste os apps de que depende: se são web ou multiplataforma, a troca é barata. [A base · D regra]
2. Ferramenta exclusiva de plataforma (Xcode para iOS, Visual Studio para Windows) prende o desenvolvedor àquele SO. [A]
3. Linux domina a nuvem; servidores e deploys são Linux. [A]
4. Não confunda novidade com avanço: muitas linguagens "novas" combinam recursos dos anos 70-80. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| A Apple está presa em 2010 | Decisões ruins pós-Jobs | 2017 | Datado: Apple Silicon (M1, 2020) mudou o jogo [C] |
| Windows 10 Anniversary é finalmente competente | WSL, Nadella | 2017 | Sim |
| Distros Linux grandes já exigem pouco ajuste | Canonical empurrou | 2017 | Sim |
| LLVM é o legado multiplataforma da Apple | Base de Rust, Crystal, Swift | 2017 | Sim |
| Redes sociais e wearables aumentaram ansiedade, dados inúteis | — | 2017 | Opinião |
| Linguagens pararam de evoluir nos anos 90 | Amálgamas | 2017 | Exagero; Rust trouxe ownership ao mainstream [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| X11 / Wayland | Servidor gráfico Linux | Wayland | X11 em distros novas | Linux | Wayland padrão em GNOME/KDE [C] |
| Quartz | Gráficos do macOS | — | — | macOS | Atual |
| LLVM | Infraestrutura de compiladores | Base de linguagens novas | — | Todos | Atual |
| Atom | Editor web multiplataforma | 2017 | — | — | Descontinuado em 2022 [C] |
| Flash | — | — | — | — | Morto (2020) |

## Como o Akita decidiria (heurísticas)
- Se o PM se preocupa em "ficar preso" a um SO, ele mostraria que web/nuvem tornam a escolha reversível, exceto com Xcode/Visual Studio. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** web/nuvem diluíram o peso do SO; Linux domina servidores.
- **Discordo / alternativa:** "Apple irrelevante" não se confirmou; em 2026 MacBooks Apple Silicon são escolha forte para dev, por bateria e desempenho. [C]

## Termos explicados para o PM
- **LLVM:** "fábrica" de compiladores usada por várias linguagens para gerar programas rápidos.
- **X11/Wayland:** camadas que desenham janelas no Linux.

## Ligações
- Situação Brasil: No Macs for the Rest of Us · https://akitaonrails.com/2015/11/10/situacao-brasil-no-macs-for-the-rest-of-us/
- Do MacBook Pro para o Dell XPS: Arch Linux para Usuários Criativos · https://akitaonrails.com/2017/01/31/do-macbook-pro-para-o-dell-xps-arch-linux-para-usuarios-criativos/
- Da Microsoft para a Apple e de Volta · https://akitaonrails.com/2017/11/21/da-microsoft-para-a-apple-e-de-volta/
