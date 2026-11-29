# [Akitando] #44 - Concorrência e Paralelismo (Parte 2) | Entendendo Back-end para Iniciantes (Parte 4)

- **Fonte:** https://akitaonrails.com/2019/03/20/akitando-44-concorrencia-e-paralelismo-parte-2-entendendo-back-end-para-iniciantes-parte-4/ · vídeo https://www.youtube.com/watch?v=gYJSWs-gp1g
- **Data:** 20/03/2019 · **Tipo:** transcrição Akitando #44
- **Situação em 2026:** Atual em parte · os conceitos (IPC, pools e filas, fibras, green threads, atores, channels, promises, async/await) continuam a base; mas vários retratos mudaram: Go tem preempção desde 1.14 (2020), Java ganhou virtual threads (21, 2023), Python tem build sem GIL experimental (3.13, 2024), Rust estabilizou async/await (2019) e JavaScript tem workers.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O problema real da concorrência é coordenar, não disparar: entre processos use pipes, sockets e filas; dentro do processo prefira pools, filas e tasks a threads cruas; green threads com scheduler em user-land (Erlang, Go, Scala/Akka) são ordens de grandeza mais baratas que threads do sistema; e promises/async-await são só sintaxe para coordenar chamadas incertas.

## Quando a LLM deve consultar este cartão
- O PM quer "escalar igual ao WhatsApp/Netflix/Facebook".
- Escolher mecanismo de comunicação entre processos ou serviços (pipe, Unix socket, HTTP, Protobuf, fila).
- Decidir entre threads, pool de threads, background jobs, event loop, atores.
- Explicar callbacks, promises e async/await.

## Regras práticas
1. "Você não é o Netflix": não escolha tecnologia por palestra de big tech nem por números sem contexto; produto sem usuários não precisa de escala massiva. Fazer igual ao Facebook é possível se você pagar o que o Facebook pagou. [A]
2. O mais importante é a forma mais simples e barata de coordenar tarefas concorrentes. [A]
3. Para processos na mesma máquina, prefira Unix sockets (bidirecionais) a HTTP; HTTP local é "tiro de canhão para matar mosca". [A]
4. Protocolos binários (Protobuf) são mais compactos que texto; para o dia a dia, HTTP + gzip basta. [A]
5. Serialização/desserialização (marshalling) entre serviços é fonte comum de bugs; trate com cuidado e teste. [A]
6. Evite syscalls e criação de threads/processos em massa: cada uma custa memória, troca de contexto e salto de privilégio. [A]
7. Raramente use threads cruas; use pools, filas e tasks (ThreadPool, Parallel, GCD). [A]
8. Pools e filas são o conceito central (como caixas de banco e fila; pool de conexões do banco). [A]
9. Trabalho pesado vai para fila + workers (Sidekiq, Celery, RQ, Hangfire, JMS); serve na mesma máquina ou distribuído e alivia o event loop. [A]
10. Em event loop (Node, Twisted), uma computação longa trava tudo; use para muito I/O, não para cálculo. [A]
11. Prefira async/await ou fibras a "hadouken" de callbacks: o código fica sequencial e legível. [A]
12. Para concorrência que não pode derrubar o sistema, prefira atores que não compartilham memória (Erlang/Elixir, Akka); channels do Go podem trafegar ponteiros e trazem de volta os problemas de mutex. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Erlang/Elixir têm as melhores abstrações de concorrência | Atores isolados, scheduler preemptivo, supervisores | 2019 | Opinião forte, bem fundamentada |
| Schedulers em user-land são melhores que reactors | Reactor é para quem não tem threads livres | 2019 | Sim |
| JavaScript é uma das linguagens mais rudimentares em concorrência | Single-thread, só event loop | 2019 | Em parte; workers existem, mas o modelo principal é single-thread [C] |
| Decepcionado com Go por não esconder ponteiros nos channels | Volta o risco de race | 2019 | Opinião de design |
| Python/Ruby/PHP/Perl/JS são "essencialmente single-threaded" | GIL ou ausência de threads | 2019 | Mudando: Python sem GIL experimental; Ruby com Ractors [C] |
| VMs (JVM, BEAM) foram feitas para dominar a máquina e não reiniciar toda hora | Engenharia | 2019 | Sim, relevante para contêineres [D] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Pipes, named pipes (FIFO), sinais | IPC simples | Scripts, encadear comandos | Rede | Unix/Linux | Atuais |
| Unix sockets | IPC bidirecional local | Processos na mesma máquina | Entre máquinas | Unix/Linux (Windows 10+ também) [C] | Atual |
| Protobuf (gRPC) | Protocolo binário | Serviços internos de alto volume | APIs públicas simples | Qualquer | Atual |
| OpenMP / OpenMPI | Paralelismo em C/C++ | Computação científica | Web | Linux | Atuais |
| Sidekiq, Celery, RQ, Hangfire, Kue | Filas + workers | Background jobs | — | Ruby/Python/.NET/Node | Kue abandonado → BullMQ [C] |
| Akka | Atores na JVM | Times JVM | — | JVM | Licença comercial desde 2022; fork Apache Pekko [C] |
| Go (goroutines + channels) | Green threads | Serviços, CLI | — | Qualquer | Atual (preemptivo desde 1.14) [C] |
| Promises/A+, CompletableFuture, async/await | Coordenar chamadas incertas | Sempre que houver I/O assíncrono | — | JS, Java, C#, Python, Rust | Atuais |

