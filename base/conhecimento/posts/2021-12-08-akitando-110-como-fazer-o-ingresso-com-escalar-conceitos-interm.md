# [Akitando] #110 - Como fazer o Ingresso.com escalar? | Conceitos Intermediários de Web

- **Fonte:** https://akitaonrails.com/2021/12/08/akitando-110-como-fazer-o-ingresso-com-escalar-conceitos-intermediarios-de-web/ · vídeo https://www.youtube.com/watch?v=0TMr8rsmU-k
- **Data:** 08/12/2021 · **Tipo:** transcrição Akitando #110
- **Situação em 2026:** Atemporal · Cache, CDN, filas com workers, servidores descartáveis (shared nothing), sala de espera e "medir antes de otimizar" são a base de qualquer sistema web que precisa aguentar pico.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Escalar um site com pico de acesso não depende de trocar linguagem, framework ou banco: depende de arquitetura (cache, CDN, filas com workers, servidores web descartáveis, sala de espera para o gargalo que você não controla), aplicada aos poucos, guiada por métricas e protegida por testes.

## Quando a LLM deve consultar este cartão
- **Sistema que terá pico de acesso** (abertura de vendas, inscrições, prazo final de envio de propostas comerciais, divulgação de resultado).
- Integração com serviço externo lento ou instável (gateway de pagamento, sistema legado, API de governo).
- Site lento: decidir o que otimizar primeiro.
- Pagamentos e pedidos com status (máquina de estados, conciliação).
- Relatórios pesados que travam o sistema.
- Escolher entre SQL e NoSQL.
- Proposta de "reescrever em outra linguagem para ficar rápido".

