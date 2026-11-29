# Conversando com Blaine Cook (Twitter)

- **Fonte:** https://akitaonrails.com/2008/06/17/conversando-com-blaine-cook-twitter/
- **Data:** 17/06/2008 · **Tipo:** entrevista
- **Situação em 2026:** Atemporal (conceitos) · Histórico (Twitter, ferramentas) · a distinção performance × escalabilidade e o custo do sharding continuam válidos; Starling, HBase/CouchDB "não prontos" etc. são retrato de 2008.
- **Marcação:** [A] dito no post (pelo Akita ou pelo entrevistado, indicado como "Cook") · [D] deduzido · [C] complemento seu

## Em uma frase
Performance (quão rápido uma requisição é atendida) e escalabilidade (quantos usuários o sistema aguenta) são coisas diferentes; problemas de escala quase nunca são culpa da linguagem ou do framework, e arquitetura "escalável" (sharding, denormalização) é cara e só se justifica quando o tráfego aparece.

## Quando a LLM deve consultar este cartão
- O PM pergunta "Rails/Python/PHP escala?" ou quer trocar de linguagem porque o sistema está lento.
- Decidir se já vale montar arquitetura para milhões de usuários num produto novo.
- Planejar filas, cache, processamento assíncrono.
- Escolher banco (MySQL/PostgreSQL vs. banco proprietário caro).

## Regras práticas
1. Separe performance de escalabilidade antes de propor solução: aumentar a velocidade não resolve congestionamento. [A Cook, analogia da estrada]
2. Para escalar, a maioria das técnicas não deixa nada "mais rápido": adicionar máquinas, filas, cache, reduzir trabalho caro. [A Cook]
3. Em app novo que talvez nunca tenha centenas de milhares de usuários, não invista em arquitetura "escalável" (sharding) antecipadamente; o custo de engenharia e hardware é alto. [A Cook] Exceção: quando o modelo de dados exige desde o início (ex.: grafo social com fan-out grande). [D]
4. Sharding/denormalização = duplicar dados de forma específica para acelerar certas consultas; sempre tem custo e muda a forma da aplicação. [A Cook]
5. Use processamento assíncrono por mensagens (fila) para tirar trabalho pesado da requisição. [A Cook, arquitetura do Twitter]
6. Use cache (memcached) extensivamente em leitura frequente, sabendo que cache sozinho não resolve tudo. [A Cook]
7. Prefira infraestrutura que fica mais barata com o tempo e fácil de contratar (MySQL) a licenças caras (Oracle). [A Cook]
8. Antes de culpar a linguagem, lembre: Friendster (Java→PHP) e MySpace (ColdFusion→ASP.NET) também tiveram problemas de escala. Linguagem "mais lenta" se traduz em custo, não em impossibilidade. [A Cook]
9. Desconfie de manchete técnica feita para gerar pageviews. [A Akita]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Rails não escala" é meme de mídia em busca de pageviews | Twitter e Rails são grandes, viram alvo | 2008, quedas do Twitter | Sim; Shopify, GitHub etc. rodam Rails em escala em 2026 [C] |
| Cook: o problema do Twitter era polling de API e sharding customizado, não "múltiplos bancos" | Requisições caras e frequentes | 2008 | Sim como lição |
| Cook: o melhor do Ruby é ser divertido e flexível | Produtividade não deve ser subestimada | 2008 | Sim |
| Cook: HBase, Hypertable, CouchDB não estavam prontos | Imaturidade | 2008 | Superado: bancos distribuídos amadureceram [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Starling | Fila de mensagens do Twitter (protocolo memcache) | — | Hoje | Ruby | Obsoleto; use Sidekiq/Redis, Solid Queue, RabbitMQ, SQS [C] |
| memcached | Cache em memória | Leituras repetidas | Dados que precisam persistir | Linux | Atual (Redis também) |
| MySQL | Banco relacional | Default barato | — | Linux | Atual |
| Oracle | Banco comercial | Quando já é padrão da empresa | Startups (custo de licença) | Vários | Atual, caro |
| Mongrel, Apache, ejabberd | Servidor app/web/XMPP | — | — | Linux | Mongrel obsoleto (Puma) [C] |
| HBase, Hypertable, CouchDB | Bancos distribuídos/NoSQL | — | — | Linux | Hypertable morto; HBase/CouchDB nichos [C] |
| OAuth | Autorização delegada | APIs | — | Web | Atual (OAuth 2.0) [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para trocar de linguagem porque "o site está lento", ele primeiro separaria performance de escala e mediria o gargalo (banco, API cara, falta de cache). [D]
- Se o PM pedir arquitetura para "milhões de usuários" num MVP, ele diria para fazer simples e resolver escala quando houver tráfego real. [D, coerente com a fala de Cook que ele publicou]
- Se o PM pedir banco proprietário "porque é mais robusto", ele pesaria custo de licença e facilidade de contratar. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** performance ≠ escalabilidade; não otimizar escala antes da hora; linguagem raramente é o gargalo principal.
- **Concordo em parte:** "linguagem lenta é só custo": em escala muito grande, custo vira decisão de negócio; o próprio Twitter migrou partes para JVM/Scala depois. [C]
- **Discordo / alternativa:** polling de API foi substituído por push (WebSockets, streaming) para tempo real; considere isso desde o início quando o produto é de atualização contínua. [C]

## Termos explicados para o PM
- **Performance:** tempo para atender um pedido (o limite de velocidade da estrada).
- **Escalabilidade:** quantos pedidos simultâneos o sistema aguenta crescendo (quantas faixas a estrada tem).
- **Sharding:** dividir o banco em pedaços (por usuário, por região) em máquinas diferentes.
- **Denormalização:** guardar dados duplicados para ler mais rápido, pagando para manter as cópias coerentes.
- **Polling:** o cliente pergunta repetidamente "tem novidade?"; caro quando milhões fazem isso.
- **Fila assíncrona:** o pedido é anotado e processado depois, sem o usuário esperar.

## Ligações
- Soluções para um Mundo Assíncrono/Concorrente: https://akitaonrails.com/2013/12/23/solucoes-para-um-mundo-assincrono-concorrente/
- Akitando #43 - Concorrência e Paralelismo (Parte 1): https://akitaonrails.com/2019/03/13/akitando-43-concorrencia-e-paralelismo-parte-1-entendendo-back-end-para-iniciantes-parte-3/
