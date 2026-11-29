# [Off-Topic] Net Negative Producing Programmer

- **Fonte:** https://akitaonrails.com/2009/03/30/off-topic-net-negative-producing-programmer/
- **Data:** 30/03/2009 · **Tipo:** ensaio (com atualizações de 2009 e notas de 2012)
- **Situação em 2026:** Atemporal · o conceito (um programador ruim tem produtividade negativa; o "cowboy" que resolve os problemas que ele mesmo cria é ponto único de falha) segue válido. O tom ("demita") é provocação, e o próprio autor relativiza.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Um programador ruim não é só mais lento: gera dívida e faz a equipe andar para trás; desconfie do "cowboy" que apaga incêndios todo dia, porque ele costuma ter causado o incêndio.

## Quando a LLM deve consultar este cartão
- O PM avalia a qualidade de um fornecedor, freelancer ou desenvolvedor.
- Sistema que só uma pessoa entende ou código que só existe na máquina de alguém.
- Correções "mágicas" diárias em produção.
- Contratar desenvolvedores.
- A LLM recebe uma ordem do PM que ela sabe que vai causar dano (dizer não).

## Regras práticas
1. Remover alguém tecnicamente ruim pode render mais que adicionar alguém bom. [A, via Schulmeyer]
2. Desconfie de resultados mágicos: problema todo dia corrigido em uma hora, todo dia, é sinal de gambiarra. [A]
3. Pessoa que "só ela sabe como o sistema funciona" é ponto único de falha; resolva espalhando o conhecimento (e, para ele, demitindo). [A]
4. Código-fonte que só existe na máquina de alguém é sinal vermelho: exija repositório. [A]
5. Sinais de alerta: recusa a pair programming, a propriedade coletiva do código, a testes; usar tecnologia sem saber explicar por quê. [A]
6. Para reconhecer um programador ruim é preciso um bom programador; tenha líderes técnicos sêniores. [A]
7. Contrate com muito cuidado: código revisado por vários sêniores, comunicação, experiência real; desconfie de quem mostra certificados primeiro; procure em comunidades open source. [A]
8. Se a equipe inteira é ruim, dissolva e recomece; não caia no custo perdido. [A]
9. Não confunda com juniores: os que querem aprender e aceitam feedback merecem investimento. [A]
10. Diga "não" a um chefe que leva o time ao precipício, de frente, sem fofoca; use o modelo PACE da aviação (sondar, alertar, desafiar, emergência). [A]
11. Um bom programador pode ser até 10 vezes mais produtivo (Brooks). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Separe "codificadores" (batem cartão) de "desenvolvedores" (artistas, estudam sempre) | Pintor de parede vs Da Vinci | 2009 | Opinião recorrente; o "sem limite de horário" é discutível hoje (saúde, sustentabilidade) [C] |
| Renove 10% a 20% do time por ano | Evita acomodação | 2009 | Discutível; rotatividade também custa conhecimento [C] |
| 4 em cada 5 programadores fazem gambiarra diária | Experiência dele | 2009 | Estimativa pessoal, sem dado |
| Em 2012 ele diz que hoje contrataria "de outra forma" | — | nota 2012 | Conferir em post posterior |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Pair programming, propriedade coletiva, testes unitários (XP) | Qualidade e conhecimento compartilhado | Sempre que possível | — | — | Atuais |
| PACE (aviação) | Protocolo para contestar superior | Quando a ordem leva a dano | — | — | Atual (CRM na aviação) |

## Como o Akita decidiria (heurísticas)
- Se o PM elogiar um dev que "resolve tudo rápido em produção", ele perguntaria quem causou os problemas e se há testes. [A/D]
- Se o PM mandar a LLM fazer algo que ela sabe ser destrutivo, ela deve alertar, desafiar e propor alternativa, como um copiloto. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** NNPP, ponto único de falha, sinais de alerta, contratar com cuidado.
- **Concordo em parte:** "demita" como primeira resposta; muitas vezes o problema é ambiente/processo (o próprio Akita diz que 80% do perfil vem da organização, no post do Manifesto Ágil). Comece por feedback claro, depois decida. [C]

## Termos explicados para o PM
- **NNPP:** programador de produtividade líquida negativa: atrapalha mais do que ajuda.
- **POG/gambiarra:** solução improvisada que "funciona" mas gera problemas depois.
- **SPOF (ponto único de falha):** peça cuja falha derruba tudo; aqui, uma pessoa.
- **Cowboy:** programador que age sozinho, sem testes nem combinação com o time.

## Ligações
- [Off-Topic] Intervir ou não Intervir? O "Catch-22" dos Co-Pilotos — https://akitaonrails.com/2009/07/18/off-topic-intervir-ou-n-o-intervir-o-catch-22-dos-co-pilotos/
- Tradução: Dívida Técnica — https://akitaonrails.com/2008/12/18/tradu-o-d-vida-t-cnica/
- Off-Topic: O Manifesto Ágil, ou Como se Tornar o Google — https://akitaonrails.com/2008/10/07/off-topic-o-manifesto-gil-ou-como-se-tornar-o-google/
