# [Akitando] #133 - Tornando sua App Web Mais Rápida! | 4 Técnicas de Otimização

- **Fonte:** https://akitaonrails.com/2022/12/12/akitando-133-tornando-sua-app-web-mais-rapida-4-tecnicas-de-otimizacao/
- **Data:** 12/12/2022 · **Tipo:** transcrição Akitando #133
- **Situação em 2026:** Atemporal · proxy reverso, vários processos, pool de conexões, cache, réplicas de leitura, jobs assíncronos, monitoramento e CDN continuam sendo o arroz com feijão de qualquer app web; mudaram alguns produtos (Heroku perdeu espaço, Rails 8 trouxe filas no próprio banco).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
App web rápido não vem de trocar de linguagem ou framework (ganho de 5-10%), mas de entender os limites físicos (CPU, conexões, tempo de resposta) e aplicar técnicas de alto impacto (cache, filas, réplicas, CDN) nos 20% medidos que causam 80% do problema.

## Quando a LLM deve consultar este cartão
- Colocar uma aplicação web em produção pela primeira vez (deploy, NGINX, HTTPS, quantos processos).
- App lento ou caindo com mais usuários; planejar Black Friday ou campanha.
- Escolher plano de banco de dados, tamanho de pool, quantidade de servidores/dynos/pods.
- Decidir se uma operação deve ser síncrona ou ir para fila (pagamento, e-mail, nota fiscal, ERP).
- Decidir entre SQL e NoSQL "porque escala".
- Gerar relatórios pesados sem derrubar o site.
- Servir imagens/CSS/JS (CDN).
- PM sugerindo reescrever em outra linguagem "para ficar mais rápido".

