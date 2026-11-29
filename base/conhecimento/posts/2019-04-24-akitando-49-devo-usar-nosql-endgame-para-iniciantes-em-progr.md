# [Akitando] #49 - Devo usar NOSQL? | "ENDGAME" para Iniciantes em Programação | Série "Começando aos 40"

- **Fonte:** https://akitaonrails.com/2019/04/24/akitando-49-devo-usar-nosql-endgame-para-iniciantes-em-programacao-serie-comecando-aos-40/
- **Data:** 24/04/2019 · **Tipo:** transcrição Akitando #49
- **Situação em 2026:** Atemporal na arquitetura (relacional + cache + fila + busca; não instalar banco sozinho; FaaS para tarefas assíncronas); detalhes de produtos e preços estão Datados (Heroku, licença do Redis, padrões do MongoDB).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Use um banco relacional (Postgres ou MySQL) bem consultado, com cache (Redis) para leitura, fila para picos de escrita e serviço de busca à parte; NoSQL não é bala de prata nem mais simples, banco de dados se contrata gerenciado, e FaaS serve para tarefas assíncronas, não para hospedar o site inteiro.

## Quando a LLM deve consultar este cartão
- Escolher banco de dados para um projeto do PM.
- Alguém sugere MongoDB/NoSQL "porque é mais fácil" ou "escala".
- App lento por consultas; decidir cache, índices, denormalização.
- Preparar o sistema para picos (Black Friday, fim de prazo de inscrição).
- Decidir hospedagem (PaaS x nuvem com Kubernetes) e serviços terceirizados.
- Avaliar AWS Lambda/serverless.

## Regras práticas
1. Iniciante não deve instalar e operar banco de produção sozinho; não perder dados é muito mais que "fazer rodar". Use banco gerenciado (RDS, Aurora, Cloud SQL, Heroku Postgres). [A]
2. Aprenda SQL e o modelo relacional de verdade; ORM (ActiveRecord, Hibernate, SQLAlchemy, Eloquent) não faz consultas eficientes por você. Trocar de banco não salva código ruim. [A]
3. Padrão por omissão: Postgres (ou MySQL InnoDB/MariaDB). Os dois servem para a grande maioria dos casos. [A]
4. NoSQL não é mais fácil: Mongo de verdade exige réplicas e, para dados maiores que a RAM, sharding planejado desde o início; Cassandra é para clusters com muita escrita, não para um blog. [A]
5. NoSQL é, no fundo, chave-valor: consultas precisam ser planejadas e indexadas antes; não faça "joins" em NoSQL. [A]
6. Não copie decisões de Uber/Google/Netflix; elas só valem na escala deles. [A]
7. Cache na frente do banco: procure no Redis; se não achar, busque no banco, grave no Redis com expiração. O cache deve poder ser reconstruído do zero. [A]
8. Use o Redis também para agregados caros (contadores, médias). [A]
9. Picos de escrita: coloque as escritas numa fila e um worker grava no banco; mais servidores web apontando para o mesmo banco só aumentam a disputa. "Mais lento mas garantido" é melhor que timeout. [A]
10. async/await ajuda, mas não resolve gargalo de banco; filas resolvem. [A]
11. Denormalize com critério: dados que praticamente nunca mudam (ex.: sigla e nome do estado) podem ir direto na linha, evitando join. A consistência passa para a aplicação: use enums e validações. [A]
12. Crie os índices certos, mas não índices demais: cada índice deixa a escrita mais lenta. [A]
13. Busca textual com relevância: serviço dedicado (Elasticsearch), alimentado a cada escrita. [A]
14. Para app pequeno, PaaS + serviços gerenciados (~USD 200–300/mês em 2019) sai mais barato que um sysadmin; operar sozinho só compensa com muitas aplicações. [A]
15. Coloque um serviço como Cloudflare na frente (DNS, CDN, proteção contra ataques). [A]
16. FaaS (Lambda): bom para reagir a eventos (fila → função → banco; upload → processar imagem), cargas esporádicas e picos; ruim para hospedar aplicação web inteira (latência de "partida a frio"). Cuidado: cada nuvem tem formato próprio. [A]
17. Programe para contêineres voláteis: nada importante no disco local; tudo em banco ou cache externo. [A]
18. Pergunte quanto custa ficar fora do ar ou perder um dia de dados; isso justifica pagar por redundância. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Normalizar demais piora desempenho; tanto relacional quanto NoSQL preferem algum grau de denormalização | Joins custam; sharding dificulta joins | Atemporal | Sim, com medição [C] |
| Gosta de Postgres, mas MySQL é igualmente bom | Ambos excelentes | 2019 | Sim; Postgres virou o favorito geral [C] |
| "Lambda/Functions" é marketing; FaaS é só contêiner por evento | Igual a worker do Heroku | 2019 | Sim na essência |
| AWS é o novo Windows/Office; serviços proprietários prendem (Aurora, Lambda) | Walled garden | 2019 | Sim |
| Trocamos propriedade por conveniência (SaaS, Uber, Spotify); software online não se preserva | Ex.: HTC G1 inútil sem serviços | Atemporal | Sim |
| Espere mudança de ecossistema a cada ~10 anos | Histórico | Atemporal | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| PostgreSQL / MySQL InnoDB / MariaDB / Percona | Banco relacional | Padrão | — | Qualquer / gerenciado | Atuais |
| MongoDB | Documentos | Dados realmente sem esquema, cabendo em RAM, com réplicas | Como "banco fácil" para tudo | — | Atual; desde a v5.0 a confirmação padrão é de maioria das réplicas [C] |
| Cassandra | Colunas largas distribuídas | Cluster grande, muita escrita | Uma instância só | — | Atual |
| Redis | Cache, contadores, pub/sub | Sempre como cache | Como banco principal sem planejar | — | Licença mudou em 2024 (fork Valkey); Redis 8 voltou a oferecer AGPL — conferir [C] |
| RabbitMQ / SQS | Filas | Picos de escrita, trabalho assíncrono | — | — | Atuais; Rails 8 tem Solid Queue no próprio banco [C] |
| Elasticsearch | Busca textual | Busca com relevância | Busca simples (Postgres full text resolve) [C] | — | Atual (fork OpenSearch) [C] |
| Heroku + Cloudinary, SendGrid, Rollbar, New Relic, Bonsai | PaaS e serviços | App pequeno | — | SaaS | Existem; Heroku perdeu espaço (Render, Fly.io, Kamal) [C] |
| Kubernetes, Helm, Terraform | Infra própria | Times grandes, muitas aplicações | App pequeno | Nuvem | Atuais |
| AWS Lambda / Azure Functions / Google Cloud Functions | FaaS | Eventos assíncronos | App web inteiro | Nuvem | Atuais |
| Cloudflare | DNS, CDN, proteção | Quase sempre | — | SaaS | Atual (tem plano grátis) [C] |

