# Jogar Pedra em Gato Morto: por que Subversion não presta

- **Fonte:** https://akitaonrails.com/2007/09/22/jogar-pedra-em-gato-morto-por-que-subversion-no-presta/
- **Data:** 22/09/2007 · **Tipo:** ensaio
- **Situação em 2026:** Histórico · a conclusão ("use um controle de versão distribuído, tente Git") virou consenso; a comparação com CVS/SVN/Darcs é registro de época.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Subversion e CVS tornam merge e branches dolorosos; se for escolher controle de versão, escolha um distribuído, e o Git parece o melhor.

## Quando a LLM deve consultar este cartão
- Escolher ferramenta de controle de versão.
- Avaliar uma ferramenta pela facilidade de suporte (linguagem em que é escrita, comunidade).
- Preparar uma apresentação.

## Regras práticas
1. Escolha controle de versão distribuído. [A]
2. Faça commits pequenos e frequentes; com branches baratos, isso não atrapalha os colegas. [A]
3. Ao escolher ferramenta, considere se você terá suporte: uma ferramenta escrita numa linguagem que ninguém do time conhece é mais difícil de manter. [A]
4. Branch só vale se o merge for bom; branch rápido com merge ruim não ajuda. [A]
5. Em palestras, não leia os próprios slides. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| CVS nasceu torto | Branches e tags ruins, corrupção | 2007 | Sim, obsoleto |
| Subversion cumpriu seu papel, mas passou da hora | Merge doloroso | 2007 | Sim |
| Todo bom projeto precisa de líder carismático (Linus) | Liderança vende o produto | 2007 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Git | VCS distribuído | Sempre | — | Todos | Atual, padrão |
| Subversion (SVN) | VCS centralizado | Legado | Projeto novo | Todos | Obsoleto para novos projetos |
| CVS | VCS antigo | Nunca | Sempre | — | Obsoleto |
| Mercurial, Bazaar, Darcs | VCS distribuídos | — | — | — | Mercurial nicho; Bazaar morto [C] |
| Perforce | VCS comercial | Games com arquivos binários grandes [C] | — | — | Nicho |
| ClearCase, BitKeeper | Comerciais | — | — | — | Obsoletos |
| Capistrano | Deploy de Rails | — | Hoje Kamal ou PaaS [C] | Ruby | Datado |

## Como o Akita decidiria (heurísticas)
- Se o projeto ainda usa SVN, ele migraria para Git, começando pelo git-svn. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a recomendação final.
- **Concordo em parte:** "Windows não me interessa" — hoje Git roda nativo no Windows, com interfaces gráficas boas. [C]

## Termos explicados para o PM
- **Distribuído:** cada desenvolvedor tem o histórico completo no próprio computador; trabalha offline.
- **Conflito de merge:** quando duas pessoas mudam a mesma linha e a ferramenta pede para alguém decidir.

## Ligações
- GIT: Muito Promissor — https://akitaonrails.com/2007/09/22/git-muito-promissor/
- Finalmente! Rails mudando de SVN para Git!! — https://akitaonrails.com/2008/04/02/finalmente-rails-mudando-de-svn-para-git/
