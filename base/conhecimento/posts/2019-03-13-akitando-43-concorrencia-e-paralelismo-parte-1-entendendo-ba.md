# [Akitando] #43 - Concorrência e Paralelismo (Parte 1) | Entendendo Back-End para Iniciantes (Parte 3)

- **Fonte:** https://akitaonrails.com/2019/03/13/akitando-43-concorrencia-e-paralelismo-parte-1-entendendo-back-end-para-iniciantes-parte-3/ · vídeo https://www.youtube.com/watch?v=cx1ULv4wYxM
- **Data:** 13/03/2019 · **Tipo:** transcrição Akitando #43
- **Situação em 2026:** Atemporal · conceitos de time-sharing, multitarefa preemptiva, processos × threads, mutex, deadlock, I/O assíncrono e reactor; detalhes de kernel mudaram (o Linux trocou o CFS pelo EEVDF em 2023 e ganhou io_uring em 2019).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Concorrência é várias tarefas se revezando; paralelismo é executá-las de verdade ao mesmo tempo em vários núcleos; processos, threads e I/O assíncrono (event loop/reactor, como NGINX e Twisted em 2002) são ferramentas com trocas diferentes, e nenhuma resolve todos os problemas.

## Quando a LLM deve consultar este cartão
- Explicar ao PM por que um servidor aguenta (ou não) muitas conexões.
- Escolher entre processos (fork), threads ou event loop num servidor/worker.
- Depurar race condition, deadlock, lentidão por excesso de threads.
- Entender por que algo roda diferente em Linux, macOS e Windows.

## Regras práticas
1. Separe concorrência (revezamento) de paralelismo (simultâneo em núcleos diferentes). [A]
2. Mais threads não é mais rápido: cada troca de contexto custa; comece perto do número de núcleos e ajuste por medição (threads que esperam I/O justificam algumas a mais). [A]
3. Se threads compartilham dados, proteja com mutex e libere sempre; dois locks pegos em ordem inversa causam deadlock. [A] Pegue locks sempre na mesma ordem. [C]
4. Processos isolam falhas e dispensam mutex (fork + copy-on-write no Linux), mas custam mais memória; threads são leves, mas um bug derruba ou expõe tudo. Escolha pela troca. [A]
5. Em Linux/Unix, fork é barato; no Windows criar processo é caro, então soluções de lá preferem threads. Arquitetura baseada em fork roda muito pior no Windows. [A]
6. Isolamento por processo também é segurança (ex.: Chrome, uma aba por processo), ao custo de RAM. [A]
7. Para milhares de conexões, prefira I/O não bloqueante com event loop (epoll/kqueue/IOCP) em poucos workers (≈1 por núcleo), como o NGINX, a uma thread ou processo por conexão. [A]
8. Paralelismo de CPU não ajuda se o gargalo é um recurso único (um disco, um lock). [A]
9. Sistemas operacionais diferem em threads, schedulers e I/O assíncrono; não presuma comportamento igual. [A]
10. "Tudo é troca": processos vs threads, ambos os lados têm razão. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Event loop não nasceu com Node.js | NGINX e Twisted (2002), após o C10K (1999) | — | Sim |
| NGINX é o servidor web mais rápido e escalável | Workers + epoll | 2019 | Ainda muito usado; há concorrentes (Caddy, Envoy) [C] |
| Threads no Linux só ficaram decentes por volta de 2007 | NPTL, CFS | — | Ver Correções |
| macOS sempre foi melhor para áudio/vídeo ao vivo que Windows/Linux | Scheduler | 2019 | Em parte; Linux com PipeWire/kernel RT melhorou muito [C] |
| A frase "o mundo só precisa de 5 computadores" da IBM é fake news fora de contexto | Contexto da reunião | — | Sim (atribuição duvidosa) |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| fork + copy-on-write | Processos baratos e isolados | Servidores em Linux | Windows | Linux/Unix/macOS | Atual |
| pthreads / NPTL | Threads POSIX | Concorrência em processo | — | Linux | Atual |
| epoll / kqueue / IOCP | Eventos de I/O | Servidores de rede | — | Linux / BSD-macOS / Windows | Atuais; io_uring no Linux [C] |
| NGINX | Servidor web/proxy com event loop | Front de aplicações | — | Linux | Atual |
| Twisted | Reactor em Python | — | Projetos novos (asyncio) [C] | Python | Mantido, nicho |
| Apache (prefork/worker) | Servidor web | Legado | Alto número de conexões | Linux | Atual (mpm_event) [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um serviço com milhares de conexões simultâneas, ele usaria I/O assíncrono/event loop (ou runtime que faz isso por baixo), não uma thread por conexão. [A]
- Se o PM quiser "acelerar criando mais threads", ele mediria e lembraria do custo de troca de contexto e dos gargalos compartilhados. [A]
- Se o sistema vai rodar em Windows, ele evitaria arquitetura baseada em fork. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** conceitos e trocas; a metáfora das mesas/garçom é ótima para o PM.
- **Concordo em parte:** "ideal é uma thread por núcleo" vale para CPU; para I/O a resposta moderna são threads virtuais/fibras/goroutines, que tornam baratas milhares de tarefas. [C]
- **Discordo / alternativa:** nada central.

## Correções
| No original | Correto |
|---|---|
| NPTL e threads decentes "a partir do kernel 2.6, por volta de 2007" | NPTL entrou com o kernel 2.6 em 2003; o CFS é de 2007 (2.6.23); em 2023 (6.6) o Linux trocou o CFS pelo EEVDF [C] |
| "No Windows o equivalente ao fork realmente duplica a memória" | O Windows não tem fork; cria processo novo do zero (CreateProcess), por isso é mais caro [C] |
| "Quando o CPU faz o context switching, ele guarda os registradores" | Quem decide e salva o contexto é o sistema operacional (com apoio do hardware) [C] |
| epoll como I/O assíncrono "que avisa ao terminar" | epoll avisa quando o descritor está pronto (modelo de prontidão); IOCP e io_uring são de conclusão; arquivos em disco não funcionam com epoll [C] |
| "Qualcomm 845" | Snapdragon 845 [C] |

## Termos explicados para o PM
- **Time-sharing / troca de contexto:** dividir o tempo da CPU entre várias tarefas, trocando rapidamente.
- **Multitarefa cooperativa × preemptiva:** o programa cede a vez × o sistema tira a vez à força.
- **Race condition:** resultado depende de quem chega primeiro.
- **Mutex / deadlock:** placa de "ocupado" / dois esperando um pelo outro para sempre.
- **I/O bloqueante × não bloqueante:** ficar parado esperando × pedir e seguir fazendo outra coisa.
- **Reactor / event loop:** laço que reage a eventos de I/O que terminam (o "garçom").
- **C10K:** desafio de atender 10 mil conexões ao mesmo tempo num servidor.

## Ligações
- Akitando #44 - Concorrência e Paralelismo (Parte 2): https://akitaonrails.com/2019/03/20/akitando-44-concorrencia-e-paralelismo-parte-2-entendendo-back-end-para-iniciantes-parte-4/
- Soluções para um Mundo Assíncrono/Concorrente: https://akitaonrails.com/2013/12/23/solucoes-para-um-mundo-assincrono-concorrente/
- [Small Bites] Tirando Proveito de Threads em Ruby: https://akitaonrails.com/2014/07/15/small-bites-tirando-proveito-de-threads-em-ruby/
- Akitando #80 (computação por dentro): cartão `conhecimento/akitando-080.md`
