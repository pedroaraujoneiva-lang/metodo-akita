# Ex Manga Downloadr - Parte 6: A Ascensão do FLOW

- **Fonte:** https://akitaonrails.com/2017/06/13/ex-manga-downloadr-parte-6-a-ascensao-do-flow/
- **Data:** 13/06/2017 · **Tipo:** post (refatoração + benchmark)
- **Situação em 2026:** Datado · a tese "disparar em paralelo é fácil, controlar é difícil" é atemporal; o uso de Flow para I/O foi um equívoco de ferramenta (Flow é para processamento de dados), e a lentidão medida tem explicação conhecida.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Trocar Poolboy + GenServer + Task por Flow deixou o scraper muito mais legível, mas 2,4× mais lento (3 min 13 s contra 1 min 20 s), mostrando que legibilidade e desempenho podem divergir e que é preciso medir cada troca de abstração.

## Quando a LLM deve consultar este cartão
- Paralelizar muitas requisições HTTP ou tarefas de I/O em Elixir.
- Escolher entre Task.async_stream, Poolboy, GenStage e Flow.
- Avaliar refatoração "mais bonita" que pode custar desempenho.

## Regras práticas
1. Loop sequencial é ingênuo (5.000 links × 10 s = 50.000 s); disparar tudo de uma vez também é ingênuo: falta controle de falhas, retry, limite do servidor remoto e da sua banda. [A]
2. "Disparar em paralelo é trivial; controlar é o difícil." Use pools e filas para recursos lentos, como pools de conexão de banco. [A]
3. Para produtor-consumidor com back-pressure (consumidor lento controla o ritmo), use GenStage; Flow é a camada de alto nível parecida com `Enum`. [A]
4. Ajuste o limite de concorrência ao ambiente (ele usava ~60 para conexão residencial); o padrão alto piora tudo. [A]
5. Meça antes e depois de refatorar: ganhou legibilidade, perdeu mais da metade do desempenho. [A]
6. Para I/O concorrente com limite, use `Task.async_stream(lista, fun, max_concurrency: 60)`; Flow é otimizado para processamento de dados em vários núcleos. [C]
7. No Flow, o paralelismo é dado por `stages` (padrão: número de núcleos), não por `max_demand`; com 4 núcleos, só ~4 requisições rodavam ao mesmo tempo, o que explica a lentidão e os 37% de CPU. Para I/O: `Flow.from_enumerable(lista, stages: 60, max_demand: 1)`. [C]
8. Evite `acc ++ list` em reduce com listas grandes (custo quadrático); acumule com `[list | acc]` e achate no fim, ou use `Enum.flat_map`. [C]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Soluções "fáceis" em Go (goroutines) ou Node (async/await) são ingênuas sem controle | Falhas, throttling, banda | 2017 | Sim; ambos têm bibliotecas de limite (semáforos, p-limit) [C] |
| O código com Flow é "muito mais fácil de ler e manter" | Menos boilerplate | 2017 | Sim |
| Algo no Flow "ainda não acertei" | Não sabia a causa | 2017 | A causa provável é `stages` (ver regra 7) [C] |
| Flow dispara "500 processos" por padrão | — | 2017 | Impreciso; ver Correções [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Flow | Processamento paralelo de coleções (map/reduce) | Dados grandes, CPU em vários núcleos | I/O com limite de concorrência | BEAM | Atual |
| GenStage | Produtor-consumidor com back-pressure | Pipelines | — | BEAM | Atual (base do Broadway) [C] |
| Poolboy + GenServer + Task.Supervisor | Pool de workers | Workers persistentes | Concorrência simples | BEAM | Mantido |
| `Task.async_stream` | Concorrência limitada simples | I/O em lote | — | Elixir 1.4+ | Atual [C] |
| Broadway | Pipelines de ingestão com filas | Consumir filas (SQS, Kafka, RabbitMQ) | Scripts simples | BEAM | Atual [C] |
| C3P0 | Pool de conexões Java (exemplo) | — | — | JVM | Legado |

## Receitas e comandos
Versão do post:
```elixir
chapter_list
|> Flow.from_enumerable(max_demand: @max_demand)
|> Flow.map(&MangaWrapper.chapter_page([&1, source]))
|> Flow.partition()
|> Flow.reduce(fn -> [] end, fn {:ok, list}, acc -> acc ++ list end)
|> Enum.to_list()
```
Sugestão para I/O [C]:
```elixir
chapter_list
|> Task.async_stream(&MangaWrapper.chapter_page([&1, source]), max_concurrency: 60, timeout: 60_000)
|> Enum.flat_map(fn {:ok, {:ok, list}} -> list end)
```

## Como o Akita decidiria (heurísticas)
- Se o PM pedir scraping/integração em massa, ele exigiria controle de concorrência, retry e respeito ao limite do servidor remoto. [A]
- Diante de refatoração mais legível porém mais lenta, ele mediria e exporia a troca em vez de esconder. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** controle > disparo; medir cada mudança; legibilidade importa.
- **Concordo em parte:** a conclusão "Flow é mais lento" vem de configuração inadequada para I/O, não da ferramenta em si. [C]
- **Discordo / alternativa:** para este caso, `Task.async_stream` dá a legibilidade do Flow e o desempenho do Poolboy; ganha os dois, perde só o particionamento que aqui não é necessário. [C]

## Correções
| No original | Correto |
|---|---|
| "Por padrão, o Flow dispara 500 processos em paralelo" | O padrão de `stages` é o número de schedulers (núcleos); `max_demand` (padrão 1000 na doc atual; conferir para a versão de 2017) é quantos itens cada estágio pede por vez, não processos paralelos [C] |
| Código Elixir em blocos marcados como `ruby` | É Elixir |

## Termos explicados para o PM
- **Back-pressure:** o consumidor diz ao produtor "manda mais só quando eu pedir", evitando entupir.
- **Throttling:** o servidor remoto limita quantos pedidos aceita por tempo.
- **Retornos decrescentes:** a partir de certo ponto, mais paralelismo não acelera e até atrapalha.
- **Estágio (stage):** cada processo trabalhador num pipeline do GenStage/Flow.

## Ligações
- Ex Manga Downloadr - Parte 2: Poolboy ao resgate!: https://akitaonrails.com/2015/11/19/ex-manga-downloadr-parte-2-poolboy-ao-resgate/
- [Manga-Downloadr] Melhorando o Crystal/Ruby de rajadas para fluxo de pool: https://akitaonrails.com/2016/06/07/manga-downloadr-melhorando-o-crystal-ruby-de-rajadas-para-fluxo-de-pool/
