# [Akitando] #145 - 16 Linguagens em 16 Dias: Minha Saga da Rinha de Backend

- **Fonte:** https://akitaonrails.com/2023/09/20/akitando-145-16-linguagens-em-16-dias-minha-saga-da-rinha-de-backend/ · vídeo https://www.youtube.com/watch?v=EifK2a_5K_U
- **Data:** 20/09/2023 · **Tipo:** transcrição Akitando #145 (análise / benchmark)
- **Situação em 2026:** Atemporal nas lições (medir antes de otimizar, controlar a vazão, não pôr cache por reflexo, ranking de linguagem não prova nada) · detalhes de versões (Bun 1.0, Lean 4 "experimental", Zig instável) são de 2023.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Na Rinha de Backend 2023, o gargalo não era a linguagem, o Postgres nem o NGINX: era fluxo de E/S (portas de entrada grandes demais, pools de conexão exagerados, rede bridge do Docker, cache inútil); corrigindo isso, Ruby, Node, PHP, Python, Java, Crystal, Go e Rust chegaram todos ao máximo do teste.

## Quando a LLM deve consultar este cartão
- O PM perguntar "qual linguagem é mais rápida?" ou "vamos reescrever em Rust/Go?".
- Otimizar uma API lenta ou que perde requisições sob carga.
- Configurar NGINX, pool de conexões do Postgres e recursos no Docker Compose.
- Decidir se adiciona Redis/cache ou fila.
- Ler e interpretar rankings e benchmarks.
- Implementar busca por texto parcial (LIKE) no Postgres.