## Receitas e comandos
```bash
curl -s http://exemplo.com | grep palavra   # pipe: STDOUT de um vira STDIN do outro
```

## Como o Akita decidiria (heurísticas)
- Se o PM pedir arquitetura "para milhões de usuários" antes de ter usuários, ele recusaria a premissa e faria o simples. [A]
- Se uma tarefa pesada travar a resposta, ele mandaria para fila + workers. [A]
- Se dois programas locais precisarem conversar, ele usaria Unix socket ou fila, não HTTP. [A]
- Se a LLM gerar callbacks aninhados, ele pediria async/await ou promises. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** coordenação é o problema; pools e filas; "você não é o Netflix".
- **Concordo em parte:** "Java não tem green threads": desde o Java 21 tem (virtual threads); "C# não tem scheduler user-land": o thread pool do .NET + async faz papel parecido. [C]
- **Discordo / alternativa:** dizer que reactors são "rudimentares" é forte; Node e asyncio atendem bem a maioria das aplicações de I/O. [C]

## Correções
| No original | Correto |
|---|---|
| "O scheduler de Go é cooperativo" | Desde Go 1.14 (2020) há preempção assíncrona [C] |
| "Pypi ou JRuby podem desligar o GIL" | PyPy tem GIL; quem não tem são Jython, IronPython e JRuby; Python 3.13 tem build experimental sem GIL [C] |
| "sudo libera mais system calls" | As syscalls são as mesmas; o kernel permite mais operações porque o processo roda como root [C] |
| Drivers rodam nos anéis 1 e 2 | No Linux e Windows, drivers rodam no anel 0; anéis 1–2 quase não são usados (o VirtualBox antigo usava anel 1 para o kernel convidado). No ARM, EL2 é o hipervisor e EL3 o monitor seguro [C] |
| "Igor Molnár" | Ingo Molnár [C] |
| "Sidekick" | Sidekiq |
| 10 mil threads = 10 GB | O tamanho de pilha reservado é virtual; o uso real costuma ser bem menor, mas threads seguem muito mais caras que processos Erlang [C] |
| JavaScript "não tem acesso a threads reais" | Tem Web Workers e worker_threads (Node 12+), sem memória compartilhada por padrão [C] |
| Deadlock num channel de Go "crasheia" | O runtime só aborta se **todas** as goroutines ficarem bloqueadas; deadlock parcial passa despercebido [C] |

## Termos explicados para o PM
- **IPC:** formas de programas separados conversarem.
- **Serialização:** transformar dados internos em texto/bytes para enviar e reconstruir do outro lado.
- **Pool:** número fixo de recursos reaproveitados (threads, conexões).
- **Green thread:** "thread" leve gerenciada pela linguagem, não pelo sistema operacional.
- **Ator:** unidade isolada que só conversa por mensagens.
- **Promise / async-await:** objeto que representa um resultado futuro / forma de escrever o código esperando esse resultado como se fosse sequencial.

## Ligações
- Akitando #43 - Concorrência e Paralelismo (Parte 1): https://akitaonrails.com/2019/03/13/akitando-43-concorrencia-e-paralelismo-parte-1-entendendo-back-end-para-iniciantes-parte-3/
- O Obrigatório "Por Que Elixir?": https://akitaonrails.com/2015/12/01/o-obrigatorio-por-que-elixir-visao-pessoal/
- Ex Manga Downloadr - Parte 2: Poolboy ao resgate!: https://akitaonrails.com/2015/11/19/ex-manga-downloadr-parte-2-poolboy-ao-resgate/
- Conversando com Blaine Cook (não otimize escala antes da hora): https://akitaonrails.com/2008/06/17/conversando-com-blaine-cook-twitter/
