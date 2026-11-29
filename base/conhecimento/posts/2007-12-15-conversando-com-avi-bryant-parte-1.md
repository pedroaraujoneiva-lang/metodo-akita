# Conversando com Avi Bryant - Parte 1

- **Fonte:** https://akitaonrails.com/2007/12/15/conversando-com-avi-bryant-parte-1/
- **Data:** 15/12/2007 · **Tipo:** entrevista
- **Situação em 2026:** Histórico · Seaside e Dabble DB são nicho/extintos, mas a estratégia "tecnologia diferente como vantagem competitiva, vendendo a quem usa e não ao CIO" e a transição gradual consultoria → produto seguem atuais.
- **Marcação:** [A] o Akita diz (ou o entrevistado, indicado) · [D] deduzido · [C] complemento seu

## Em uma frase
Avi Bryant (Seaside, Dabble DB) explica por que trocou Ruby por Smalltalk, defende usar tecnologia melhor que a média como vantagem competitiva onde resultado importa mais que política, e conta como saiu da consultoria para produto sem largar a renda de uma vez.

## Quando a LLM deve consultar este cartão
- PM quer usar tecnologia fora do padrão de mercado e precisa saber onde isso funciona.
- PM planejando sair de serviços (consultoria) para produto próprio.
- Explicar o valor de bibliotecas escritas na própria linguagem (sem C por baixo).

## Regras práticas
1. Tecnologia não padrão só é vendável onde quem usa o sistema está perto de quem paga (dono de pequena empresa); em TI corporativa, a política vence. [A, Bryant]
2. Para não falhar como a média, faça algo diferente da média; tecnologia melhor é uma forma. [A, Bryant citando Paul Graham]
3. Ao criar produto a partir de consultoria, mantenha a renda dos clientes enquanto constrói à noite/fins de semana e só largue quando o produto exigir. [A, Bryant]
4. Produto que permite ao cliente fazer sozinho os projetos simples é a forma de escalar o que a consultoria fazia à mão. [A, Bryant]
5. Comunidade que cresce rápido demais afoga a voz da experiência; valorize a história da área. [A, Bryant]

## Decisões e opiniões
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Mercado brasileiro é fechado a tecnologia fora de Java/.NET [Akita] | Suporte comercial | 2007 | Mudou bastante; ainda conservador no setor público/bancos [C] |
| VMs rápidas permitem biblioteca padrão na própria linguagem ("tartarugas até o fim") [Bryant] | Sem barreira Ruby/C | 2007 | Sim: é a ideia do YJIT e de mover partes do Ruby para Ruby [C] |
| Ambiente Smalltalk (código como banco, várias visões) é a ferramenta mais poderosa [Bryant] | — | 2007 | Nicho |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Smalltalk (Squeak, GemStone) | Linguagem OO "mãe" | Estudo, nicho | Produto que precisa contratar muita gente [D] | Imagem própria (qualquer SO) | Nicho (Pharo) [C] |
| Seaside | Framework web com continuations | — | — | Smalltalk | Nicho [C] |
| IOWA | Port do WebObjects para Ruby | — | — | Ruby | Extinto [C] |
| Objective-C/Cocoa, WebObjects | Origem das ideias | — | — | macOS | Objective-C substituído por Swift [C] |
| Dabble DB | Banco de dados web para pequenas equipes | — | — | Web | Fechado em 2010 após compra pelo Twitter [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser tecnologia "diferente", pergunte quem paga e quem usa; se for cliente corporativo de TI, espere resistência. [D]
- Para virar produto, transição gradual com renda garantida. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** vantagem competitiva e transição gradual.
- **Concordo em parte:** tecnologia muito de nicho dificulta contratar e manter; o próprio Dabble DB acabou comprado e fechado.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "WebOjects" | WebObjects [C] |

## Termos explicados para o PM
- **Continuations:** técnica que "congela" o ponto de execução do programa para retomá-lo depois (Seaside usava para fluxos web).
- **VM:** máquina virtual que executa o código.

## Ligações
- "Conversando com Evan Phoenix" (Rubinius, mesmo lote).