## Regras práticas
1. Nunca conclua "a linguagem é ruim". Primeiro suponha que você está fazendo algo errado e investigue. [A]
2. Meça antes de otimizar. Cache e fila não aceleram tudo automaticamente; também custam CPU e RAM. Neste caso, tirar o Redis deixou mais rápido. "Otimização prematura é a raiz de todo mal." [A]
3. Para achar o gargalo, reduza o endpoint ao mínimo (devolver uma constante), meça a velocidade máxima, e vá recolocando uma linha por vez, medindo a cada passo. [A]
4. Controle a vazão: não abra a "porta" (conexões do NGINX) ao máximo. Algo perto de 1.000 (ou menos, ex.: 256) organiza a fila; abrir 10.000-20.000 só amontoa requisições. [A]
5. Pool de conexões do banco pequeno e proporcional à CPU (ex.: 30-50 no total), não centenas: cada conexão do Postgres é um processo de ~2-3 MB e disputa a mesma CPU. [A]
6. Confira se a configuração foi mesmo carregada (ex.: `postgresql.conf` montado sem `-c config_file=...` é ignorado e o limite fica em 100). Um erro leva a compensações erradas em outro lugar. [A]
7. Rede do Docker em modo bridge custa caro sob carga; `network_mode: host` eliminou as perdas no teste. [A] Em produção isso reduz o isolamento; use com critério. [C]
8. Gere a chave primária (UUID) na aplicação: dispensa esperar o banco e permite gravar em paralelo em outros lugares. [A]
9. Busca em várias colunas com `LIKE '%termo%' OR ...` é o pior jeito; concatene os campos numa coluna no insert e indexe com trigramas (`pg_trgm`) usando GiST (neste caso melhor que GIN). [A]
10. Agrupe inserts (bulk insert) quando há muitas gravações pequenas. [A]
11. Valide na aplicação antes de inserir (é mais barato que deixar o banco rejeitar); para datas, um parse simples basta, regex é mais lento. [A]
12. Em `Location`, devolva só o caminho (`/pessoas/id`), não a URL completa. [A]
13. Linguagens com threads/forks precisam de mais conexões de banco que as com fibers/event loop; reserve RAM para o banco (menos de ~500 MB é inviável com 100 conexões). [A]
14. Truques de competição (sem logs, sem mensagens de erro, tudo num arquivo) não valem para produção; em projeto real, erros e logs completos importam. [A]
15. Testes de aceitação teriam pego vários bugs de validação dos finalistas; compilar e ter tipos não basta. [A]
16. Se der erro estranho de memória no Erlang/Elixir em container, limite as portas: `ERL_MAX_PORTS=2048` (o Arch tem ulimit alto e o Erlang pré-aloca). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Ranking da rinha não diz que linguagem é melhor | Ajustes de infraestrutura igualaram quase todas | 2023 | Sim |
| Rust e Go têm mais velocidade bruta (respostas em microssegundos) | Chegaram ao máximo mesmo com rede bridge | 2023 | Sim |
| Reescrever em Go/Rust não resolve se você não sabe por que estava lento | O erro se repete na nova linguagem | 2023 | Sim |
| Para web comum, compensar com servidor maior sai mais barato que contratar especialista em Rust | Escassez e custo de programadores de baixo nível | 2023 | Sim (com LLMs, a barreira de Rust caiu um pouco [C]) |
| Zig e V são promissores mas instáveis; Nim decepcionou | Ferramental imaturo, docs fracas | 2023 | Conferir; Zig evoluiu mas ainda não é 1.0 até onde sei [C] |
| NATS deveria ser mais usado como alternativa a Redis para fila/cache | Mais confiável | 2023 | Opinião válida [D] |
| Bom desenvolvedor é "promíscuo" com linguagens; a 2ª, 3ª linguagem se aprende em dias | Ele mexeu em 16 em 16 dias | 2023 | Sim |
| Saber tecnologias difíceis torna você raro e bem pago | Oferta e demanda | 2023 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Gatling | Teste de carga | Medir vazão e perdas | — | JVM | Atual |
| NGINX | Balanceador / proxy reverso | Na frente das instâncias | Com conexões sem limite | Linux | Atual |
| Postgres + `pg_trgm` (GiST) | Banco e busca por trechos de texto | Busca "contém" | — | Linux | Atual |
| Docker Compose / Podman | Orquestrar serviços locais | Dev e testes | `network_mode: host` sem pensar em isolamento | Linux (host mode só no Linux [C]) | Atual |
| Redis, NATS | Cache, filas | Quando medido que ajuda | Por reflexo | — | Atual |
| Sidekiq | Jobs em Ruby | Trabalho assíncrono real | Quando a gravação é rápida | Ruby | Atual |
| Rust (Actix, Axum, Tokio), Go (Fiber, Gin), C# (.NET 8) | Linguagens dos primeiros lugares | Performance bruta | App comercial comum, se a equipe não domina | — | Atual |
| Crystal (Lucky), Ruby/Rails, Node (Express, cluster), Bun, PHP (Swoole, Hyperf), Python (Sanic), Java/Kotlin (Quarkus, Vert.x, Spring), Elixir, Lean 4, V, Nim (Jester), C++ | Outras versões | — | — | — | Atuais; Nim decepcionou nele |
| moment.js | Datas em JS | — | Projetos novos (obsoleto) | Node/browser | Obsoleto; use date-fns ou `Date`/Temporal [C] |
| UNIX sockets | Comunicação local entre processos | Tudo na mesma máquina | Serviços em máquinas diferentes | Linux | Atual |

