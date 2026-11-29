# Soluções para um Mundo Assíncrono/Concorrente

- **Fonte:** https://akitaonrails.com/2013/12/23/solucoes-para-um-mundo-assincrono-concorrente/
- **Data:** 23/12/2013 · **Tipo:** post (opinião fundamentada)
- **Situação em 2026:** Datado · o raciocínio (separar I/O-bound de CPU-bound, jogar trabalho pesado para fila, comprar serviço antes de construir) segue válido; várias ferramentas citadas morreram ou mudaram, e o próprio Akita adotou Elixir dois anos depois.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para 90% das aplicações web, concorrência e I/O assíncrono não exigem trocar Ruby/Rails por Node, Go ou Elixir: jogue o trabalho pesado para jobs em background, contrate serviços prontos para conexões em tempo real e só pense em mudar de runtime nos casos excepcionais.

## Quando a LLM deve consultar este cartão
- O PM sugere trocar de linguagem/framework "para escalar".
- Uma requisição web está lenta (gera PDF, processa imagem, chama API externa, monta relatório).
- Precisar de chat, notificações em tempo real ou WebSockets.
- Decidir entre construir infraestrutura própria ou usar serviço gerenciado.

## Regras práticas
1. Antes de otimizar, classifique o gargalo: I/O-bound (espera banco, rede, disco) ou CPU-bound (processamento). Raramente é só um, mas descubra o principal. [A]
2. CPU-bound só se resolve com CPU mais rápida ou mais CPUs em paralelo (multithread ou multiprocesso). [A]
3. I/O assíncrono é recurso do sistema operacional (epoll no Linux); Ruby, Python, Java e Node usam o mesmo mecanismo. Não troque de linguagem achando que ela "tem" I/O assíncrono exclusivo. [A]
4. Tire da requisição tudo que é pesado: imagens, processamento de dados, chamadas a web services, relatórios, indexação. Grave a tarefa numa fila e deixe workers executarem. Isso corta segundos da resposta. [A]
5. Para conexões persistentes em massa (chat, notificações, tempo real), contrate um serviço (Pusher, PubNub) em vez de montar servidor Node próprio. [A] Hoje, no Rails, Action Cable/Turbo Streams também resolve casos médios sem serviço externo. [C]
6. Antes de construir infraestrutura do zero, procure o serviço gerenciado da nuvem (fila, e-mail, banco, cache). [A]
7. Só considere arquitetura especial se você lida com centenas de milhares de conexões simultâneas ou bilhões de requisições/mês. Senão, você é "a maioria de nós". [A]
8. Desconfie de novidades que são "soluções procurando um problema". [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| 90% dos devs web não precisam de Node/Go/Elixir para concorrência | Jobs + serviços resolvem | 2013 | Em parte; vale como regra de partida [C] |
| Segundo passo, se preciso: migrar para JRuby | Threads reais na JVM | 2013 | Datado: com YJIT, Ractors e fibras no Ruby 3, JRuby é menos necessário [C] |
| Use AWS SQS se quiser fila realmente robusta | Serviço gerenciado | 2013 | Sim |
| Node.js serve principalmente para WebSockets | I/O assíncrono em conexões longas | 2013 | Simplificação; Node virou plataforma geral [C] |
| Ecossistema Rails já resolveu deploy, CI, padrões | Maturidade | 2013 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Sidekiq | Jobs em background no Ruby | Sempre que houver trabalho pesado fora da requisição | — | Ruby + Redis | Atual (Rails 8 também traz Solid Queue) [C] |
| Celluloid | Actors em Ruby | — | Hoje | Ruby | Abandonado; Sidekiq deixou de usá-lo em 2015 [C] |
| AWS SQS | Fila gerenciada | Robustez sem operar servidor | — | AWS | Atual |
| JRuby | Ruby na JVM com threads reais | CPU-bound pesado em Ruby | Projetos comuns | JVM | Atual, mas nicho [C] |
| Node.js + socket.io | WebSockets | Tempo real | — | Qualquer | Atual |
| Pusher, PubNub | Tempo real como serviço | Chat/notificações sem operar servidor | Custo alto em escala [C] | SaaS | Atuais |
| Realtime.co | Mensageria em tempo real | — | — | SaaS | Precisa conferir; provavelmente descontinuado [C] |
| epoll | I/O assíncrono no Linux | Base de tudo | — | Linux (kqueue no BSD/macOS, IOCP no Windows) [C] | Atual (io_uring é o mais novo) [C] |
| Heroku (worker dynos), Elastic Beanstalk, OpsWorks, RDS, SES, DynamoDB, ElastiCache | Infra gerenciada | Projeto pequeno/médio | — | Nuvem | OpsWorks foi descontinuado pela AWS em 2024 [C]; demais atuais |

## Como o Akita decidiria (heurísticas)
- Se o PM disser "o site trava quando gera relatório", ele colocaria a geração num job em background e avisaria o usuário quando ficar pronto. [A]
- Se o PM quiser chat ou notificação em tempo real num produto pequeno, ele contrataria um serviço em vez de montar servidor próprio. [A]
- Se o PM quiser trocar Rails por linguagem "mais escalável" sem números de tráfego, ele diria que é desnecessário. [A, 2013] Mas veja a evolução: em 2015 ele defendeu Elixir para casos de concorrência real. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** classificar o gargalo; background jobs; serviço gerenciado antes de construir.
- **Concordo em parte:** "solução procurando problema": Elixir/Phoenix e Go provaram valor em tempo real e infraestrutura; o próprio Akita se converteu ao Elixir em 2015.
- **Discordo / alternativa:** em 2026, terceirizar WebSockets nem sempre compensa: Action Cable, Phoenix Channels ou AnyCable atendem dezenas de milhares de conexões com custo previsível. Ganha controle e custo; perde simplicidade operacional. [C]

## Termos explicados para o PM
- **I/O-bound:** o programa passa a maior parte do tempo esperando algo (banco, rede).
- **CPU-bound:** o programa passa a maior parte do tempo calculando.
- **Throughput:** quantos pedidos o servidor atende por unidade de tempo.
- **Job em background / worker:** tarefa anotada numa fila e executada por outro processo, sem o usuário esperar.
- **Actor model:** modelo em que "atores" isolados trocam mensagens em vez de dividir memória.
- **WebSocket:** conexão que fica aberta entre navegador e servidor para mandar dados nos dois sentidos.

## Ligações
- Conversando com Blaine Cook (Twitter): https://akitaonrails.com/2008/06/17/conversando-com-blaine-cook-twitter/
- [Small Bites] Tirando Proveito de Threads em Ruby: https://akitaonrails.com/2014/07/15/small-bites-tirando-proveito-de-threads-em-ruby/
- O Obrigatório "Por Que Elixir?": https://akitaonrails.com/2015/12/01/o-obrigatorio-por-que-elixir-visao-pessoal/
- Akitando #43/#44 - Concorrência e Paralelismo
