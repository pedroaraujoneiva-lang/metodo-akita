# Partidas, Rankings, A Rede Social, League of Legends e Ruby?

- **Fonte:** https://akitaonrails.com/2016/11/01/partidas-rankings-rede-social-league-of-legends-ruby/
- **Data:** 01/11/2016 · **Tipo:** tutorial + demonstração
- **Situação em 2026:** Atemporal · o sistema Elo (1960) e seus sucessores (Glicko, TrueSkill) continuam sendo a base de rankings competitivos; a demo em Ruby segue válida como ilustração.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para ranquear competidores que se enfrentam, "vitórias − derrotas" gera resultados injustos; o Elo calcula a probabilidade de cada um vencer e ajusta os pontos conforme a surpresa do resultado (vencer o forte rende muito, perder para o fraco custa muito). A matemática existe há décadas: falta ciência na computação.

## Quando a LLM deve consultar este cartão
- O PM quer ranking de jogadores, times, vendedores em competição, comparações "A vs B" (votação entre pares).
- Sistemas de matchmaking (juntar oponentes de nível parecido).
- Gamificação com placares.
- Qualquer ranking em que a força do adversário importa.

## Regras práticas
1. Não ranqueie competidores por vitórias − derrotas nem por % de vitórias: ignora a força dos adversários. [A]
2. Use Elo (ou sucessor): pontos trocados dependem da probabilidade esperada; resultado esperado move pouco, zebra move muito. [A]
3. Para comparações entre pares (escolher entre duas fotos/produtos), Elo também serve (foi o caso do "Facemash" no filme A Rede Social). [A]
4. Ajustes como o fator K (mais movimento para novatos) tornam o sistema mais competitivo. [A]
5. Para jogos em equipe ou com incerteza sobre o nível do jogador, considere evoluções: TrueSkill (Microsoft/Xbox) ou Glicko-2. [A menção TrueSkill · C Glicko]
6. Antes de inventar fórmula, procure a matemática estabelecida; "a matemática não é nova". [A]
7. Crie uma demonstração reproduzível com dados simulados para mostrar ao cliente por que o método ingênuo falha. [A, ele fez elo_demo] [D regra]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| O filme A Rede Social só ensina cinema… exceto a cena do algoritmo de xadrez | A fórmula na janela é o Elo | 2016 | — |
| Todo leaderboard online e torneio profissional usa esse tipo de algoritmo | Competitividade | 2016 | Sim (variações) |
| Devs brigam por linguagem e ignoram a matemática | Entregam resultados errados | 2016 | Sim |
| "Deveríamos merecer o título de Cientistas da Computação" | Falta ciência | 2016 | Sim (tema recorrente) |
| Evite "ELO Boost" pago no LoL | Contra as regras da Riot | 2016 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| gem `elo` (iain/elo) | Calcular Elo em Ruby | Rankings 1×1 | Times / incerteza alta | Ruby | Precisa conferir manutenção [C] |
| elo_demo (Akita) | Demonstração | Didático | — | Ruby | Repositório público |
| TrueSkill | Ranking bayesiano para times | Jogos multiplayer | Casos simples (Elo basta) | Microsoft (patente/licença; há implementações abertas) [C] | Atual (TrueSkill 2) [C] |

## Receitas e comandos
```ruby
kong   = Elo::Player.new
bowser = Elo::Player.new(rating: 1500)
kong.wins_from(bowser)
kong.loses_from(bowser)
kong.versus(bowser, result: 0)   # bowser vence
kong.rating
```
Fórmula do Elo [C]: esperado E = 1 / (1 + 10^((Rb − Ra)/400)); novo Ra = Ra + K × (resultado − E).

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "ranking dos vendedores que disputam clientes" ou "placar de jogadores", ele usaria Elo em vez de contagem. [D]
- Se o PM pedir "votação entre duas opções para descobrir a preferida", ele usaria Elo nas comparações par a par. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** Elo > contagem; procurar a matemática pronta.
- **Concordo em parte:** Elo depende da ordem das partidas (as mais recentes pesam mais); com partidas aleatórias, o ranking final tem ruído. Para ranking estável a partir de um histórico, modelos como Bradley-Terry ajustam todas as partidas de uma vez. [C]
- **Discordo / alternativa:** a explicação do post para o Kong cair no Elo ("perdeu pra caramba") lê errado a tabela; ver Correções. [C]

## Correções
| No original | Correto |
|---|---|
| "Kong venceu mais partidas (217), perdeu pra caramba (117)" | 217 são jogos; Kong tem 117 vitórias e 100 derrotas [C] |
| "Zelda (160 vitórias) perdeu muito menos (81)" | 160 jogos, 81 vitórias, 79 derrotas [C] |
| A posição no Elo seria explicada por "perder menos" | No Elo, a posição depende de contra quem se ganhou/perdeu e da ordem das partidas, não do total de derrotas [C] |
| "matemática conhecida desde o final dos anos 40" | O sistema de Harkness é de 1950 e o de Elo, de 1960 (adotado pela FIDE em 1970); a base estatística é mais antiga [C] |

## Termos explicados para o PM
- **Elo:** sistema de pontos do xadrez em que cada jogo transfere pontos conforme a chance prevista de vitória.
- **Fator K:** quanto um jogo pode mexer na pontuação; maior para novatos.
- **Matchmaking:** juntar oponentes de nível parecido.
- **TrueSkill/Glicko:** versões que também medem a incerteza sobre o nível do jogador.

## Ligações
- Implementação em Ruby on Rails de um sistema de Ranking/Popularidade (do jeito certo): https://akitaonrails.com/2016/10/31/implementacao-ruby-on-rails-sistema-ranking-popularidade-correto/
- [Off-Topic] Carreira em Programação - Codificar não é Programar: https://akitaonrails.com/2014/05/02/off-topic-carreira-em-programacao-codificar-nao-e-programar/
