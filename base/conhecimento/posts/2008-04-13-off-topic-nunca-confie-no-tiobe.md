# Off Topic: Nunca confie no TIOBE

- **Fonte:** https://akitaonrails.com/2008/04/13/off-topic-nunca-confie-no-tiobe/
- **Data:** 13/04/2008 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · o TIOBE continua baseado em contagem de resultados de buscadores, e a lição de desconfiar de índices sem metodologia sólida segue válida.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
O índice TIOBE mede contagem bruta de resultados de busca por "<linguagem> programming", sem tratar duplicatas, ruído ou variação de termos; a margem de erro é maior que o que se mede, então não use para provar que uma linguagem cresce ou morre.

## Quando a LLM deve consultar este cartão
- PM quer escolher linguagem "pela mais popular" usando ranking.
- Qualquer decisão baseada em índice ou estatística de terceiros.

## Regras práticas
1. Antes de citar um índice, descubra como ele é calculado; se a metodologia é frágil, não use como argumento. [A]
2. Contagem de páginas em buscador é ruim: duplicatas, ecos de blogs, buscadores com qualidades diferentes pesando igual. [A]
3. Pequenas mudanças no termo de busca mudam o resultado em ordem de grandeza ("Ruby programming" × "Ruby Rails"). [A]
4. Na dúvida, ignore índices; para escolher linguagem, use critérios do projeto (time, ecossistema, requisitos). [A base · D critérios]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| A metodologia do TIOBE é "absolutamente quebrada" | Média simples de hits de 5 buscadores | 2008 | Sim, essencialmente [C] |
| Não usarei mais TIOBE como argumento de crescimento do Ruby | Mudou de ideia após ler críticas | 2008 | Sim |
| Não há índice confiável de popularidade de linguagens | — | 2008 | Em parte: hoje existem dados melhores (pesquisa Stack Overflow, GitHub Octoverse), mas cada um tem viés [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Índice TIOBE | "Popularidade" de linguagens | Curiosidade | Decisão técnica | Web | Existe, mesma crítica [C] |
| Google, Yahoo! | Buscadores usados no índice | — | — | — | Yahoo! irrelevante em busca [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM trouxer um ranking para justificar a escolha de linguagem, pergunte a metodologia e volte aos critérios concretos do projeto. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** totalmente; ceticismo com números é regra permanente.
- **Concordo em parte:** "Statistics considered harmful" é exagero retórico; estatística bem feita ajuda, o problema é a mal feita.
- **Discordo / alternativa:** —

## Termos explicados para o PM
- **Margem de erro:** quanto o número pode estar errado para mais ou para menos.
- **Hit:** um resultado retornado pelo buscador.

## Ligações
- "Off Topic: Somos matematicamente ignorantes" (outro lote, citado no post).
