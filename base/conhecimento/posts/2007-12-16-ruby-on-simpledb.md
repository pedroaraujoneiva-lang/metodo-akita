# Ruby on SimpleDB

- **Fonte:** https://akitaonrails.com/2007/12/16/ruby-on-simpledb/
- **Data:** 16/12/2007 · **Tipo:** post (notícia + história)
- **Situação em 2026:** Histórico · SimpleDB e o cliente CouchDB-Ruby da época ficaram para trás (na AWS o papel passou ao DynamoDB); vale pela lembrança de que bancos não relacionais são ideia antiga e pela história dos bancos.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Bancos não relacionais (SimpleDB, CouchDB) não são novidade: hierárquicos como o IMS da IBM rodam há décadas; o programador deve saber que "banco de dados" não é sinônimo de "relacional" e escolher pelo problema.

## Quando a LLM deve consultar este cartão
- PM pergunta "SQL ou NoSQL?".
- Explicar ao PM a diferença entre banco relacional e de documentos.
- Contexto histórico de dBase, Clipper, FoxPro, mainframe.

## Regras práticas
1. Não trate "banco de dados" como sinônimo de banco relacional; existem modelos de documentos, hierárquicos, objetos. [A]
2. Ao comparar bancos de documentos, olhe: API (REST de verdade × pseudo-REST), tipos de dados suportados, controle de índices, ordenação, limites de consulta e formato de resposta. [A, a partir da tabela]
3. Desconfie da empolgação com "conceitos novos": muitos existem há 30 anos (IBM, Bell Labs). [A]
4. O ORM do Rails pode ser trocado por outro backend (como já ocorre com ActiveResource) quando o banco não for relacional. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Oracle e PostgreSQL são "bebês" perto do IMS | IMS roda há 40 anos | 2007 | Provocação; o ponto (maturidade) vale |
| Inovação científica vem de laboratórios fortes (IBM, Bell Labs, MIT, Berkeley) | História da computação | 2007 | Em grande parte sim [C] |
| CouchDB é ótima opção para estudar o modelo do SimpleDB | REST correto, JSON, views | 2007 | Histórico |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Amazon SimpleDB | Banco chave-valor/documentos na nuvem | — | Projetos novos | AWS | Legado; use DynamoDB [C] |
| CouchDB | Banco de documentos JSON via HTTP, replicação | Apps offline-first com sincronização [C] | CRUD comum | Qualquer (Erlang) | Ativo, nicho [C] |
| Erlang | Linguagem para paralelismo | Sistemas concorrentes | — | BEAM | Ativa (e Elixir em cima) [C] |
| IMS, CICS, Tuxedo, Adabas/Natural, Caché, MUMPS | Bancos e monitores de transação legados | Manutenção de legado | Projetos novos | Mainframe/servidores | Legado (MUMPS ainda em saúde) [C] |
| dBase, Clipper, FoxPro | Bancos/linguagens xBase dos anos 80–90 | — | — | DOS/Windows | Obsoletos |

## Receitas e comandos
Exemplo da época com o cliente CouchDB-Ruby (`Couch::Server.new("localhost", "5984")`, `put`, `get`). Datado: hoje se usa HTTP direto ou gems atuais [C].

## Como o Akita decidiria (heurísticas)
- Se o PM pedir NoSQL "porque é moderno", ele lembraria que é ideia antiga e pediria o motivo técnico. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** conhecer a história evita modismo; relacional não é a única opção.
- **Concordo em parte:** para a imensa maioria dos apps web, um relacional (PostgreSQL, SQLite) continua a melhor escolha padrão; o próprio Akita em posts posteriores defende PostgreSQL [D, conferir cartões de outros lotes].
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "SimpleDB é baseado no MapReduce do Google" | Não há confirmação disso; a AWS não divulgou a arquitetura nesses termos [C] |
| "Adabas provavelmente foi o primeiro banco comercial (1970)" | IMS (IBM, 1966–68) e IDS são anteriores [C] |
| "SAP adquiriu o Adabas e o rebatizou SAP DB" | SAP DB veio do Adabas D (produto relacional diferente do Adabas clássico); o Adabas segue na Software AG [C] |
| "Ashton_Tate", "InterSystem" | Ashton-Tate, InterSystems [C] |

## Termos explicados para o PM
- **Banco relacional:** dados em tabelas com relações, consultados com SQL.
- **Banco de documentos:** guarda "fichas" inteiras (documentos JSON) sem esquema fixo.
- **Schema:** a estrutura fixa (colunas e tipos) de uma tabela.

## Ligações
- "Conversando com Avi Bryant - Parte 1" (mesmo lote).