## Regras práticas
1. Nunca exponha o servidor do framework direto na internet nem rode com `sudo` na porta 80; coloque um proxy reverso (NGINX, HAProxy) na frente, que também termina o HTTPS. [A]
2. Em linguagens de script (Ruby, Python, PHP, JS), um processo usa ~1 núcleo: suba vários processos por máquina, em geral núcleos − 1, deixando folga para o SO. [A]
3. Faça a conta de vazão: 1000 ms ÷ tempo médio da requisição = requisições por segundo por processo (100 ms → 10 req/s). Multiplique por processos e máquinas. [A]
4. Use pool de conexões e calcule: máquinas × processos × pool = conexões no banco. O limite de conexões do plano importa mais que o espaço em disco. [A]
5. Se faltam conexões, aumente o plano ou use um gerenciador (pgbouncer) como paliativo; isso aumenta a espera, não a capacidade. [A]
6. Antes de mexer em infraestrutura, procure cache: páginas iguais para todos (home, listas) ou dados que mudam pouco. Use Memcached/Redis, compartilhado entre todos os servidores, com expiração. Pode dar ganhos de 5x a 10x. [A]
7. Cache não precisa de garantias ACID: se falhar, a aplicação recalcula. Por isso pode ser rápido e barato. [A]
8. Para a maioria (que não é unicórnio), Postgres + cache resolve; NoSQL só quando o perfil de dados pede (perder um registro não importa, consistência eventual aceitável). [A]
9. Relatórios pesados vão para uma réplica de leitura; escreva num banco principal único e leia de réplicas. Evite replicação bidirecional. [A]
10. Nunca chame serviço externo (pagamento, ERP, nota fiscal, e-mail) dentro da requisição do usuário: responda logo ("pedido recebido, confirmamos por e-mail"), jogue numa fila e processe com workers. [A]
11. Gere o número do pedido de forma independente do ID autoincremento da tabela quando a escrita vira gargalo. [A]
12. Use um serviço de fila de verdade (RabbitMQ, SQS, Kafka) para garantia de entrega; não crie fila numa tabela do banco que você está tentando aliviar. [A] (Ver ressalva sobre Rails 8 na leitura crítica. [C])
13. Workers também consomem conexões do banco; balanceie web × workers dentro do orçamento, "como distribuir pontos num RPG". [A]
14. Não otimize no chute nem pela média: instale monitoramento em produção (New Relic, Scout) e ataque os piores ofensores; meça antes e depois. [A]
15. Sirva assets por CDN usando helpers do framework, nunca URLs fixas no HTML. [A]
16. Aprenda SQL e índices; framework que esconde SQL não te livra de SQL mal feito. [A]
17. Se o app não paga a própria infraestrutura, o problema é o negócio, não o custo da máquina. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Trocar linguagem/framework dá 5-10%; cache e filas dão 5-10x | Ordem de grandeza dos ganhos | Sempre | Sim |
| "Banco relacional não escala" é desconhecimento | Réplicas de leitura resolvem para quase todos | 2022 | Sim |
| Heroku é o melhor lugar para começar | Simplicidade, balanceador transparente | 2022 | Em parte: Heroku perdeu espaço; Render, Fly.io, Railway ou Kamal em VPS são alternativas [C] |
| New Relic é a melhor ferramenta de monitoramento | Raio X por controller/query | 2022 | Em parte: continua boa; Datadog, Sentry, AppSignal, Grafana + OpenTelemetry também [C] |
| Não use tabela do banco como fila | Contradiz o objetivo de aliviar o banco | 2022 | Em parte: Rails 8 (2024) adotou Solid Queue no banco com `SKIP LOCKED`; para volume pequeno/médio funciona bem e simplifica. Em escala alta, a regra dele vale [C] |
| Redis não é fila "de verdade" | Faltam garantias de entrega | 2022 | Em parte: Redis Streams e Sidekiq são usados em produção há anos; depende do risco de perder job [C] |
| Média de tempo esconde os problemas | Páginas variam 10x | Sempre | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| NGINX, HAProxy | Proxy reverso, balanceador, TLS | Todo deploy | — | Linux | Atual (Caddy e Traefik também) [C] |
| Kubernetes Ingress | Proxy reverso no k8s | Infra k8s | App pequeno | k8s | Atual; o projeto ingress-nginx foi aposentado, migrar para Gateway API/outros controladores; precisa conferir [C] |
| Heroku (dynos) + calculadora Judoscale | PaaS e cálculo de conexões | Começar | Custo em escala | Nuvem | Datado |
| Postgres, MySQL, SQL Server, Oracle | Banco relacional (ACID) | Padrão | — | — | Atual |
| pgbouncer | Gerenciar conexões do Postgres | Muitas conexões | Como solução definitiva | Linux | Atual |
| AWS RDS / Heroku Postgres (réplicas) | Banco gerenciado | Produção | — | Nuvem | Atual |
| Memcached, Redis | Cache em memória | Sempre que houver dado repetido | Dado que não pode se perder | — | Atual (Valkey é fork aberto do Redis) [C] |
| MongoDB, Cassandra | NoSQL | Escrita massiva, consistência eventual | Pagamentos | — | Atual |
| RabbitMQ, Kafka, ActiveMQ, AWS SQS | Filas / mensageria | Jobs assíncronos | — | — | Atual |
| ActiveJob (Rails), Bull (Node), Laravel Queues, Spring + Kafka | Workers no framework | Jobs | — | — | Atual (Bull → BullMQ) [C] |
| New Relic APM, Scout | Monitoramento em produção | Sempre | — | — | Atual |
| CloudFront, Azure CDN, Fastly | CDN | Assets e conteúdo estático | — | — | Atual (Cloudflare também) [C] |
| express-cdn / helpers de asset | Reescrever URL para CDN | Front-end | URL fixa | Node/EJS | Biblioteca antiga; frameworks atuais têm `asset_host` equivalente [C] |
| Puma, Tomcat, Cowboy | Servidores de app | Atrás do proxy | Expostos direto | — | Atual |
| WebSockets | Notificar navegador sem prender requisição | Filas de espera, status | — | — | Atual |

