# [Akitando] #149 - Configurando Docker Compose, Postgres, com Testes de Carga - Parte Final da Rinha de Backend

- **Fonte:** https://akitaonrails.com/2023/12/16/akitando-149-configurando-docker-compose-postgres-com-testes-de-carga-parte-final-da-rinha-de-backend/ · vídeo https://www.youtube.com/watch?v=-yGHG3pnHLg
- **Data:** 16/12/2023 · **Tipo:** transcrição Akitando #149 (tutorial)
- **Situação em 2026:** Atual · Docker Compose, Gatling, `EXPLAIN ANALYZE`, índice de trigramas e dimensionamento de pool por medição continuam válidos; detalhes como "Gatling não roda no Java 21" e "host mode só no Linux" estão datados.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Todo projeto deve ter Dockerfile e docker-compose que funcionam; desempenho se decide com teste de carga e medição (percentis, `EXPLAIN ANALYZE`, monitorar conexões), não com achismo; e o código mais simples (gravar direto no Postgres, com o índice certo) costuma bastar.

## Quando a LLM deve consultar este cartão
- Criar Dockerfile e docker-compose de um projeto.
- Configurar NGINX como proxy reverso/balanceador.
- Rodar teste de carga e interpretar o relatório.
- Decidir tamanho de pool e `max_connections` do Postgres.
- Otimizar uma consulta lenta (LIKE, OR, índices).
- Decidir se precisa de Redis, fila, Elasticsearch.
- Escolher linguagem considerando desempenho × contratação.

