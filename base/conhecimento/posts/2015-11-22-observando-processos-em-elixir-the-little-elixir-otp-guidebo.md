# Observando Processos em Elixir - The Little Elixir & OTP Guidebook

- **Fonte:** https://akitaonrails.com/2015/11/22/observando-processos-em-elixir-the-little-elixir-otp-guidebook/
- **Data:** 22/11/2015 · **Tipo:** tutorial (Elixir/OTP)
- **Situação em 2026:** Atual (conceitos) · Datado (sintaxe do Supervisor) · processos, links, trap_exit, GenServer, supervisores e o Observer seguem iguais; `worker/2` e `supervise/2` foram descontinuados em favor de child specs.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Em Elixir o estado vive em processos leves e isolados que trocam mensagens; organizados numa árvore de supervisão, um processo que quebra é reiniciado sem derrubar o resto, e o Observer deixa ver e até matar processos com o sistema rodando.

## Quando a LLM deve consultar este cartão
- Projetar um sistema que precisa continuar de pé quando uma parte falha.
- Escrever GenServers e supervisores em Elixir.
- Decidir onde guardar estado que deve sobreviver a reinício de processo.
- Depurar ou inspecionar um sistema Erlang/Elixir em execução.

## Regras práticas
1. Pense em processos, não em objetos: módulos agrupam funções sem estado; o estado fica num processo que recebe mensagens e chama a si mesmo com o novo estado. [A]
2. Não use try/catch para erros inesperados em Elixir: deixe o worker quebrar e o supervisor decidir (reiniciar). [A]
3. Monte a aplicação como uma árvore de supervisão: falha numa folha não derruba outros galhos. Defina quem supervisiona quem e o que acontece com o estado num reinício. [A]
4. Um worker reiniciado perde o estado. Se o estado precisa sobreviver, guarde fora do processo (ETS, banco). [A]
5. Exponha uma API pública que chama `GenServer.call/cast`; não chame `handle_call` diretamente de fora. [A]
6. Use `link` quando processos devem morrer juntos; use `trap_exit` quando o pai deve sobreviver e decidir o que fazer. [A]
7. Use o Observer (`:observer.start`) para ver processos, memória e supervisores, inclusive em nós remotos. [A]
8. Recursos de concorrência confiável deveriam ser nativos da linguagem, não biblioteca opcional. [A, opinião]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Comprar "The Little Elixir & OTP Guidebook" (depois de "Programming Elixir") | Prático e curto | 2015 | Sim como base; confira edições novas [C] |
| Linguagem concorrente sem esses padrões tem "grande falha" | OTP embutido, sem escolha | 2015 | Opinião forte; outras plataformas têm alternativas (Akka, etc.) [C] |
| Ter várias formas de escrever é bom; uma só é chato | Flexibilidade | 2015 | Opinião (contrasta com Go/Python) [C] |
| Supervisão do Erlang parece UNIX (kill -9, init respawn, pipe) | Analogia | — | Sim, boa analogia |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Observer | Inspecionar runtime Erlang | Depuração e aprendizado | Servidor sem interface gráfica (use conexão remota ou `observer_cli`) [C] | Precisa de wxWidgets; Ubuntu via pacote Erlang Solutions | Atual |
| GenServer / Supervisor | Processo com estado / reinício | Sempre em OTP | — | BEAM | Atual (child specs) |
| ExActor | Menos boilerplate em GenServer | — | Projetos novos (pouco mantida) [C] | Elixir | Pouco usado [C] |
| ETS | Tabela em memória dentro da VM | Estado compartilhado/cache que sobrevive a reinício do worker | Persistência real (morre com a VM) [C] | BEAM | Atual |

## Receitas e comandos
```elixir
pid = spawn fn -> MyProcess.start end
send pid, {:hello, "world"}
Process.flag(:trap_exit, true)
pid = spawn_link fn -> MyProcess.start end
Process.exit(pid, :kill)
Supervisor.which_children(sup_pid)
:observer.start
```
Supervisor moderno [C]: `children = [{MyFancyProcess, 0}]; Supervisor.init(children, strategy: :one_for_one)`.

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "o sistema não pode cair se a integração X falhar", ele isolaria a integração num processo supervisionado. [D]
- Se o PM perguntar "e se o processo reiniciar, perdemos dados?", ele responderia que sim, a menos que o estado esteja em ETS/banco. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** "deixe quebrar" com supervisão; árvore de supervisão como desenho central.
- **Concordo em parte:** "nunca use try/catch": para erros esperados (entrada inválida, API fora do ar) use tuplas `{:ok, _}/{:error, _}`; "deixe quebrar" é para o inesperado. [C]
- **Discordo / alternativa:** responder `:noproc` em `handle_call` confunde (é nome de erro do Erlang); retorne `:ok` ou o valor útil. [C]

## Correções
| No original | Correto |
|---|---|
| "até 16 bilhões de processos" | O limite máximo configurável da BEAM é cerca de 134 milhões (2²⁷); o padrão é 262.144 [C] |
| `{:hello, "world"}` chamado de "átomo" | É uma tupla; `:hello` é o átomo [C] |
| `worker(MyFancyProcess, [0])` com `start_link(_)` | Funciona, mas `worker/2` e `supervise/2` foram descontinuados (Elixir 1.5+) [C] |

## Termos explicados para o PM
- **Processo (BEAM):** "mini-programa" isolado dentro da máquina virtual do Erlang; criar milhares custa pouco.
- **Mailbox:** fila de mensagens de cada processo.
- **Link / trap_exit:** amarrar processos para que um saiba (ou morra) quando o outro morrer.
- **Árvore de supervisão:** hierarquia de supervisores e trabalhadores, como um organograma que se autorrepara.
- **Tolerância a falhas:** o sistema continua funcionando mesmo com partes quebrando.

## Ligações
- Ex Manga Downloadr - Parte 2: Poolboy ao resgate!: https://akitaonrails.com/2015/11/19/ex-manga-downloadr-parte-2-poolboy-ao-resgate/
- Exercício ExMessenger: Entendendo Nodes em Elixir: https://akitaonrails.com/2015/11/25/exercicio-exmessenger-entendendo-nodes-em-elixir/
- O Obrigatório "Por Que Elixir?": https://akitaonrails.com/2015/12/01/o-obrigatorio-por-que-elixir-visao-pessoal/
