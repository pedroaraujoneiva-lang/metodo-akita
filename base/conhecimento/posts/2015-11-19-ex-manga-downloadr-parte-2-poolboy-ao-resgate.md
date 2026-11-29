# Ex Manga Downloadr - Parte 2: Poolboy ao resgate!

- **Fonte:** https://akitaonrails.com/2015/11/19/ex-manga-downloadr-parte-2-poolboy-ao-resgate/
- **Data:** 19/11/2015 · **Tipo:** tutorial (Elixir)
- **Situação em 2026:** Datado · o conceito (limitar concorrência com pool de processos supervisionados) é atemporal; a API usada (`Supervisor.Spec`, `supervise/2`) foi descontinuada e hoje `Task.async_stream(max_concurrency: 50)` faz o mesmo sem Poolboy. O MangaReader nem existe mais nesse formato.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Disparar milhões de processos é fácil; o difícil é controlá-los: com OTP (Supervisor + GenServer) e um pool de 50 workers (Poolboy), o downloader baixou ~2.200 páginas em menos de 50 s, sem derrubar o site de origem e com código mais simples que lotes manuais.

## Quando a LLM deve consultar este cartão
- Fazer muitas requisições a um serviço externo instável (scraping, integração, API com limite).
- Escolher entre lotes fixos, pool de workers ou fila.
- Explicar ao PM o que é OTP, supervisor, GenServer.
- Desenhar tratamento de falhas em sistemas concorrentes.

## Regras práticas
1. Não dispare requisições ilimitadas contra um serviço externo: vira DDoS e as requisições começam a dar timeout. Descubra (por tentativa e erro) quantas simultâneas ele aguenta. [A]
2. Prefira pool de workers a lotes fixos: o pool dispara uma nova requisição assim que outra termina, mantendo a taxa constante, e o código fica mais claro. [A] Ganhou ~2× de velocidade em relação aos lotes de 80. [A]
3. O gargalo pode ser o servidor do outro lado, não sua linguagem: a máquina dele ficou em 30–40% de CPU. [A]
4. Use supervisores para reiniciar workers que falham, em vez de espalhar try/catch ("deixe falhar"). [A]
5. Não use estado global; em Elixir cada processo tem seu próprio estado, isolado, e conversa por mensagens. [A]
6. Pools e filas são as construções certas para recursos limitados (como pools de conexão de banco). [A]
7. Configure timeouts em cada camada (HTTP, chamada ao worker, espera por vaga no pool). [A] Os 16 minutos que ele usou são exagerados para produção; prefira valores próximos do tempo real esperado. [C]
8. Hoje, para limitar concorrência em Elixir, comece por `Task.async_stream(lista, fun, max_concurrency: 50, timeout: ...)`; use Poolboy quando os workers forem caros de criar (ex.: conexões persistentes). [C]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| OTP é o que separa Erlang/Elixir de todo o resto | 25 anos de Ericsson em controle de processos e falhas | 2015, 1º mês de Elixir | Sim |
| Reactor (Node, EventMachine, Twisted) é "enrolado"; green threads (Go, Scala) são mais limpas, mas falta o controle | Controlar > disparar | 2015 | Em parte; Go/JVM têm bibliotecas de supervisão hoje [C] |
| OTP é como ter um container JEE, mas leve e sem burocracia | Roda até numa ferramenta de linha de comando | 2015 | Sim (analogia) |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Elixir / Erlang OTP | Concorrência e tolerância a falhas | Muitos processos, tempo real, I/O massivo | CPU numérico pesado [C] | BEAM (Linux, macOS, Windows) | Atual |
| GenServer | Processo com estado e protocolo de mensagens | Worker com estado | Quando uma função pura basta [C] | BEAM | Atual |
| Supervisor (`:one_for_one`) | Reiniciar processos que falham | Sempre que houver workers | — | BEAM | Atual (API nova com child specs) [C] |
| Poolboy | Pool de workers | Workers caros/persistentes | Concorrência simples (use `async_stream`) [C] | BEAM | Mantido, menos usado [C] |
| Task.async/await | Executar em paralelo e esperar | Paralelismo simples | Listas enormes sem limite | BEAM | Atual |
| HTTPotion, Porcelain | HTTP e chamadas externas | — | Hoje | Elixir | HTTPotion abandonado; use Req/Finch [C] |

## Receitas e comandos
Ideia central (2015):
```elixir
pages_list
|> Enum.map(&Worker.page_image/1)          # cada chamada pega um worker do Poolboy
|> Enum.map(&Task.await(&1, @await_timeout_ms))
```
Equivalente moderno [C]:
```elixir
pages_list
|> Task.async_stream(&Page.image/1, max_concurrency: 50, timeout: 60_000)
|> Enum.map(fn {:ok, {:ok, img}} -> img end)
```
Observação: os blocos de código no post estão marcados como `ruby`, mas são Elixir. [C]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para "puxar dados de um site/API o mais rápido possível", ele limitaria a concorrência a um número que o outro lado aguenta e usaria pool, não força bruta. [A]
- Se algo falhar esporadicamente em processamento concorrente, ele deixaria um supervisor reiniciar em vez de encher o código de try/catch. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** controlar concorrência; pool > lotes; supervisão.
- **Concordo em parte:** "tentativa e erro" para achar o limite funciona, mas respeite também robots.txt, termos de uso e cabeçalhos de limite de taxa (429/Retry-After). [C]
- **Discordo / alternativa:** para este caso específico, `Task.async_stream` resolve em 3 linhas sem dependência; ganha simplicidade, perde controle fino de workers persistentes. [C]

## Termos explicados para o PM
- **OTP:** conjunto de bibliotecas e padrões do Erlang para construir sistemas que se recuperam sozinhos de falhas.
- **Processo (Erlang):** unidade levíssima de execução com memória própria; não é processo do sistema operacional.
- **GenServer:** modelo pronto de processo que guarda estado e responde a mensagens.
- **Supervisor:** processo que vigia outros e os reinicia quando morrem.
- **Pool:** conjunto fixo de trabalhadores reaproveitados; quem chega espera vaga.
- **DDoS:** sobrecarregar um servidor com pedidos demais ao mesmo tempo.

## Ligações
- Ex Manga Downloadr - Parte 6: A Ascensão do FLOW: https://akitaonrails.com/2017/06/13/ex-manga-downloadr-parte-6-a-ascensao-do-flow/
- [Manga-Downloadr] Melhorando o Crystal/Ruby de rajadas para fluxo de pool: https://akitaonrails.com/2016/06/07/manga-downloadr-melhorando-o-crystal-ruby-de-rajadas-para-fluxo-de-pool/
- Observando Processos em Elixir: https://akitaonrails.com/2015/11/22/observando-processos-em-elixir-the-little-elixir-otp-guidebook/