## Receitas e comandos
- Subir em desenvolvimento: `rails server`, `python manage.py runserver`, `npm run dev`, `php artisan serve`, `./gradlew bootRun`, `mix phx.server`. Em produção, nunca só isso. [A]
- Lógica de cache (pseudocódigo):
```
html = cache.get("homepage")
if html is None:
    produtos = db.query("SELECT ... LIMIT 20")
    html = render(produtos)
    cache.set("homepage", html, expires_in=5min)
return html
```
- Conta de conexões: dynos × processos × pool. Ex.: 13 × 3 × 5 = 195 > 120 do plano básico. [A, corrigido]
- Checkout assíncrono: gerar número único → enfileirar pedido → responder "recebido" → worker cobra, grava e envia e-mail. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM disser "o site está lento, vamos reescrever em Go/Rust", ele mediria primeiro e aplicaria cache/fila nos ofensores; reescrever dá pouco. [A]
- Se o PM pedir integração de pagamento, ERP ou nota fiscal no checkout, ele faria por fila e worker, avisando o usuário depois. [A]
- Se o PM pedir relatório gerencial pesado, ele rodaria numa réplica de leitura. [A]
- Se o PM perguntar "Mongo ou Postgres?", Postgres + Redis, salvo dado que tolera perda (analytics, telemetria). [A]
- Se o PM planejar Black Friday, ele calcularia req/s, processos, conexões e o plano de banco, e colocaria fila de espera na frente. [A]
- Se o PM quiser otimizar algo "que parece lento", ele pediria os números do monitoramento primeiro. [A]
- Se o front-end tiver URLs de imagem fixas, ele exigiria helpers de asset antes do primeiro deploy. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** praticamente tudo. É o checklist certo de produção e envelhece pouco.
- **Concordo em parte:** "fila no banco é erro". Para o tamanho dos projetos do PM (pequenos e médios), Solid Queue / `SKIP LOCKED` no Postgres elimina um serviço a mais (Redis/RabbitMQ) e é aceitável; quando a escrita no banco virar gargalo, separa-se. Ganha simplicidade; perde isolamento.
- **Concordo em parte:** Heroku como ponto de partida. Em 2026 há PaaS mais baratos e o próprio ecossistema Rails empurra Kamal em VPS. O raciocínio de dynos × processos × pool é idêntico.
- **Complemento:** para cache de páginas inteiras, um cache HTTP na borda (CDN com `Cache-Control`) pode tirar a carga até do app, não só do banco.
- **Complemento:** filas exigem jobs idempotentes (rodar duas vezes não cobra duas vezes), porque a maioria dos sistemas entrega "pelo menos uma vez".

## Correções
| No original | Correto |
|---|---|
| "13 dynos, com 5 threads cada, com pool de 5 conexões, 13 × 5 × 5 = 195" | O cálculo é 13 dynos × 3 processos × 5 conexões = 195 (13 × 5 × 5 daria 325) |
| 400 req/s ÷ 30 req/s por dyno = "13 dynos" | 13,3 → arredonde para cima: 14 dynos |
| "Soluções exotéricas de NoSQL" | Esotéricas (digitação) |
| Kafka como fila com garantia de "não duplicar" | Kafka é um log distribuído; por padrão entrega "pelo menos uma vez"; exatamente uma vez exige configuração específica [C] |
| Bancos relacionais têm "leitura rápida e escrita lenta" por causa do ACID | Generalização; o custo de escrita vem de durabilidade, índices e travas, e varia muito com o caso [C] |

## Termos explicados para o PM
- **Proxy reverso / balanceador:** porteiro na frente dos servidores que reparte as visitas entre eles.
- **Throughput (vazão):** quantas requisições por segundo o sistema aguenta.
- **Escala vertical / horizontal:** máquina maior / mais máquinas.
- **Pool de conexões:** um grupo fixo de "linhas" abertas com o banco, reaproveitadas por todos.
- **pgbouncer:** sala de espera para quem quer falar com o banco quando as linhas estão ocupadas.
- **Cache:** guardar a última resposta para não refazer o trabalho.
- **ACID:** garantias de que gravou certo, inteiro e para sempre.
- **Réplica de leitura:** cópia do banco, alguns segundos atrasada, só para consultas.
- **Fila / worker:** lista de tarefas para depois e o programa que as executa.
- **Job assíncrono:** tarefa feita "por trás", sem o usuário esperar.
- **APM (New Relic):** raio X que mostra qual parte do sistema está lenta.
- **CDN:** rede de servidores pelo mundo que entrega imagens e arquivos perto do usuário.
- **Dyno / droplet / pod:** nomes que cada nuvem dá para o "contêiner" onde o app roda.

## Ligações
- [Akitando] #124 - Sockets, Cliente, Servidor e a Web: https://akitaonrails.com/2022/08/04/akitando-124-como-funciona-sockets-cliente-servidor-e-a-web-introducao-a-redes-parte-4/
- [Akitando] #143 - Discutindo sobre Banco de Dados: https://akitaonrails.com/2023/07/22/akitando-143-discutindo-sobre-banco-de-dados-dos-primordios-a-big-data/
- [Akitando] #123 - Como sua Internet Funciona (DNS com vários IPs): https://akitaonrails.com/2022/07/23/akitando-123-como-sua-internet-funciona-introducao-a-redes-parte-3/