## Regras práticas
1. **Meça antes de otimizar.** Instale APM/métricas (New Relic ou equivalente), espere alguns dias, ataque os 3 maiores ofensores. Otimizar no chute é perda de tempo. [A]
2. **Tenha testes antes de mudar arquitetura ou otimizar.** Você vai introduzir bugs; sem testes, uma "melhora" pode ser só código que parou de rodar. [A]
3. O primeiro suspeito de lentidão é índice faltando no banco; resolve muito sem mudar código. [A]
4. **Cache:** páginas iguais para todos (home, lista de produtos) vão para cache com tempo de vida (TTL, ex.: 5 min). Não se preocupe em "apagar cache"; deixe expirar. Estude cache HTTP condicional (304 Not Modified). [A]
5. **CDN** para arquivos estáticos (CSS, JS, imagens): tira peso do servidor. [A]
6. Banco, cache e aplicação em servidores separados; banco e Redis como serviço gerenciado (RDS, ElastiCache) em vez de instalados à mão. [A]
7. **Operação lenta ou externa (pagamento, e-mail, relatório) vai para fila com worker** (job persistido), não para `async/await` solto no servidor web. Se o servidor cair, o job continua registrado e é reprocessado. [A]
8. **Servidores web devem poder morrer a qualquer momento** (shared nothing): nada de arquivo local nem estado importante em memória; arquivos vão para armazenamento externo (S3), sessão/estado para Redis ou banco. [A]
9. Pedidos e pagamentos são **máquina de estados** (pendente → aguardando confirmação → confirmado/rejeitado), com transições registradas. Nunca prenda a página de confirmação à chamada síncrona do gateway. [A]
10. **Para gargalo que você não controla, crie sala de espera**: token por ordem de chegada, página de espera leve e cacheada com estimativa de tempo, um "bouncer" que libera N pessoas por vez para a zona protegida, número de tokens igual à capacidade (ajustável com overbooking). [A]
11. Torne escalável o que é seu; controle o acesso ao que não é seu. [A]
12. **SQL por padrão.** NoSQL só com justificativa forte e números; relatórios e auditoria pedem SQL. Time series para dados de sensores, agregando depois em SQL. [A]
13. Relatórios pesados: rode numa réplica de leitura, gere via job e guarde o arquivo em cache para o próximo pedido. [A]
14. Não implemente tudo no dia 1: comece simples e acrescente cache, filas, sala de espera conforme a escala justificar. Mas uma empresa grande e antiga não tem desculpa para não ter feito. [A]
15. Use WAF e proteção DDoS (Cloudflare, AWS Shield/WAF) contra robôs e cambistas. [A]
16. Mensagem de erro deve dizer a verdade; "verifique sua conexão" quando o servidor caiu é desrespeito ao usuário. [D]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Linguagem/framework não teriam evitado a queda | O tempo está em rede e serviços externos | 2021 | Sim |
| Trocar MySQL por MongoDB é "girar parafuso com martelo" | NoSQL não resolve gargalo de arquitetura | 2021 | Sim |
| Filas e cache resolvem 80% dos problemas de escala | Experiência | 2021 | Sim |
| Redis é o único NoSQL que a maioria dos projetos realmente usa | Fila, cache, memória compartilhada | 2021 | Em parte: Rails 8 (2024) passou a usar o próprio banco para filas e cache (Solid Queue/Cache), dispensando Redis em apps pequenos/médios [C] |
| Prefere PostgreSQL | — | 2021 | Sim |
| Gosta de Cloudflare | DDoS e robôs | 2021 | Sim |
| Iniciante deveria fazer um mini Ingresso.com em 1-2 semanas | Definição dele de "iniciante" (já empregável) | 2021 | Opinião |
| Página de recuperar senha quebrada = feito por amador | Há bibliotecas prontas | 2021 | Sim |
| Meia-entrada é "relíquia que não faz sentido" | — | 2021 | Opinião política, fora do escopo técnico |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| NGINX | Servidor web, proxy reverso, load balancer | Sempre na frente da app | — | Linux | Atual |
| Django, Laravel, Rails, Express, Spring | Frameworks web | Qualquer; escolha não decide a escala | — | — | Atuais |
| MySQL / PostgreSQL | Banco relacional | Padrão | — | — | Atuais (PostgreSQL preferido dele) |
| Redis / Memcached | Cache, fila, pub/sub, memória compartilhada | Cache e filas | Como banco principal | Linux / gerenciado | Redis mudou licença (2024) e voltou a ter opção aberta (AGPL, 2025); Valkey é o fork aberto [C] |
| ActiveJob, Bull, Celery, Rqueue, Laravel Queues | Filas de jobs | Tarefas lentas/externas | — | Rails / Node / Django / Spring / Laravel | Bull → BullMQ; Rails 8 tem Solid Queue [C] |
| Akamai, CloudFront, Cloudflare | CDN | Arquivos estáticos, cache de borda | — | — | Atuais |
| AWS Lambda, API Gateway, DynamoDB | Sala de espera serverless (artigo SeatGeek) | Picos extremos | Sem conhecer DynamoDB | AWS | Atuais; Cloudflare tem produto "Waiting Room" pronto [C] |
| AWS RDS, ElastiCache, S3, Glacier, Redshift | Serviços gerenciados | Produção | — | AWS | Atuais |
| AWS Shield / WAF, Cloudflare | Proteção contra DDoS e robôs | Vendas concorridas | — | — | Atuais |
| New Relic | APM (métricas de desempenho) | Antes de otimizar | — | — | Atual (alternativas: Datadog, Sentry, OpenTelemetry) [C] |
| Heroku, Elastic Beanstalk, CloudFormation, Kubernetes | Deploy elástico | Conforme escala | Kubernetes em projeto pequeno [C] | — | Heroku perdeu espaço; Fly.io, Render, Kamal são opções [C] |

## Receitas e comandos
Fluxo da sala de espera (sem código, independe de linguagem): [A]
1. Usuário entra na página de espera (cacheada) → recebe token único ligado à sessão (guardado em Redis/DynamoDB).
2. Tokens limitados à capacidade (+ overbooking calibrado).
3. Página mostra estimativa ("cerca de X minutos").
4. Bouncer (worker) libera lotes para a página de escolha de assento conforme vagas abrem.
5. Sem tokens: avisa na hora e sugere outra sala/data.

