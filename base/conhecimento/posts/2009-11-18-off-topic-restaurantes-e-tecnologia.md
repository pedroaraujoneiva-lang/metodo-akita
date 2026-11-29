# [Off-Topic] Restaurantes e Tecnologia

- **Fonte:** https://akitaonrails.com/2009/11/18/off-topic-restaurantes-e-tecnologia/
- **Data:** 18/11/2009 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · a distinção entre empresa onde tecnologia é o negócio e empresa onde ela é custo de apoio ajuda a decidir quanto inovar.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Decida tecnologia no contexto: onde software é o negócio ("restaurante"), espere inovação e gente que cozinha; onde é apoio ("enterprisey", backoffice), conservadorismo é razoável.

## Quando a LLM deve consultar este cartão
- Escolher entre tecnologia nova e tecnologia consolidada.
- Decidir se desenvolve internamente ou compra/terceiriza.
- Projeto interno de uma empresa cujo negócio não é software.

## Regras práticas
1. Antes de discutir tecnologia, classifique o contexto: tecnologia é o produto (investimento) ou apoio (custo operacional)? [A]
2. Em empresas onde software é o core business, use e crie tecnologia de ponta, com espaço de pesquisa e experimentação; contribua com open source. [A]
3. Em empresas onde software é apoio (banco, seguradora, transportadora), hesitar em trocar tecnologia consolidada é compreensível. [A]
4. Não leve decisões de um contexto para o outro: terceirizar a "cozinha" do restaurante é suicídio; inventar tecnologia no backoffice do banco é desperdício. [A, analogia]
5. Times pequenos e bons podem construir coisas grandes com ferramentas certas (GitHub com ~4 pessoas). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Codificador" esquenta comida pronta; "desenvolvedor" é chef | Analogia | 2009 | Opinião recorrente |
| Quem quer ser "chef" deve conhecer nginx, unicorn, haproxy, redis, memcached… | Stack do GitHub em 2009 | 2009 | Ideia vale; a lista mudou [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| nginx, haproxy | Proxy / balanceador | Servir apps web | — | Linux | Atuais |
| Unicorn | Servidor Ruby | — | Hoje Puma [C] | Linux | Datado |
| Redis, memcached | Cache, filas | Cache e dados rápidos | — | Linux | Atuais (Redis mudou licença em 2024; Valkey é fork aberto) [C] |
| Resque | Filas em Ruby (GitHub) | — | Hoje Sidekiq/Solid Queue [C] | Ruby | Datado |
| DRBD, ldirectord, ProxyMachine, BERT-RPC, Ernie | Infra do GitHub 2009 | — | — | Linux | Obsoletos/nicho |
| Ruby Enterprise Edition | Ruby com GC melhor | — | Sempre | — | Obsoleto |
| DB2, CouchDB | Bancos | — | — | — | DB2 legado; CouchDB nicho |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um sistema interno de apoio (ex.: controle de documentos para uma empresa cujo negócio não é software), ele tenderia a soluções consolidadas e baratas, não à tecnologia mais nova. [D]
- Se o software é o produto que diferencia a empresa, investir em gente boa e tecnologia própria faz sentido. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a classificação de contexto.
- **Concordo em parte:** "o normal é usar o mais novo" em empresas de tecnologia; muitas preferem "tecnologia chata" consolidada e inovam só onde diferencia. [C]

## Termos explicados para o PM
- **Core business:** a atividade principal que gera dinheiro.
- **Backoffice:** sistemas de apoio (financeiro, RH, cadastros).
- **Fábrica de software:** empresa que produz sistemas sob encomenda em escala, geralmente formulários e relatórios.

## Ligações
- Rails serve para grandes aplicações? — https://akitaonrails.com/2008/03/12/rails-serve-para-grandes-aplica-es/
- Conversando com Chris Wanstrath (Err the Blog/Github) — https://akitaonrails.com/2008/04/21/conversando-com-chris-wanstrath-err-the-blog-github/
