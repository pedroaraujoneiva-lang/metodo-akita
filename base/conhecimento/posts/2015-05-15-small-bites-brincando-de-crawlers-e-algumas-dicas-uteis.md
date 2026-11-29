# [Small Bites] Brincando de Crawlers e algumas Dicas Úteis

- **Fonte:** https://akitaonrails.com/2015/05/15/small-bites-brincando-de-crawlers-e-algumas-dicas-uteis/
- **Data:** 15/05/2015 · **Tipo:** tutorial curto (script)
- **Situação em 2026:** Datado · as dicas (Bundler em scripts, cliente HTTP abstrato, requisições paralelas, parser JSON rápido, threads para I/O e processos para CPU) valem; a API do Slack mudou e o token não vai mais na URL. A explicação sobre a GVL tem um erro importante.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Para scripts que consomem APIs em massa: use Bundler, Faraday com adaptador paralelo (Typhoeus), parser JSON rápido (Oj) e a gem Parallel — threads para espera de rede/disco, processos para cálculo pesado.

## Quando a LLM deve consultar este cartão
- Escrever crawler, script de importação/exportação ou automação de API.
- Decidir entre threads e processos em Ruby (ou Python).

## Regras práticas
1. Mesmo em scripts pequenos, use Bundler (dependências declaradas). [A]
2. Use um cliente HTTP com interface abstrata (Faraday) para trocar o adaptador (ex.: um em produção, outro em teste). [A]
3. Paralelize requisições de rede; cuidado para não acumular respostas demais na memória (grave em armazenamento externo). [A]
4. Para JSON pesado, use parser rápido (Oj, extensão em C; não roda em JRuby). [A]
5. Trabalho I/O-bound (rede, arquivos): threads ajudam mesmo com a GVL. CPU-bound: use processos (fork, `in_processes`). [A]
6. Meça para confirmar que está realmente paralelo. [A]
7. Leia o token de API de variável de ambiente, não do código. [A, no script]
8. Respeite limites de taxa da API (o script dispara milhares de requisições em paralelo). [C]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Com a GVL "não precisamos nos preocupar com estado global compartilhado" | GIL protege o interpretador | 2015 | **Incorreto**: a GVL protege o interpretador, não o seu código; use Mutex/Queue ou coleções thread-safe [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Faraday | Cliente HTTP abstrato | Integrações | — | Ruby | Atual |
| Typhoeus | HTTP paralelo (libcurl) | Muitas requisições | — | Ruby | Atual (menos usado; hoje também `async-http`) [C] |
| Oj | JSON rápido | Muito JSON | JRuby | Ruby | Atual (a gem `json` padrão ficou bem mais rápida) [C] |
| Parallel | Iterar em threads/processos | Scripts, ETL | — | Ruby | Atual |
| Dalli/Memcached, Redis | Acumular resultados fora da memória | Volumes grandes | — | — | Atuais |

## Receitas e comandos
```ruby
Parallel.each(items, in_threads: 10)   { |i| fetch(i) }   # I/O-bound
Parallel.map(items, in_processes: 4)   { |i| crunch(i) }  # CPU-bound
results = Queue.new   # coleção thread-safe para juntar resultados [C]
```

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para baixar/atualizar milhares de registros de uma API, a LLM paraleliza com limite de concorrência e mede. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Correções abaixo**; o resto é útil.

## Correções
| No original | Correto |
|---|---|
| "não precisamos nos preocupar com estado global compartilhado" sob a GVL | Precisa sim; `files_ids <<` e `errors <<` de várias threads devem usar Mutex ou Queue [C] |
| `puts responses.map do ... end` | O bloco `do...end` se liga ao `puts`, não ao `map`; use chaves `{ }` ou parênteses [C] |
| Token de API na query string | APIs atuais exigem cabeçalho `Authorization: Bearer` [C] |

## Termos explicados para o PM
- **Crawler:** programa que visita páginas/APIs automaticamente para coletar dados.
- **I/O-bound vs CPU-bound:** tarefa que passa tempo esperando rede/disco vs tarefa que passa tempo calculando.
- **GVL/GIL:** trava do interpretador que impede duas threads de executar código Ruby ao mesmo tempo.

## Ligações
- Conversando com Joshua Peek — https://akitaonrails.com/2008/09/27/conversando-com-joshua-peek/
- Minha primeira semana aprendendo Elixir — https://akitaonrails.com/2015/11/03/my-first-week-learning-elixir/
