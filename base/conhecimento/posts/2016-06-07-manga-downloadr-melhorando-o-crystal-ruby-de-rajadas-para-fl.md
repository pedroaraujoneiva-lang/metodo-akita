# [Manga-Downloadr] Melhorando o Crystal/Ruby de rajadas para fluxo de pool

- **Fonte:** https://akitaonrails.com/2016/06/07/manga-downloadr-melhorando-o-crystal-ruby-de-rajadas-para-fluxo-de-pool/
- **Data:** 07/06/2016 · **Tipo:** benchmark
- **Situação em 2026:** Atemporal (a lição) · Histórico (os números) · "algoritmo de concorrência importa mais que a linguagem" continua verdadeiro; os tempos são de Ruby 2.3, JRuby 9.1, Crystal 0.17 (pré-1.0) e um site que não existe mais.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Trocar rajadas de requisições em lote por um pool de workers com fluxo constante cortou o tempo do Ruby de 57 s para 27 s e do Crystal de 59 s para 21 s; o Elixir (15 s) ainda venceu, mostrando que algoritmo e maturidade das bibliotecas pesam tanto quanto a velocidade da linguagem.

## Quando a LLM deve consultar este cartão
- Comparar linguagens por desempenho ("Crystal/Go é mais rápido, vamos trocar?").
- Paralelizar muitas chamadas de rede em Ruby ou Crystal.
- Montar um benchmark justo entre implementações.

## Regras práticas
1. Antes de culpar a linguagem, compare algoritmos equivalentes: a primeira comparação era injusta porque o Elixir usava um algoritmo melhor. [A]
2. Para I/O em massa, use pool fixo de workers puxando de uma fila, não lotes em rajada (que esperam o mais lento de cada lote). [A]
3. Ao juntar resultados de várias threads num mesmo array, sincronize com Mutex. [A]
4. Separe nos benchmarks o que é rede do que é CPU: rode com cache HTTP ligado para medir só o processamento, e desconte o tempo de inicialização. [A]
5. Para trabalho CPU-bound puro, binário compilado (Crystal) vence; para o processo total com rede, outros fatores dominam (stdlib de rede, cliente HTTP, parser). [A]
6. JRuby paga inicialização e aquecimento da JVM; `--dev` reduz isso em scripts curtos. [A]
7. Torne o experimento reproduzível: modo de teste, repositórios públicos, comandos documentados. [A]
8. Em linguagem pré-1.0, espere bugs de stdlib (ex.: resolvedor DNS do Crystal) e contorne explicitamente (`/etc/hosts`). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Algoritmo diferente faz uma diferença enorme onde importa" | Ruby caiu de 57 s para 27 s | 2016 | Sim |
| Elixir vence o processo total por margem grande | 15 s vs 21–30 s | 2016 | Retrato da época |
| Crystal é o mais rápido em CPU (1,35 s vs Elixir 2,2 s, Ruby 6 s) | Binário otimizado | 2016 | Provavelmente ainda; Ruby 3 com YJIT encurtou distância [C] |
| Stdlib de rede do Crystal ainda imatura | Pré-1.0 | 2016 | Crystal 1.0 saiu em 2021 [C] |
| Deveria ter usado concurrent-ruby | Problemas com FixedThreadPool | 2016 | Sim, concurrent-ruby é o padrão hoje [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| gem `thread` (Thread.pool) | Pool de threads Ruby | — | Hoje | Ruby/JRuby | Abandonada; use concurrent-ruby [C] |
| concurrent-ruby | Pools, futures | Concorrência em Ruby | — | Ruby/JRuby | Atual |
| Crystal + fibers/channels | Concorrência leve compilada | CLI e serviços rápidos | Quando precisa de ecossistema grande | Linux/macOS (Windows recente) [C] | Atual (1.x), nicho |
| fiberpool (shard do Akita) | Pool de fibers em Crystal | — | — | Crystal | Precisa conferir manutenção [C] |
| JRuby `--dev` | Inicialização mais rápida | Scripts curtos | Servidores longos (perde otimização) [C] | JVM | Atual |
| Elixir | Pipeline concorrente | I/O massivo | — | BEAM | Atual |

## Receitas e comandos
```ruby
pool = Thread.pool(@config.download_batch_size)
mutex = Mutex.new; results = []
collection.each { |item| pool.process { r = block.call(item); mutex.synchronize { results += r } } }
pool.shutdown
```
```bash
time bin/manga-downloadr --test          # só fetch, sem baixar imagens
time bin/manga-downloadr --test --cache  # rodar 2x para medir só CPU
time jruby --dev -S bin/manga-downloadr --test
```

## Como o Akita decidiria (heurísticas)
- Se o PM propuser reescrever em linguagem "mais rápida" por desempenho, ele primeiro corrigiria o algoritmo de concorrência e mediria. [A]
- Se o PM pedir benchmark entre opções, ele exigiria algoritmo equivalente, separação rede/CPU e reprodutibilidade. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** algoritmo > linguagem; benchmark separado por fase; reprodutibilidade.
- **Concordo em parte:** "Elixir é muito rápido" no parsing: ele usou 331% de CPU (paralelismo em vários núcleos), enquanto Ruby MRI usou ~100%; a comparação mede também paralelismo, não só velocidade bruta. [C]
- **Discordo / alternativa:** para pools em Ruby moderno, `concurrent-ruby` ou a gem `async` (fibras) são mais robustos que a gem `thread`. [C]

## Termos explicados para o PM
- **Rajada (burst) vs pool:** mandar 50 pedidos, esperar todos, mandar mais 50 × manter sempre 50 trabalhando e repor quem termina.
- **Mutex:** "tranca" que deixa só uma thread mexer num dado por vez.
- **Fiber:** tarefa leve que cede a vez ao esperar I/O.
- **Warm up da JVM:** a máquina virtual Java fica mais rápida depois de rodar um tempo e otimizar o código.

## Ligações
- Ex Manga Downloadr - Parte 2: Poolboy ao resgate!: https://akitaonrails.com/2015/11/19/ex-manga-downloadr-parte-2-poolboy-ao-resgate/
- Tentando igualar o Fast Blank em C usando Crystal: https://akitaonrails.com/2016/07/06/tentando-igualar-fast-blank-em-c-usando-crystal/
- Ex Manga Downloadr - Parte 6: A Ascensão do FLOW: https://akitaonrails.com/2017/06/13/ex-manga-downloadr-parte-6-a-ascensao-do-flow/
- [Small Bites] Tirando Proveito de Threads em Ruby: https://akitaonrails.com/2014/07/15/small-bites-tirando-proveito-de-threads-em-ruby/
