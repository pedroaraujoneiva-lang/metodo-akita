# Exercício ExMessenger: Entendendo Nodes em Elixir

- **Fonte:** https://akitaonrails.com/2015/11/25/exercicio-exmessenger-entendendo-nodes-em-elixir/
- **Data:** 25/11/2015 · **Tipo:** tutorial (Elixir distribuído)
- **Situação em 2026:** Atual (conceitos) · Datado (código) · nodes, cookies e GenServers remotos funcionam igual; `HashDict` e `String.rstrip` foram removidos/descontinuados e o post não trata de segurança da distribuição.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Toda VM Erlang (BEAM) já vem pronta para rede: com nome de node e cookie em comum, processos em máquinas diferentes trocam mensagens como se fossem locais, e "cliente" e "servidor" viram pares (peer-to-peer), base de sistemas como ejabberd e RabbitMQ.

## Quando a LLM deve consultar este cartão
- Conectar várias instâncias de uma aplicação Elixir (cluster).
- Avaliar se precisa de fila/broker externo ou se a distribuição nativa da BEAM basta.
- Organizar várias apps Elixir relacionadas num repositório (umbrella).
- Explicar ao PM a diferença entre cliente/servidor tradicional e peer-to-peer.

## Regras práticas
1. Para conectar nodes, dê nome a cada um (`--sname` na mesma rede local; `--name` com IP ou domínio completo) e use o mesmo cookie. [A]
2. O cookie identifica quais nodes pertencem ao mesmo grupo; sem ele o ping responde `:pang`. [A] Ele **não** é segurança suficiente: o tráfego da distribuição não é cifrado por padrão. Nunca exponha a porta do EPMD (4369) e as portas de distribuição na internet; use rede privada ou TLS. [C]
3. Endereçe processos remotos por `{nome_registrado, node}` em `GenServer.call/cast`. [A]
4. `Node.list` mostra só nodes vivos; atualiza sozinho quando um cai. [A]
5. Use projeto umbrella para apps relacionadas que compartilham dependências no mesmo repositório; `mix compile` na raiz compila todas. [A]
6. Broadcast para muitos destinatários pode ser paralelizado com `Task.async`. [A] Para `cast` (que não espera resposta) as Tasks são desnecessárias. [C]
7. Supervisione também o lado "cliente" (no exercício o MessageHandler fica sem supervisão). [C]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Distribuição peer-to-peer embutida: "nenhuma outra linguagem chega nem perto" | Nodes + OTP nativos | 2015, iniciante em Elixir | Opinião forte; JVM/Akka e outros oferecem algo parecido via biblioteca [C] |
| Elixir destrava o poder do Erlang com sintaxe mais amigável | Erlang tem sintaxe incomum | 2015 | Sim |
| ejabberd e RabbitMQ usam Node + Mnesia para cluster | Trechos de código mostrados | 2015 | Sim (em linhas gerais) [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Distribuição Erlang (Node) | Cluster de VMs | Rede privada confiável | Internet pública sem TLS [C] | BEAM | Atual |
| Umbrella project (mix) | Várias apps num repositório | Apps acopladas que compartilham deps | Quando um projeto só basta [C] | Elixir | Atual |
| Mnesia | Banco distribuído embutido | Estado de cluster pequeno | Dados grandes/críticos (prefira PostgreSQL) [C] | BEAM | Atual, nicho |
| HashDict | Dicionário | — | Hoje | Elixir | Removido; use `Map` [C] |
| ejabberd, RabbitMQ | Chat XMPP, broker de mensagens | Exemplos de Erlang em produção | — | Linux | Atuais |

## Receitas e comandos
```bash
iex --sname fabio --cookie chat           # mesma rede local
iex --name akita@192.168.1.13 --cookie chat
```
```elixir
Node.ping(:"fabio@192.168.1.13")   # :pong ou :pang
Node.list
Node.set_cookie(Node.self, :"chocolate-chip")
GenServer.cast({:message_handler, client_node}, {:message, nick, msg})
```
Dúvida do autor resolvida depois [C]: em releases (`mix release`) o nome e o cookie do node são configurados em `rel/env.sh.eex`/variáveis `RELEASE_NODE` e `RELEASE_COOKIE`. Para descoberta automática de nodes, use a lib `libcluster`.

## Como o Akita decidiria (heurísticas)
- Se o PM pedir que várias instâncias de um app Elixir conversem entre si, ele usaria a distribuição nativa antes de adicionar um broker externo. [D]
- Se o PM pedir "um servidor central de chat", ele lembraria que na BEAM os nodes podem ser pares, evitando ponto único de falha. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a distribuição nativa é um diferencial real da BEAM.
- **Concordo em parte:** "ponto único de falha evitado" só se o desenho for realmente distribuído; no exercício há um único `:message_server`. [C]
- **Discordo / alternativa:** em produção na nuvem (Kubernetes, Fly.io), use `libcluster` e TLS na distribuição; para sistemas heterogêneos (outras linguagens), um broker (RabbitMQ, NATS) é mais adequado. [C]

## Correções
| No original | Correto |
|---|---|
| "`--sname` define um nome alcançável apenas dentro da mesma subnet" | `--sname` usa nome curto de host (sem domínio); funciona onde esse nome resolve, não é questão de subnet [C] |
| Módulo `ServerProcotol` | Erro de digitação de "Protocol" (no código do autor, mantém funcionando) |

## Termos explicados para o PM
- **Node:** uma instância da máquina virtual Erlang com nome, capaz de falar com outras.
- **Cookie:** senha compartilhada simples que diz quais nodes podem se conectar.
- **Peer-to-peer:** todos podem ser cliente e servidor ao mesmo tempo, sem um centro obrigatório.
- **Umbrella:** "guarda-chuva" que agrupa várias aplicações num só projeto.

## Ligações
- Observando Processos em Elixir: https://akitaonrails.com/2015/11/22/observando-processos-em-elixir-the-little-elixir-otp-guidebook/
- "Yocto Services"! E o Meu Primeiro Mês com Elixir!: https://akitaonrails.com/2015/11/25/yocto-services-e-meu-primeiro-mes-com-elixir/
- Ex Pusher Lite - Parte 2: https://akitaonrails.com/2015/12/14/ex-pusher-lite-parte-2-o-primeiro-core-funcional/
