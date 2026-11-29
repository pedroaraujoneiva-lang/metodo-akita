# [Akitando] #143 - Discutindo sobre Banco de Dados - Dos primórdios a Big Data

- **Fonte:** https://akitaonrails.com/2023/07/22/akitando-143-discutindo-sobre-banco-de-dados-dos-primordios-a-big-data/
- **Data:** 22/07/2023 · **Tipo:** transcrição Akitando #143
- **Situação em 2026:** Atemporal · índices em árvore B, ACID, WAL, constraints, "não traga dados para o cliente", arquivamento, CAP, sharding e hashing consistente são fundamentos; preços e produtos de nuvem citados precisam ser reconferidos.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Sem entender como o banco funciona por baixo (árvores B, índices, journal, garantias ACID, rede) modelagem vira superstição; para quase todo mundo a resposta é Postgres/MariaDB gerenciado + cache + fila, e NoSQL distribuído só se justifica em Big Data de verdade.

## Quando a LLM deve consultar este cartão
- Escolher banco de dados para um projeto (SQLite, Postgres, MongoDB, Firebase, DynamoDB...).
- Criar tabelas, índices, chaves primárias e constraints.
- Escrever código que lê/atualiza muitos registros (relatórios, migrações, atualizações em massa).
- Gerar relatório grande (PDF, CSV) sem estourar memória.
- Definir onde validar dados (front, back, banco).
- Planejar arquivamento e retenção de dados antigos.
- Calcular custo de banco na nuvem.
- Expor IDs em URLs.

