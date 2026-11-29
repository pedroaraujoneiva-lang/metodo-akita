# A Obrigatória "Flame War": Phoenix vs Node.js

- **Fonte:** https://akitaonrails.com/2015/12/03/the-obligatory-flame-war-phoenix-vs-node-js/
- **Data:** 03/12/2015 · **Tipo:** benchmark assumidamente enviesado
- **Situação em 2026:** Datado (comparação) · o conceito central — event loop single-thread é bloqueado por código síncrono, enquanto o agendador preemptivo da BEAM divide o tempo entre processos — continua correto; Node hoje tem worker threads e o padrão async/await, e o teste com `sleep` bloqueante é um caso extremo.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Em I/O simples, Node.js vai bem; mas uma única operação bloqueante de 1 s trava o event loop e enfileira todo mundo, enquanto Phoenix, com agendadores preemptivos em todos os núcleos, continua respondendo.

## Quando a LLM deve consultar este cartão
- Escolher plataforma para serviço com muita concorrência.
- Diagnosticar servidor Node.js que trava sob carga.
- Explicar event loop vs agendamento preemptivo.

## Regras práticas
1. Todo benchmark sintético é enviesado; faça seus próprios testes no seu cenário. [A]
2. Em Node.js (e Ruby/Python com event loop), nunca rode código bloqueante longo no loop principal: ele trava todas as requisições. Mova para worker/fila. [A ideia · C solução]
3. Não confie que programadores sempre seguirão boas práticas; prefira plataformas que toleram código ruim sem colapsar (a BEAM interrompe processos que demoram). [A]
4. Para usar todos os núcleos com Node/Ruby/Python, é preciso múltiplos processos; a BEAM usa todos por padrão (um agendador por núcleo). [A]
5. Para sistemas distribuídos, considere a comunicação entre nós nativa do Erlang/Elixir (base de RabbitMQ, ejabberd). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Não gosta de JavaScript/Node e está fascinado por Elixir (viés declarado) | Honestidade | 2015 | — |
| O padrão Reactor (event loop) é "rudimentar" | Fácil de bloquear | 2015 | Exagero; é eficiente para I/O, frágil para CPU [C] |
| "Por que se dar ao trabalho" de fazer Node direito se o Elixir já resolve | — | 2015 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Node.js + Express | Servidor JS | Ecossistema JS, I/O | Trabalho CPU-bound no loop | — | Atual |
| Phoenix (BEAM) | Servidor concorrente | Alta concorrência, tempo real | — | — | Atual |
| Siege | Teste de carga | Testes simples | — | Linux/macOS | Atual |
| ejabberd, RabbitMQ | Exemplos de sistemas Erlang | Mensageria, chat | — | — | Atuais |
| EventMachine, Tornado, Twisted | Event loops em Ruby/Python | — | — | — | EventMachine obsoleto [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um serviço com milhares de conexões simultâneas e tolerância a código lento, ele consideraria Elixir/Phoenix antes de Node. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o mecanismo explicado.
- **Concordo em parte:** comparar Node com `sleep` bloqueante penaliza um anti-padrão que nenhum dev Node experiente usaria (`setTimeout`/await não bloqueiam); a lição é "não bloqueie o loop". [C]
- **Correção:** ele diz rodar "200 conexões concorrentes (o número de CPUs que tenho)" — a máquina tinha 8 núcleos. [D]

## Termos explicados para o PM
- **Event loop:** um único "atendente" que alterna entre pedidos; se um pedido demora sem largar, todos esperam.
- **Agendador preemptivo:** o sistema tira a vez de quem demora demais, garantindo justiça.
- **I/O-bound vs CPU-bound:** esperando rede/disco vs calculando.

## Ligações
- How Fast is Elixir/Phoenix? — https://akitaonrails.com/2015/10/27/how-fast-is-elixir-phoenix/
- Minha primeira semana aprendendo Elixir — https://akitaonrails.com/2015/11/03/my-first-week-learning-elixir/