## Regras práticas
1. Todo projeto, pequeno ou grande, tem Dockerfile (como rodar a aplicação) e docker-compose (como subir as dependências): é documentação viva e etiqueta profissional. [A]
2. Fixe versões de imagens (ex.: `redis:7.2.3-alpine3.19`), nunca `latest`; uma atualização silenciosa quebra o projeto e o júnior não entende por quê. [A]
3. Configure fuso horário explicitamente nas imagens (ex.: `America/Sao_Paulo`); o padrão é UTC. [A] (Em banco e servidor, muitos preferem manter UTC e converter na exibição; decida conscientemente. [C])
4. Não copie configurações sem entender; teste com e sem, e meça. [A]
5. Não dimensione workers pelo número de CPUs da máquina (`os.cpus().length`); use variável de ambiente (ex.: `CLUSTER_WORKERS`) para controlar quantos processos sobem. [A]
6. Use limites de CPU/memória no Compose para um processo "fominha" não derrubar os outros. [A]
7. Em produção sempre há várias instâncias atrás de um proxy reverso/balanceador (NGINX, HAProxy, Envoy, Caddy). [A]
8. Para duplicar serviços no Compose, use âncoras YAML (`&app` / `<<: *app`). [A]
9. Em dev, monte as dependências (node_modules, vendor) num volume; na imagem final de publicação, instale dentro da imagem. [A]
10. Rede bridge é o padrão e o mais simples (hostnames, mesma porta em vários serviços); use `network_mode: host` só para teste de carga no Linux, cuidando de conflito de portas. [A]
11. Todo desenvolvedor web precisa saber enviar e ler mensagens HTTP na mão (curl, DevTools). [A]
12. Faça teste de carga com dados aleatórios e lixo (fuzz) para testar validações, além de dados realistas. [A]
13. Não leia só a média do tempo de resposta; olhe percentis (p50, p95, p99) e máximo. Se a mediana já é alta, o problema é código; se só a cauda é alta sob pico, é falta de recurso. [A] Meta: respostas abaixo de 100 ms (ou 50 ms); acima de 500 ms é inaceitável. [A]
14. Use `EXPLAIN ANALYZE` para ver a estratégia da consulta: `Index Scan` é ótimo; `Seq Scan` (varredura da tabela inteira) deve ser evitado. [A]
15. Evite `OR` e `LIKE '%termo%'` em várias colunas; crie coluna gerada concatenando os campos e indexe com GiST + `gist_trgm_ops` (`pg_trgm`). No exemplo, caiu de 42 ms para 4 ms. [A]
16. Use Postgres JSON/JSONB em vez de adotar MongoDB só para ter campo flexível. [A]
17. Pool de conexões: descubra o número por teste de carga e monitoramento (pgAdmin), não por fórmula. No teste, 20-40 conexões ativas bastaram, não 450. [A]
18. Em linguagens com processos separados (Node cluster, Ruby, Python), cada processo tem seu pool: divida o total (5 forks × 20 = 100). [A]
19. Redis/cache e fila não são automaticamente mais rápidos que o banco; com tabela pequena, o Postgres é tão rápido quanto. Cache para leituras repetidas e caras; fila com workers limitados para escritas pesadas; Elasticsearch só quando o índice do banco não der conta. [A]
20. Fila "de verdade" com garantias é RabbitMQ, Kafka ou SQS; Redis/NATS servem para casos simples. [A]
21. Nunca exponha banco ou pgAdmin na internet pública; use só em rede privada/staging, temporariamente. [A]
22. Lição final: faça o mais simples que resolve, meça, otimize só onde a medição mostrar, e meça de novo. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Todo projeto deve ter docker-compose funcional | Facilita entrada de novos devs | 2023 | Sim |
| Quem começou com máquina fraca aprende a otimizar; quem tem MacBook potente pode ficar complacente | Dor de aprender | 2023 | Opinião |
| Postgres foi subestimado por todos | Tabela de 50 mil linhas é "hello world" | 2023 | Sim |
| Categoria A (Rust, Go, C++, JVM, C#, Crystal, Zig, Bun) × B (PHP, JS/TS, Ruby, Python) | Compiladas são mais rápidas, mas web é I/O; B precisa de um pouco mais de hardware, não ordens de grandeza | 2023 | Sim no geral (ver Correções sobre JVM e Bun) |
| Equipe grande só em Rust/Go é difícil de manter | Poucos dominam baixo nível | 2023 | Sim |
| Crystal é "sintaxe de Ruby com desempenho de Go", boa para equipes pequenas | Experiência dele na rinha | 2023 | Opinião; ecossistema segue pequeno [C] |
| Kotlin atrai mais quem não é de Java | Javeiros não veem ganho | 2023 | Opinião |
| Nim não serve para produção | Docs ruins, bugs | 2023 | Opinião da experiência dele |
| Detesta IDE; prefere linha de comando e NeoVim | Preferência pessoal inegociável | 2023 | Pessoal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Docker / Docker Compose | Ambiente reproduzível | Todo projeto | — | Linux nativo; Mac/Windows via VM (Docker Desktop, WSL2) | Atual |
| Podman | Alternativa ao Docker | Linux, WSL2 | — | Linux | Atual |
| Portainer, lazydocker | Gerenciar containers | Quando esquece comandos | — | Todos | Atual |
| NGINX (HAProxy, Envoy, Caddy) | Proxy reverso | Sempre com várias instâncias | — | Linux | Atual |
| Gatling | Teste de carga com relatórios | Medir antes de otimizar | — | JVM | Atual |
| Apache Bench, wrk, Vegeta | Teste de carga simples | Medições rápidas | — | Linux/macOS | Atual (k6 é outra opção comum [C]) |
| PostgreSQL + pg_trgm (GiST/GIN), JSON | Banco principal, busca parcial | Padrão | — | Todos | Atual |
| pgAdmin | Monitorar e administrar Postgres | Dev/staging | Exposto na internet | Container | Atual |
| Redis/Memcached, ElastiCache | Cache | Leituras caras repetidas | Por reflexo | — | Atual |
| RabbitMQ, Kafka, SQS | Filas com garantias | Escritas pesadas, eventos | — | — | Atual |
| Elasticsearch (ELK) | Busca full-text em escala | Quando o banco não dá conta | Dia 1 | — | Atual (OpenSearch também [C]) |
| Spring Initializr, Kotlin, Crystal/Lucky | Ecossistemas citados | — | — | — | Atuais |

## Receitas e comandos
```yaml
# Âncora YAML para duas instâncias iguais (rede bridge)
services:
  app1: &app
    build: .
    hostname: app1
    environment:
      DB_URL: "postgres://postgres:senha@postgres:5432/postgres"
      DB_POOL: 35
      CLUSTER_WORKERS: 5
    deploy:
      resources:
        limits: { cpus: '0.5', memory: '0.6GB' }
  app2:
    <<: *app
    hostname: app2
```
```sql
CREATE EXTENSION IF NOT EXISTS pg_trgm;
-- coluna gerada com nome || apelido || stack, depois:
CREATE INDEX IF NOT EXISTS idx_pessoas_searchable
  ON pessoas USING gist (searchable gist_trgm_ops (siglen='64'));
EXPLAIN ANALYZE SELECT * FROM pessoas WHERE searchable ILIKE '%foo%';
```
- Outros: `docker compose up -d`, `docker compose up --build`, `docker compose down --rmi all`, `docker ps`, `docker exec -it <container> psql -U postgres`, `curl http://localhost:9999/contagem-pessoas`, `grep "php" */README.*`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "deixa o sistema rápido", ele montaria um teste de carga, leria os percentis e só então decidiria entre otimizar código ou aumentar hardware. [A]
- Se o PM pedir Redis "por garantia", ele mediria primeiro; banco pequeno não precisa. [A]
- Se o PM pedir busca por trecho de nome, ele usaria coluna concatenada + índice de trigramas, deixando Elasticsearch para quando houver volume. [A]
- Se alguém propor "reescrever em outra linguagem", ele pediria os números primeiro. [A]
- Se o PM quiser acessar o banco de produção por interface web, ele permitiria só por rede privada e temporariamente. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** Compose em todo projeto, versões fixas, medir antes de otimizar, `EXPLAIN ANALYZE`, pool por medição, não expor banco.
- **Concordo em parte:** a classificação A/B mistura compilação nativa com JIT; o que importa para o PM é: a diferença de hardware entre elas existe, mas raramente é decisiva numa aplicação web.
- **Discordo / alternativa:** a explicação de percentis no vídeo está errada (ver Correções); use a definição correta ao interpretar relatórios.
- **Tensão com o #145:** aqui ele diz que o `Location` deve ter a URL completa; no #145 ele trocou para só o caminho por desempenho. A especificação HTTP atual aceita referência relativa; use o caminho. [C]

## Correções
| No original | Correto |
|---|---|
| p99 = "média do 1% mais lento"; p50 = "média da metade mais lenta"; p75 = "15% mais lentos" | p99 é o tempo abaixo do qual estão 99% das requisições; p50 é a mediana; p75 deixa 25% acima. Não são médias |
| `worker_processes auto` sobe 1,5× o número de CPUs | `auto` usa o número de núcleos de CPU disponíveis |
| Java/Kotlin/C#/Bun como "compilados em binário nativo" | JVM e .NET compilam para bytecode com JIT (nativo só com GraalVM/NativeAOT); Bun é runtime JavaScript (JavaScriptCore com JIT), da mesma família do Node |
| Toda linguagem da "categoria B" tem lock global de interpretador | Python (com GIL; opcional sem GIL desde 3.13) e Ruby (GVL) sim; Node tem um event loop single-thread; PHP roda processos isolados. O efeito prático (um pool por processo) é o mesmo |
| `docker compose up --force-build` | Não existe; use `--build` (e `--force-recreate` para recriar containers) |
| Imagens baixadas de "dockerio.com" | Docker Hub (`docker.io`) |
| Host mode "só funciona em Linux" | Era verdade em 2023; o Docker Desktop passou a suportar host networking (beta) em 2024. Conferir |
| "Gatling: evite Java 21" | Dica datada de 2023; versões atuais suportam Java 21 |

## Termos explicados para o PM
- **Dockerfile:** receita para montar a "caixa" da aplicação.
- **docker-compose:** arquivo que liga várias caixas (app, banco, cache) num único comando.
- **Proxy reverso:** porteiro que recebe todos os pedidos e distribui entre as instâncias.
- **Percentil (p95):** 95% dos pedidos responderam abaixo desse tempo.
- **EXPLAIN ANALYZE:** comando que mostra como o banco executou uma consulta e quanto levou.
- **Seq Scan × Index Scan:** ler a tabela inteira × ir direto pelo índice (como ler o livro todo × usar o índice remissivo).
- **Fuzz test:** teste com dados aleatórios e malformados.
- **Pool de conexões:** conjunto fixo de conexões com o banco reaproveitadas entre pedidos.

## Ligações
- [Akitando] #145 - 16 Linguagens em 16 Dias (parte 1): https://akitaonrails.com/2023/09/20/akitando-145-16-linguagens-em-16-dias-minha-saga-da-rinha-de-backend/
- [Akitando] #113 - Os 12 Fatores (Docker Compose em dev, limite de conexões): https://akitaonrails.com/2022/01/29/akitando-113-a-forma-ideal-de-projetos-web-os-12-fatores/
- [Akitando] #146 - Protegendo e Recuperando Dados (limpeza de imagens Docker): https://akitaonrails.com/2023/10/19/akitando-146-protegendo-e-recuperando-dados-perdidos-git-backup-btrfs/
