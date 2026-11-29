# Evolução pela Concorrência

- **Fonte:** https://akitaonrails.com/2006/09/27/evolução-pela-concorrência/
- **Data:** 27/09/2006 · **Tipo:** ensaio
- **Situação em 2026:** Histórico · a tese (concorrência e crítica fazem a tecnologia evoluir) vale; os exemplos (Globalize, BackgrounDRb, Rools, Vista) envelheceram.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Crítica e concorrência fazem tecnologia evoluir; não se ofenda com críticas à sua ferramenta e escolha sempre o melhor de cada área no momento, não por marca.

## Quando a LLM deve consultar este cartão
- Avaliar uma tecnologia pouco discutida ou sem concorrência.
- Escolher entre ferramentas "por marca" versus por mérito técnico.
- Responder a críticas sobre a stack do projeto.

## Regras práticas
1. Ao escolher tecnologia, escolha o "melhor da categoria" naquele momento, não a marca ou o hábito; reavalie de tempos em tempos. [A]
2. Desconfie de tecnologia que ninguém critica nem discute: tende a estagnar ou ser esquecida. [A]
3. Diante de crítica à ferramenta, procure se há solução (biblioteca, plugin) que preenche a lacuna antes de trocar tudo. [A]
4. Crítica só tem valor quando vem com ação; reclamar sem propor é irrelevante. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Concorrência leva à evolução; monopólios devem ser erradicados | Exemplos: Linux, Apple, .NET vs Java, telefonia pós-privatização | 2006 | Tese geral sim; exemplos datados |
| Rails só é Rails em Ruby | Clones (Grails, CakePHP, Castle) não têm a mesma "sensação" | 2006 | Em parte; Laravel e Phoenix mostraram que dá para chegar perto [C] |
| Tecnologia que reina sozinha deve temer | Ciclo nasce-cresce-morre | 2006 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Globalize | Internacionalização em Rails | — | Hoje use o I18n nativo do Rails [C] | Ruby | Obsoleto |
| BackgrounDRb | Tarefas assíncronas em Rails | — | Hoje: Solid Queue, Sidekiq [C] | Ruby | Obsoleto |
| Liquid | Templates sem código para designers | Quando usuário final edita template | Views internas comuns | Ruby | Atual (Shopify) [C] |
| JRuby | Ruby na JVM, acesso a bibliotecas Java | Integrar com ecossistema Java | App comum (MRI basta) [C] | JVM | Atual, nicho [C] |
| Acts as Legacy | Rails sobre banco fora das convenções | — | — | Ruby | Obsoleto |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "qual a melhor ferramenta para sempre?", ele diria que não existe: escolha a melhor de agora e fique atualizado. [A]
- Se a ferramenta escolhida tiver uma lacuna, ele buscaria a solução da comunidade antes de abandonar a ferramenta. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** escolher por mérito e não por marca; desconfiar de monoculturas.
- **Concordo em parte:** "atualizado a cada minuto" — trocar de ferramenta toda hora também custa; estabilidade tem valor (o próprio Akita depois defende "tecnologia chata" em projetos de cliente — conferir). [C]
- **Discordo / alternativa:** a analogia telefonia/capitalismo é opinião política, fora do escopo técnico.

## Termos explicados para o PM
- **Green field:** projeto começado do zero, sem sistema antigo para respeitar.
- **Scaffold:** gerador automático de telas básicas de cadastro.
- **Best of breed:** o melhor da categoria naquele momento.

## Ligações
- Rails Manifesto — https://akitaonrails.com/2006/04/11/rails-manifesto/