## Receitas e comandos
- Distribuição de recursos que ele sugeriu dentro de 1,5 CPU / 3 GB: NGINX ~0,15 CPU e 200 MB; Postgres ~0,75 CPU e ≥1,2 GB; o resto dividido entre as duas instâncias da aplicação; ajuste de 0,05 em 0,05 medindo. [A]
- Docker Compose: para usar um `postgresql.conf` próprio, monte o arquivo e passe `command: postgres -c config_file=/caminho/postgresql.conf`. [A ideia · C sintaxe]
- `erlang:system_info(port_limit).` no `erl` mostra o limite de portas; ajuste com `ERL_MAX_PORTS`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM disser "a API está lenta, vamos trocar de linguagem", ele mediria primeiro e procuraria os 20% de ajustes (configuração, índices, pool) que dão 80% do ganho. [A]
- Se o PM pedir "coloca um cache para ficar rápido", ele perguntaria se o dado se repete e mediria; cache em buscas aleatórias é inútil. [A]
- Se o sistema perder requisições sob pico, ele limitaria a entrada e reduziria o pool antes de aumentar recursos. [A]
- Se o PM citar um ranking de linguagens, ele explicaria que o resultado depende de configuração, bugs e sorte. [A]
- Se o PM precisar de busca "contém" em nomes, ele usaria índice de trigramas no Postgres antes de pensar em Elasticsearch. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** medir, simplificar, controlar vazão, pool pequeno, UUID na aplicação, trigramas, "linguagem não é desculpa".
- **Concordo em parte:** `network_mode: host` resolveu o teste, mas em produção (Kubernetes, nuvem) a rede é outra; a lição geral é "a camada de rede virtual também custa".
- **Concordo em parte:** "GiST melhor que GIN" vale para esse cenário de muitas escritas; para leitura pesada, GIN costuma ser mais rápido. Meça.
- **Discordo / alternativa:** nenhuma de fundo. Para o PM: escolha a linguagem pela produtividade da equipe; desempenho se resolve com engenharia.

## Correções
| No original | Correto |
|---|---|
| Lean 4 "criado em 2013" | O projeto Lean começou em 2013; o Lean 4 é a reescrita lançada por volta de 2021 |
| Framework Nim "Jesper" | Jester |
| Seasaw (balanceador) | Seesaw (do Google) |
| Posições trocadas: Lean em 5º e depois "quarto lugar"; Isadora em 4º e depois "6º" | Há inconsistência na narração; use a lista inicial (Lean em 5º, Isadora em 4º) |
| Máximo de 46.576 inserts, mas versões com bug "ultrapassam os 48 mil e quinhentos" | O teto citado é ~46,5 mil; o "48 mil" parece lapso. Versões acima de ~46,5 mil têm bug de validação |
| "Docker Composer" | Docker Compose |
| "workers do nginx" | Na prática ele ajusta `worker_connections` (conexões por worker) |

## Termos explicados para o PM
- **Teste de carga (stress test):** simulação de muitos usuários ao mesmo tempo para ver se o sistema aguenta.
- **Knockout / requisição perdida:** pedido que o sistema não conseguiu atender a tempo.
- **Vazão (throughput):** quantos pedidos o sistema atende por segundo.
- **Pool de conexões:** número fixo de "linhas abertas" com o banco, reutilizadas pelos pedidos (os "cozinheiros" da analogia).
- **I/O bound × CPU bound:** limitado por espera de entrada/saída (rede, disco) × limitado por cálculo.
- **Bulk insert:** gravar muitos registros de uma vez em vez de um por um.
- **Condição de corrida:** bug em que o resultado depende de qual tarefa termina primeiro.
- **Trigramas:** técnica que quebra textos em pedaços de 3 letras para buscar trechos rápido.

## Ligações
- [Akitando] #149 - Configurando Docker Compose, Postgres, com Testes de Carga (a explicação detalhada prometida aqui): https://akitaonrails.com/2023/12/16/akitando-149-configurando-docker-compose-postgres-com-testes-de-carga-parte-final-da-rinha-de-backend/
- [Akitando] #136 - Python? Java? Rust? Qual a Diferença?: https://akitaonrails.com/2023/01/18/akitando-136-python-java-rust-qual-a-diferenca-discutindo-linguagens/
- [Akitando] #113 - Os 12 Fatores (limite de conexões do banco): https://akitaonrails.com/2022/01/29/akitando-113-a-forma-ideal-de-projetos-web-os-12-fatores/
