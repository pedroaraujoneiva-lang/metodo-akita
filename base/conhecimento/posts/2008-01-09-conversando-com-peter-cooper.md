# Conversando com Peter Cooper

- **Fonte:** https://akitaonrails.com/2008/01/09/conversando-com-peter-cooper/
- **Data:** 09/01/2008 · **Tipo:** entrevista
- **Situação em 2026:** Histórico · Ruby Inside, polêmica do Zed Shaw e o estado de Rails no Reino Unido em 2008; a crítica a Rails "opinativo demais" e a defesa de "ferramenta mais eficiente para o trabalho" ainda rendem reflexão.
- **Marcação:** [A] o Akita diz (ou o entrevistado, indicado) · [D] deduzido · [C] complemento seu

## Em uma frase
Peter Cooper (Ruby Inside, "Beginning Ruby") defende usar a ferramenta mais eficiente (Ruby Inside roda em WordPress/PHP), critica certificações como prova de competência e acha Rails opinativo demais em alguns pontos, como migrations espalhadas.

## Quando a LLM deve consultar este cartão
- PM quer usar uma plataforma pronta (WordPress) em vez de construir em Rails.
- Contratação: diploma/certificação × experiência.
- Discussão sobre migrations e onde descrever o esquema do banco.

## Regras práticas
1. Use a ferramenta mais eficiente para o trabalho, mesmo que não seja a sua linguagem preferida; para um blog, WordPress resolve. Não aprenda uma linguagem nova só para um problema. [A, Cooper]
2. Avalie candidatos por capacidade de resolver problemas e desenhar sistemas, não por certificados; em empresa pequena, o dev precisa ser também arquiteto. [A, Cooper e Akita]
3. "Coçar a própria coceira" é bom ponto de partida para produtos (Code Snippets, Feed Digest). [A, Cooper]
4. Em discussões "X vs Y", seja objetivo e reconheça suas preferências. [A, Cooper]
5. Para iniciantes absolutos, "Learn to Program" (Chris Pine) é recurso gratuito recomendado. [A, Cooper]

## Decisões e opiniões
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Escolhi Ruby por estar feliz com ele e pelo código bonito, não por desempenho [Akita] | Beleza e produtividade | 2008 | Sim (coerente com o Akita) |
| Rails é o melhor para um nicho de web, não para tudo [Akita] | Ferramenta certa | 2008 | Sim |
| Rails é opinativo demais; atributos deveriam estar no model (como DataMapper) [Cooper] | Migrations espalhadas | 2008 | Em parte; Rails manteve migrations + `schema.rb` [C] |
| Ruby deveria investir em construções funcionais e concorrência [Cooper] | JS e Perl 6 avançando | 2008 | Ruby 3 trouxe Ractors, Fibers e pattern matching [C] |
| Pickaxe é "medíocre" [Cooper] | — | 2008 | Opinião polêmica |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| WordPress (PHP) | Blog/CMS | Site de conteúdo | App sob medida complexa [D] | Linux/LAMP | Ativo [C] |
| DataMapper | ORM alternativo | — | — | Ruby | Abandonado [C] |
| Rails migrations | Versionar esquema do banco | Sempre no Rails | — | Qualquer | Atual |
| Ruby 1.9 | Nova versão | — | — | — | Superado por 3.x [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "só um blog/site institucional", não construa do zero; use plataforma pronta. [D]
- Ao contratar, teste com problema real em vez de pedir certificado. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** ferramenta eficiente; experiência acima de certificado.
- **Concordo em parte:** crítica às migrations; elas dão histórico auditável de mudanças, e o `schema.rb` mostra o estado final num só lugar.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|

| "David Heinemeir Hansson" | David Heinemeier Hansson [C] |

## Termos explicados para o PM
- **Migration:** arquivo que descreve uma mudança no banco (criar tabela, coluna) e pode ser aplicado ou desfeito.
- **Opinativo (opinionated):** framework que impõe um jeito "certo" de fazer.

## Ligações
- "Conversando com Hal Fulton", "Conversando com Geoffrey Grosenbach" (mesmo lote).