## Receitas e comandos
- Padrão "cache-aside": ler do Redis → se faltar, ler do banco → gravar no Redis com tempo de expiração. [A]
- Padrão de escrita sob pico: requisição → fila → worker → banco. [A]
- Padrão FaaS: upload → S3 → mensagem na fila (SQS) → Lambda processa → S3/banco. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "qual banco?", ele responderia Postgres gerenciado, e só outro tipo com motivo concreto. [A]
- Se o PM sugerir MongoDB "para ir mais rápido", ele explicaria as exigências de durabilidade, réplica e sharding e manteria o relacional. [A]
- Se o sistema ficar lento, ele olharia primeiro as consultas e índices, depois cache, antes de trocar de banco. [A]
- Se o PM esperar um pico (ex.: abertura de inscrições), ele colocaria filas e cache. [A/D]
- Se o PM quiser "serverless para tudo", ele usaria FaaS só para tarefas de fundo. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** quase tudo; é o roteiro de arquitetura padrão do Akita para web.
- **Concordo em parte:** "tabela de estados é desnecessária" — certo para leitura; mas uma lista fixa no código (enum) ou chave natural ("SP") como chave estrangeira dá o mesmo ganho com integridade. [C]
- **Complemento para projeto pequeno:** em 2026, para começar, muitas vezes basta Postgres sozinho (cache, fila e busca dentro dele, como no Rails 8 com Solid Cache/Queue); adicione Redis/Elastic quando medir necessidade — coerente com "o mais simples que funciona". [C]

## Correções
| No original | Correto |
|---|---|
| "Gmail em 2006" | O Gmail foi lançado em **2004** (aberto ao público em 2007) |
| Instalação mínima de Mongo: "pelo menos duas instâncias em replica set" | O mínimo recomendado é **três** membros (ou dois + um árbitro) para eleger um primário |
| Mongo "devolve ok antes de ter realmente gravado" | Em 2019 o padrão confirmava ao gravar na memória do primário (diário em disco em até ~100 ms); desde a v5.0 (2021) o padrão é confirmar na maioria das réplicas |

## Termos explicados para o PM
- **ORM:** biblioteca que traduz objetos do código em tabelas do banco.
- **ACID:** garantias de que uma gravação é completa, consistente, isolada das outras e durável.
- **Cache:** cópia rápida de dados muito usados.
- **Fila:** lista de tarefas processadas em ordem por um "trabalhador" (worker).
- **Sharding / réplica:** dividir os dados em vários servidores / manter cópias para não perder dados.
- **Normalizar / denormalizar:** separar dados para não repetir / repetir de propósito para ler mais rápido.
- **Full text search:** busca por palavras com relevância, como na Amazon.
- **FaaS / serverless:** você envia uma função e a nuvem roda quando acontece um evento.
- **Cold start:** demora para "acordar" uma função que estava parada.

## Ligações
- Compartilhando models entre apps Rails - Parte 2 (réplica de leitura, 2016): https://akitaonrails.com/2016/10/03/compartilhando-models-entre-apps-rails-parte-2/
- A Economia do Desenvolvimento de Software (2017): https://akitaonrails.com/2017/06/22/a-economia-do-desenvolvimento-de-software/
- 3 Meses de GitLab. A Era do SaaS Híbrido (2016): https://akitaonrails.com/2016/11/16/3-meses-de-gitlab-a-era-do-saas-hibrido/
- Akitando #25 - XML em BLOB como "NoSQL" de 2001: https://akitaonrails.com/2018/11/08/akitando-25-sua-linguagem-e-especial-parte-2-em-2001/