Conta do exemplo: requisição de 100 ms (10 rede ida + 5 NGINX + 20 framework + 30 banco + 25 template + 10 rede volta) → com cache de página ≈ 35 ms. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM disser "o site vai ter pico no dia X", ele planejaria cache, CDN, filas e, se houver recurso externo limitado, sala de espera, e testaria carga antes. [A/D]
- Se o PM sugerir trocar de linguagem/banco para resolver lentidão, ele pediria métricas primeiro e apostaria em índice, cache e fila. [A]
- Se houver integração com pagamento, ele modelaria o pedido como máquina de estados e processaria o pagamento num job. [A]
- Se o PM pedir um relatório pesado, ele faria em job, numa réplica, e guardaria o resultado. [A]
- Se alguém propuser NoSQL "porque escala", ele exigiria justificativa com números. [A]
- Se o projeto for pequeno e novo, ele não montaria toda essa arquitetura no dia 1. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** praticamente tudo; é o cartão mais aplicável do lote.
- **Concordo em parte:** "jobs vão no Redis". Em 2026, para projetos pequenos e médios, filas no próprio PostgreSQL (Solid Queue no Rails, `pg-boss`, `SKIP LOCKED`) evitam uma peça a mais; Redis entra quando o volume justificar. [C]
- **Complemento:** para o PM, antes de um evento de pico, faça teste de carga (k6, Locust) para descobrir o limite real em vez de supor. [C]
- **Complemento:** serviços prontos de sala de espera (Cloudflare Waiting Room, Queue-it) podem resolver sem desenvolvimento próprio. [C]

## Correções
| No original | Correto |
|---|---|
| "25 segundos pra montar o HTML" | 25 milissegundos |
| De 100 ms para 35 ms é "quase 60%" de redução | 65% |
| "você só vai impactar 2/3 do tempo se trocar" o framework | Pelos números dele, o framework (rota + template) é 45 ms de 100; o resto é rede e banco |
| Redis persiste e "não perde dados como Memcached" | Redis pode persistir (RDB/AOF), mas dependendo da configuração ainda perde as últimas escritas numa queda |
| ElasticCache | Amazon ElastiCache |

## Termos explicados para o PM
- **Cache / TTL:** guardar uma resposta pronta por um tempo (TTL = tempo de vida) para não recalcular.
- **CDN:** rede de servidores espalhados que entrega imagens e arquivos perto do usuário.
- **Proxy reverso / load balancer:** porteiro que recebe as requisições e distribui entre servidores.
- **Fila / job / worker:** lista de tarefas pendentes, a tarefa, e o "funcionário" que a executa em segundo plano.
- **Shared nothing:** cada servidor web não guarda nada importante; pode ser desligado sem perda.
- **Timeout:** tempo máximo de espera antes de desistir.
- **Erro 500:** erro interno do servidor.
- **Sala de espera / bouncer:** fila virtual com senha e um controlador que deixa entrar aos poucos.
- **Réplica de leitura:** cópia do banco usada só para consultas pesadas.
- **APM:** ferramenta que mede o tempo de cada parte do sistema em produção.
- **WAF / DDoS:** firewall de aplicação / ataque de excesso de acessos.

## Ligações
- Akitando #94 (filas e estruturas de dados): https://akitaonrails.com/2021/03/22/akitando-94-o-que-vem-depois-do-hello-world-consertando-meu-c/
- Akitando #95 (índices de banco): https://akitaonrails.com/2021/04/06/akitando-95-arvores-o-comeco-de-tudo/
- Akitando #86 (máquinas de estado): https://akitaonrails.com/2020/10/23/akitando-86-o-computador-de-turing-e-von-neumann-por-que-calculadoras-nao-sao-computadores/
- Akitando #118 (banco de dados por dentro): https://akitaonrails.com/2022/05/09/akitando-118-fiz-um-servidor-de-sql-entendendo-banco-de-dados/
- Mencionados, fora do lote: episódio sobre NoSQL e "Conhecimento Básico para Iniciantes" (conferir títulos no catálogo).