## Regras práticas
1. Nunca procure dados com loop + if sobre uma lista grande; use índice (árvore B, busca logarítmica). [A]
2. Índice acelera leitura (100x ou mais) mas custa espaço e torna cada INSERT/UPDATE/DELETE mais lento; crie só os índices que as consultas reais usam. [A]
3. Se há um loop no cliente processando linha a linha dados vindos do banco, provavelmente está errado: mande um único comando SQL que faz tudo no servidor (ex.: um só `UPDATE ... WHERE`). [A]
4. Peça só as colunas e linhas necessárias; evite `SELECT *`. Cada dado que volta custa memória e rede. [A]
5. Para relatórios grandes, processe em streaming (linha a linha do banco, página a página no arquivo) com teto fixo de memória, independente do volume. [A]
6. Coloque as regras de consistência no banco (NOT NULL, tamanho, tipos, UNIQUE, chaves estrangeiras) e repita as validações no modelo do back-end e no front-end, com testes. Redundância de validação é boa. [A]
7. Muitos IFs de validação no código costumam ser constraints que faltam no banco. [A]
8. Use SQLite para dados locais (app, dispositivo, ferramenta); para cliente-servidor, Postgres ou MySQL/MariaDB maduros. Não force SQLite como servidor. [A]
9. JSON é formato de troca, não de armazenamento; entre serviços, prefira protocolos binários (Protobuf) quando performance importa. Postgres já guarda JSON se precisar. [A]
10. IDs públicos (em URL) não devem ser sequenciais; use identificadores aleatórios (UUID ou similar) com constraint de unicidade, e sempre verifique autorização no servidor (403). IDs internos podem ser sequenciais. [A]
11. Arquive periodicamente dados antigos para outro banco ou armazenamento frio; não apague; guarde backup por pelo menos 5 anos por questões legais. Antes disso, tenha um backup que funciona. [A]
12. Monitore a aplicação em produção (New Relic, Datadog, Sentry etc.) e meça antes e depois de cada otimização. [A]
13. Para leitura pesada: réplicas somente leitura + cache; escrita num servidor principal. [A]
14. NoSQL distribuído (Cassandra, DynamoDB) só quando volume e velocidade de escrita exigem e o dado tolera inconsistência temporária ou perda (analytics, telemetria, eventos de jogo). Dinheiro e cadastro ficam no relacional. [A]
15. Em banco particionado, defina a chave de partição no começo, pensando nas consultas; consultas que cruzam partições (Scan) são caras. [A]
16. Calcule o custo de serviços gerenciados para o cenário de sucesso, não só para o começo: quanto mais o app cresce, mais caro fica. [A]
17. Considere o custo de achar profissionais: banco exótico encarece desenvolvimento. [A]
18. Não escolha tecnologia por hype ou influenciador; leia a documentação oficial e entenda o problema primeiro. [A]
19. Não compre SD card ou SSD barato de marketplace para guardar dados importantes. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Padrão para iniciante: RDS com Postgres/MariaDB + ElastiCache + Kafka/SQS | Resolve 90% dos casos | 2023 | Sim |
| Protótipo rápido: Firebase | Gratuito no começo, tempo real | 2023 | Sim, com cuidado com lock-in e custo [C] |
| "Você não é o Netflix" | Big Data é raro; exige equipe experiente | 2023 | Sim |
| Validar 3 vezes (banco, modelo, front) | Dado inconsistente é o pior problema | 2023 | Sim |
| SQLite como servidor não tem vantagem | Use um banco cliente-servidor maduro | 2023 | Em parte: em 2024-2026 SQLite em produção web (Rails 8, Litestream, LiteFS, Turso) ganhou espaço para apps pequenos de um servidor [C] |
| Entre serviços, protocolo binário em vez de JSON | Serialização custa memória e CPU | 2023 | Em parte: para APIs públicas e times pequenos, JSON segue sendo o padrão prático; Protobuf/gRPC quando volume justifica [C] |
| Teorema CAP deve ser lido com nuance | Partições são raras hoje; consistência é configurável | 2023 | Sim |
| IDs sequenciais públicos são má prática | Facilitam enumeração | 2023 | Sim; UUIDv7 resolve a ordenação para índices [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| dBase III Plus, Clipper, FoxPro (xBase), DBF/NDX | Bancos de arquivo dos anos 80-90 | Legado | Projeto novo | MS-DOS | Histórico |
| Harbour / xHarbour | Clipper moderno | Portar legado | Projeto novo | Multiplataforma | Nicho |
| SQLite3 | Banco embutido em arquivo | Apps locais, dispositivos, ferramentas | Muitos escritores concorrentes em rede | Qualquer | Atual |
| Postgres, MySQL/MariaDB, SQL Server, Oracle | Bancos relacionais servidor | Padrão de mercado | — | — | Atual |
| VACUUM (SQLite/Postgres) | Recuperar espaço | Manutenção (autovacuum) | — | — | Atual |
| MongoDB / Atlas | Documentos (BSON, B+Tree) | Documentos complexos | Quando precisa de muitas transações | Nuvem/servidor | Atual |
| Firebase / Firestore | NoSQL gerenciado com tempo real | Protótipos, mobile | Consultas complexas, transações | Google Cloud | Atual |
| DynamoDB | Chave-valor distribuído gerenciado | Escala massiva | Consultas ad hoc | AWS | Atual |
| Cassandra, ScyllaDB, DataStax Astra | NoSQL distribuído multi-datacenter | Big Data de escrita | Apps pequenos | — | Atual |
| Elasticsearch, Solr, full-text do Postgres | Busca textual | Busca por palavras | — | — | Atual (OpenSearch também) [C] |
| AWS RDS, Aurora, Google Cloud SQL, Azure SQL | Relacional gerenciado | Produção | — | Nuvem | Atual |
| ElastiCache (Redis/Memcached) | Cache gerenciado | Leitura pesada | — | AWS | Atual (Valkey) [C] |
| Kafka, AWS SQS | Jobs assíncronos | Escrita desacoplada | — | — | Atual |
| Spark, Hadoop | Big Data analítico | Data lake | Apps comuns | — | Spark atual; Hadoop em declínio [C] |
| Nagios, Zabbix, Datadog, Sentry, Dynatrace, New Relic... | Monitoramento | Produção | — | — | Atual |
| Apache PDFBox | PDF incremental em Java | Relatórios grandes | — | JVM | Atual |
| Pandas, R | Ler DBF legado | Migração | — | — | Atual |
| Murmur3, SHA-512, UUID | Hashes e IDs | Partição, IDs | — | — | Atual |
| WordStar | Editor de texto antigo | — | — | DOS | Histórico |

## Receitas e comandos
- dBase: `USE contatos`, `LIST`, `INDEX ON NOME TO INDNOME`, `SET INDEX TO INDNOME`, `SEEK 'Cecil Wayne'`, `REPLACE EMPRESA WITH 'Ashton Tate'`, `APPEND BLANK`, `PACK`. [A, histórico]
- Atualização em massa do jeito certo (um comando, zero dados trazidos):
```sql
UPDATE contatos SET telefone = '9' || telefone
WHERE cidade = 'Sao Paulo';
```
  (Ele escreve com `+`; em Postgres/SQLite a concatenação é `||`. [C])
- Relatório com memória constante: cursor/streaming do banco + escrever página a página no arquivo (ex.: PDFBox salvando incrementalmente). [A]
- Particionamento: módulo do ID (simples, mas exige mover tudo ao adicionar servidor) vs hashing consistente em anel (move só uma fração; nós virtuais para equilibrar). [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "qual banco usar?" para um sistema de gestão/e-commerce, Postgres gerenciado + Redis + fila. [A]
- Se o PM quiser NoSQL "porque escala", ele perguntaria o volume real e o custo de perder um registro; quase sempre ficaria no relacional. [A]
- Se o PM pedir um relatório de todas as vendas, ele faria consulta filtrada, streaming e teto de memória, numa réplica. [A]
- Se o PM pedir para corrigir dados de milhares de registros, um único UPDATE no servidor, nunca um loop no app. [A]
- Se o PM pedir só validação no front "para ir mais rápido", ele exigiria constraints no banco também. [A]
- Se o PM quiser um app local/offline ou ferramenta pessoal, SQLite. [A]
- Se o PM perguntar quanto custa DynamoDB/Firebase, ele montaria a conta no cenário de sucesso (pico, escritas/s). [A]
- Se o PM quiser mostrar o ID do pedido na URL, ele usaria ID aleatório e checaria permissão. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o núcleo (árvores B, custo dos índices, trabalhar no servidor, constraints, streaming, arquivamento, "você não é o Netflix").
- **Concordo em parte:** "SQLite não serve para servidor". Para app pequeno com um servidor só, SQLite em modo WAL com backup contínuo é hoje uma escolha séria e barata; perde-se escala horizontal e acesso concorrente pesado.
- **Concordo em parte:** IDs aleatórios em tudo que é público. UUIDv4 puro espalha inserções no índice; UUIDv7 ou ULID mantêm ordem temporal e ainda são impossíveis de adivinhar na prática.
- **Discordo / alternativa:** "teorema e não teoria, ou seja, não é lei". O CAP foi provado formalmente (Gilbert e Lynch, 2002); a nuance certa é que suas definições são estreitas, não que ele não valha.

## Correções
| No original | Correto |
|---|---|
| 500 linhas × 500 bytes "vai ocupar 250 megabytes" (e PDF total 500 MB) | 250 **kilobytes** (≈ 0,5 MB no total). O raciocínio de teto de memória vale, os números estão 1000x inflados |
| 100 mil registros × 0,5 KB "são 50 gigabytes" | ≈ 50 **megabytes** |
| "Apache Aurora", que roda MariaDB, Postgres, SQL Server e Oracle | Amazon Aurora, compatível com MySQL e PostgreSQL; SQL Server e Oracle ficam no RDS comum [C] |
| Criador do dBase: "Cecil Wayne" | C. Wayne Ratliff (Cecil Wayne Ratliff) |
| Cada letra em UTF-8 tem 8 bits | UTF-8 usa de 1 a 4 bytes; acentos ocupam 2 (na época, DBF usava código de página de 1 byte) [C] |
| Árvore B "pura só tem ponteiros"; B+ guarda valores nas folhas | Na árvore B, chaves e dados ficam em todos os nós; na B+, os dados ficam só nas folhas (ligadas entre si) |
| Partição C: "mais perto do centro do disco" é mais rápida | O começo do disco (LBA 0) fica na borda externa, que é a parte mais rápida |
| Filestore do Firebase | Firestore |
| CAP é "teorema e não teoria, ou seja, não é lei" | Teorema é resultado provado; ver leitura crítica |

## Termos explicados para o PM
- **Índice:** como o índice remissivo de um livro: acha a página sem ler o livro todo.
- **Árvore B:** estrutura que mantém os dados ordenados e equilibrados, para qualquer busca levar quase o mesmo tempo.
- **WAL / journal:** diário onde o banco anota a mudança antes de aplicá-la, para não corromper se faltar luz.
- **ACID:** atomicidade (tudo ou nada), consistência (regras sempre valem), isolamento (transações não se atrapalham), durabilidade (gravou, está gravado).
- **Constraint:** regra que o próprio banco obriga (não vazio, único, chave estrangeira).
- **Chave primária / estrangeira:** o "CPF" da linha / referência ao CPF de outra tabela.
- **Streaming:** processar os dados aos poucos, conforme chegam, sem carregar tudo.
- **Réplica:** cópia do banco para leitura.
- **Sharding/particionamento:** dividir os dados entre vários servidores.
- **Hashing consistente:** jeito de dividir que move pouco dado quando entra ou sai um servidor.
- **Teorema CAP:** num sistema distribuído com falha de rede, escolha entre resposta sempre disponível ou dado sempre igual em todos os nós.
- **Consistência eventual:** os servidores ficam iguais "daqui a pouco", não na hora.
- **Arquivamento:** mover dado velho para um lugar mais barato, sem apagar.

## Ligações
- [Akitando] #133 - Tornando sua App Web Mais Rápida: https://akitaonrails.com/2022/12/12/akitando-133-tornando-sua-app-web-mais-rapida-4-tecnicas-de-otimizacao/
- [Akitando] #122 - Detecção e Correção de Erros (Glacier, backup, bit rot): https://akitaonrails.com/2022/07/13/akitando-122-detecao-e-correcao-de-erros-introducao-a-redes-parte-2/
- Cartão `akitando-080.md` (memória, arrays, representação de dados)
