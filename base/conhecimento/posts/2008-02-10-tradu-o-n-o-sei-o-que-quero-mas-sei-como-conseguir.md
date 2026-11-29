# Tradução: Não sei o que quero, mas sei como conseguir

- **Fonte:** https://akitaonrails.com/2008/02/10/tradu-o-n-o-sei-o-que-quero-mas-sei-como-conseguir/
- **Data:** 10/02/2008 · **Tipo:** tradução (Jeff Patton)
- **Situação em 2026:** Atemporal · a diferença entre iterar e incrementar é central para qualquer produto, inclusive com LLM escrevendo código.
- **Marcação:** [A] o Akita endossa ao traduzir (texto de Jeff Patton) · [D] deduzido · [C] complemento seu

## Em uma frase
Incrementar é somar tijolos; iterar é construir esperando mudar. Ágil só funciona quando o plano reserva espaço para iterar, porque ninguém sabe exatamente o que quer antes de ver.

## Quando a LLM deve consultar este cartão
- O PM quer especificar tudo antes de começar, ou pede estimativa de algo "que já sabe o que quer".
- Planejar entregas e decidir o que é "pronto".
- O PM fica frustrado porque mudou de ideia depois de ver a tela.

## Regras práticas
1. Ao planejar uma funcionalidade, reserve espaço para mudança: pense em três cartões por história (a história, as mudanças depois de ver, os refinamentos depois das mudanças). [A]
2. Construa o mínimo necessário para validar se é a coisa certa; só depois capriche. Itere primeiro para achar a solução, depois para melhorá-la. [A]
3. Escreva algumas histórias como experimento, sabendo que podem ser descartadas ("você não vai lançar isso"). [A]
4. Não prometa "software entregável a cada iteração" ao cliente; diga "código de qualidade, testado, que podemos mudar". Para o cliente, "entregável" significa pronto e vendável. [A]
5. Lance incrementos cedo: o valor de negócio só existe quando alguém usa. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Ele se declara amador em Ágil e achou o enfoque novo | — | 2008 | Contexto: depois ele vira defensor ativo |
| Pintar-por-números (só incremental) exige acertar de primeira | Mona Lisa como exemplo | 2008 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| User stories | Descrever funcionalidades | Planejamento ágil | Como contrato fechado | — | Atual |
| Scrum ("Sprint 0") | Processo ágil | — | Sprint 0 virando fase de requisitos gigante | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "especifique tudo antes de codar", a LLM deve propor um protótipo mínimo para ele ver e mudar. [D]
- Se o PM mudar de ideia ao ver a tela, isso é o processo funcionando, não falha. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** totalmente; com LLMs gerando código rápido, iterar ficou ainda mais barato.
- **Concordo em parte:** em contratos de preço fechado ou com escopo exigido por regulação, o escopo precisa de mais definição prévia; aí use o "contrato de escopo negociável". [C]

## Termos explicados para o PM
- **Iterativo:** fazer um rascunho, olhar, refazer, como um pintor.
- **Incremental:** acrescentar partes prontas uma a uma, como tijolos.
- **Critério de aceitação:** condição que diz se uma história está pronta.

## Ligações
- [Off-Topic] Contrato de Escopo Negociável — https://akitaonrails.com/2009/07/05/off-topic-contrato-de-escopo-negoci-vel/
- [Off-Topic] Jeff Patton e Megan Fox no mesmo post? — https://akitaonrails.com/2010/06/27/off-topic-jeff-patton-e-megan-fox-no-mesmo-post/
