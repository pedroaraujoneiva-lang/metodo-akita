# [Small Bites] Tirando Proveito de Threads em Ruby

- **Fonte:** https://akitaonrails.com/2014/07/15/small-bites-tirando-proveito-de-threads-em-ruby/
- **Data:** 15/07/2014 · **Tipo:** tutorial curto
- **Situação em 2026:** Atual (o princípio) · Datado (o código) · threads Ruby continuam ótimas para I/O apesar do GVL; mas o código usa `open` de URL (removido no Ruby 3), desliga verificação SSL e cria threads sem limite.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O GIL/GVL do Ruby impede usar vários núcleos de CPU num processo, mas não impede concorrência em I/O: buscar 20 páginas em threads levou 1,6 s em vez de ~20 s (12× mais rápido) com quase nenhuma mudança de código.

## Quando a LLM deve consultar este cartão
- Uma tarefa faz muitas chamadas HTTP, de arquivo ou de banco em sequência (scraping, integração, checagem de links).
- O PM ouviu que "Ruby (ou Python) não tem threads de verdade".
- Escolher entre threads, processos (fork) ou I/O assíncrono.

## Regras práticas
1. Se a lentidão vem de esperar rede/disco, execute as chamadas concorrentemente em threads e espere todas com `join`. [A]
2. Não descarte threads em Ruby por causa do GIL: ele limita CPU a um núcleo por processo, mas enquanto uma thread espera I/O outras rodam. [A]
3. Para CPU-bound em Ruby (MRI), use processos (fork, gem `parallel`), não threads. [A, implícito] Ruby 3 também oferece Ractors. [C]
4. Cuidado com condições de corrida: threads não devem escrever no mesmo recurso ao mesmo tempo sem proteção. [A]
5. Fork é isolado ("thread-safe") mas pesa mais; copy-on-write (Ruby 2.x+) reduz o custo de memória. [A]
6. Coloque timeout em chamadas externas (ele usa 3 s por link). [A] Prefira timeouts da própria biblioteca HTTP (`open_timeout`/`read_timeout`) ao `Timeout.timeout`, que pode interromper código em ponto inseguro. [C]
7. Limite o número de threads com um pool (ex.: 10–20 simultâneas); criar uma thread por item explode com milhares de itens. [C] (No post são ~20 links, então funcionou.) [D]
8. Não faça chamadas de rede dentro de `before_save`; leve para um job em background. [C, coerente com o próprio Akita em 2013]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Threads não funcionam em Ruby" é meia verdade | I/O libera o interpretador | Ruby 2.1 | Sim |
| Gem `parallel` é mais madura que `spawnling` | — | 2014 | `parallel` segue ativa [C] |
| Celluloid é o melhor para actors/I/O assíncrono em Ruby | — | 2014 | Superado; Celluloid abandonado. Hoje: `async` (fibras), concurrent-ruby [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `Thread` (Ruby) | Concorrência de I/O | Várias chamadas de rede | CPU pesado no MRI | Qualquer | Atual |
| Nokogiri | Parsear HTML/XML | Extrair links e títulos | — | Qualquer (extensão nativa) | Atual |
| open-uri `open(url)` | Baixar URL | — | Ruby 3+ (use `URI.open`); risco de injeção de comando com `Kernel#open` | Ruby | Obsoleto nessa forma [C] |
| `fork` / gem `parallel` | Paralelismo por processos | CPU-bound | Windows (sem fork) [C] | Unix | Atual |
| spawnling | Abstração de threads/forks | — | — | Ruby | Pouco mantida [C] |
| Celluloid | Actors | — | Hoje | Ruby | Abandonado [C] |

## Receitas e comandos
Padrão mostrado (Ruby 2.1):
```ruby
pool = links.map { |link| Thread.new { retrieve_title(link) } }
pool.each(&:join)
```
Versão mais segura em 2026 [C]: limitar concorrência (ex.: `concurrent-ruby` `FixedThreadPool`, ou fatiar em lotes de 10), usar `URI.open`/`Net::HTTP` com `open_timeout`/`read_timeout`, e **não** usar `ssl_verify_mode: VERIFY_NONE`.

## Como o Akita decidiria (heurísticas)
- Se o PM disser "a importação demora porque chama a API de 500 clientes uma por uma", ele paralelizaria as chamadas com threads antes de pensar em trocar de linguagem. [D]
- Se a tarefa for cálculo pesado, ele usaria processos, não threads, no Ruby MRI. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** threads para I/O; medir antes e depois (ele mostra o benchmark).
- **Concordo em parte:** "I/O não bloqueia" é impreciso: a thread bloqueia esperando, mas libera o GVL para as outras. O efeito prático descrito está certo. [C]
- **Discordo / alternativa:** desligar verificação SSL (`VERIFY_NONE`) é falha de segurança; aceite a falha do link em vez disso. Em 2026, fibras com a gem `async` fazem o mesmo com menos memória que threads. [C]

## Correções
| No original | Correto |
|---|---|
| "I/O (chamada de rede, arquivo, sockets) não bloqueia" | Bloqueia a thread que espera, mas libera o GVL para outras threads [C] |
| Pior caso "pelo menos 60 segundos" para 20 links com timeout de 3 s | No máximo cerca de 60 s (20 × 3 s), não "pelo menos" [C] |

## Termos explicados para o PM
- **Thread:** uma "linha de execução" dentro do mesmo programa; várias podem esperar respostas ao mesmo tempo.
- **GIL/GVL:** trava do interpretador Ruby (e Python) que deixa só uma thread executar código Ruby por vez.
- **Fork:** criar uma cópia do processo inteiro; isolado, mas mais pesado.
- **Condição de corrida:** bug em que o resultado depende de qual thread chega primeiro.
- **Timeout:** tempo máximo de espera antes de desistir.

## Ligações
- Soluções para um Mundo Assíncrono/Concorrente: https://akitaonrails.com/2013/12/23/solucoes-para-um-mundo-assincrono-concorrente/
- Akitando #43/#44 - Concorrência e Paralelismo
