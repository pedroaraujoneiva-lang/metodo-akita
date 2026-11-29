# Ex Manga Downloadr - Parte 7: Lidando Corretamente com Grandes Coleções

- **Fonte:** https://akitaonrails.com/2017/06/16/ex-manga-downloadr-parte-7-lidando-com-grandes-colecoes/
- **Data:** 16/06/2017 · **Tipo:** tutorial
- **Situação em 2026:** Atual · `Task.async_stream`, `Stream` e Flow continuam sendo as ferramentas certas em Elixir; só `Enum.chunk` foi renomeado para `Enum.chunk_every`.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para processar em paralelo uma coleção pequena com tarefas lentas (downloads), use um pool simples de concorrência limitada (`Task.async_stream` com `max_concurrency`), não uma ferramenta de processamento massivo como o Flow; escolha a ferramenta pelo tamanho do problema.

## Quando a LLM deve consultar este cartão
- Baixar muitas URLs, chamar uma API várias vezes, processar arquivos em paralelo (em qualquer linguagem).
- Escolher entre laço simples, lotes, pool ou pipeline de dados.
- Código paralelo que ficou mais lento que o sequencial.

## Regras práticas
1. Coleção pequena (< ~100 itens) e tarefas rápidas: laço sequencial simples. [A]
2. Coleção gigante (ex.: arquivo de 1 GB linha a linha): processe em fluxo (`Stream`), sem carregar tudo na memória. [A]
3. Tarefas lentas (rede): paralelize com limite de concorrência. Disparar 1.000 requisições de uma vez vira ataque de negação de serviço e gera timeouts. [A]
4. Lotes fixos (chunks) são piores que pool: cada lote espera o mais lento terminar. Prefira manter sempre N tarefas rodando. [A]
5. Use a ferramenta proporcional ao problema: Flow é para dezenas de milhares de itens ou fluxo infinito com tempos muito variáveis. "Canhão para matar mosca" deixou o programa 2,5x mais lento. [A]
6. Ajuste concorrência e timeout por tipo de tarefa: páginas HTML com 100 simultâneas e 5 s; imagens grandes com metade e 30 s. [A]
7. Simplicidade tem preço: a versão simples ficou sem retry nem recuperação de falha. Para controle, use a variante supervisionada (`Task.Supervisor.async_stream`). "Quanto mais controle, pior fica o código." [A]
8. Quando um especialista corrige você publicamente, teste, reconheça e publique o resultado. [A/D]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Para sistemas distribuídos, "faça Erlang, ou sofra" | OTP dá de graça o que outras plataformas montam à mão | 2017 | Em boa parte; Go, Rust/Tokio e Akka cobrem parte disso [C] |
| Não existe Erlang sem OTP; é preciso entendê-lo a fundo | GenServer é a base | Atemporal | Sim |
| Flow não era lento; ele usou errado | `max_demand` alto concentrou itens num estágio | 2017 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `Enum` | Iterar coleções em memória | Coleções pequenas/médias | Dados gigantes | Elixir | Atual |
| `Stream` | Iteração preguiçosa | Dados enormes | — | Elixir | Atual |
| `Task.async` / `await` | Paralelismo básico | Poucas tarefas | Muitas sem limite | Elixir | Atual |
| `Task.async_stream` | Pool com `max_concurrency` | Muitas tarefas lentas | Quando precisa de retry | Elixir ≥ 1.4 | Atual |
| `Task.Supervisor.async_stream` | Idem, supervisionado | Precisa tratar falhas | — | Elixir | Atual |
| Flow / GenStage | Pipeline paralelo com back-pressure | Volume enorme/infinito | Coleções pequenas | Elixir | Atual (Broadway para filas) [C] |
| Poolboy | Pool de workers | Versões antigas do projeto | Hoje, `async_stream` basta no caso simples | Erlang/Elixir | Existe |

## Receitas e comandos
```elixir
chapter_list
|> Task.async_stream(MangaWrapper, :chapter_page, [source], max_concurrency: @max_demand)
|> Enum.to_list()
|> Enum.reduce([], fn {:ok, {:ok, list}}, acc -> acc ++ list end)
```
[A] · Opções úteis: `timeout: 30_000` para tarefas longas; `on_timeout: :kill_task` evita derrubar tudo num timeout [C]. Resultado medido: 1min16s com `async_stream` contra mais de 3 min com Flow mal configurado. [A]
- Equivalentes em outras linguagens [C]: Python `asyncio.Semaphore` ou `ThreadPoolExecutor(max_workers=N)`; JavaScript `p-limit`.

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "baixar 500 arquivos de um site", ele usaria concorrência limitada com timeout, sem disparar tudo de uma vez. [A]
- Se a solução paralela ficou mais lenta, ele mediria e trocaria por algo mais simples antes de "otimizar" a ferramenta pesada. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** ferramenta proporcional ao problema; limite de concorrência; medir.
- **Concordo em parte:** `acc ++ list` dentro de `reduce` copia a lista a cada passo (custo quadrático); use `Enum.flat_map` ou `Enum.concat`. Em listas pequenas não importa. [C]
- **Complemento:** ao baixar de sites de terceiros, respeite limite de taxa e termos de uso do site. [C]

## Correções
| No original | Correto |
|---|---|
| `Enum.chunk(60)` | Hoje `Enum.chunk_every(60)` (`chunk` foi descontinuado) [C] |
| Exemplo de lotes: `def pages_download(chapter_list, source)` sem `do` e retorno estranho | Ele avisa que não compilou; trate como pseudocódigo |

## Termos explicados para o PM
- **Concorrência limitada / pool:** como um caixa de banco com N guichês: nunca mais que N atendimentos ao mesmo tempo.
- **Back-pressure:** o consumidor avisa o produtor para ir mais devagar quando está sobrecarregado.
- **Timeout:** tempo máximo de espera antes de desistir.
- **Retry:** tentar de novo quando falha.
- **OTP / GenServer:** blocos prontos do Erlang/Elixir para processos que se recuperam de falhas.

## Ligações
- Parte 6, A ascensão do Flow: http://www.akitaonrails.com/2017/06/13/ex-manga-downloadr-parte-6-a-ascensao-do-flow
- Parte 2, Poolboy ao resgate: http://www.akitaonrails.com/en/2015/11/19/ex-manga-downloadr-parte-2-poolboy-ao-resgate/
- Coherence e ExAdmin (Elixir, 2016): https://akitaonrails.com/2016/12/06/coherence-e-exadmin-devise-e-activeadmin-para-phoenix/
