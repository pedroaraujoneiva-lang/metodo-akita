# Pequeno Experimento com Rails sobre JRuby 9.x no Heroku

- **Fonte:** https://akitaonrails.com/2016/06/03/pequeno-experimento-com-rails-sobre-jruby-9-x-no-heroku/
- **Data:** 03/06/2016 · **Tipo:** benchmark
- **Situação em 2026:** Datado · versões (Rails 4.2, JRuby 9.1, Heroku dyno 1X/2X, Boom, PhantomJS/Poltergeist) não existem mais nessa forma; o método de comparar vale.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Trocar o Ruby padrão (MRI) pelo JRuby numa app Rails pequena não trouxe ganho de desempenho, custou o dobro de memória e boot instável; para app pequena ou média, fique no MRI.

## Quando a LLM deve consultar este cartão
- Escolher qual implementação de Ruby usar em produção.
- Dimensionar memória de servidor/contêiner para uma app Rails.
- Configurar Puma (workers x threads) e pool de conexões do banco.
- Fazer ou interpretar um benchmark de HTTP.

## Regras práticas
1. Ao trocar de runtime (ex.: MRI → JRuby), tenha uma suíte de testes antes; foi ela que provou que a troca não quebrou nada. [A]
2. Para app Rails pequena ou média, fique no MRI; o JRuby só compensa com muito tráfego e máquinas grandes, ou usando recursos próprios da JVM. [A]
3. Planeje mais de 1 GB de RAM por servidor Rails; 512 MB estoura fácil, e no JRuby estoura ainda mais. [A]
4. Configure o pool de conexões do banco com pelo menos o número de threads do Puma (`RAILS_MAX_THREADS`); senão threads ficam esperando conexão. [A]
5. No MRI, use alguns workers (processos) e poucas threads; o GIL não impede paralelismo durante espera de I/O, então threads ainda ajudam. No JRuby, desligue workers e `preload_app!` e use mais threads. [A]
6. Use cache sempre que der: é ele que deixou as respostas em dezenas de milissegundos. [A]
7. Não generalize benchmark de um caso só: teste o seu caso. Se o tempo medido pela ferramenta for muito maior que o do log, suspeite de fila/concorrência, não da linguagem. [A]
8. Com MRI, escale na horizontal (várias máquinas pequenas); com JRuby, poucas máquinas grandes. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Para apps pequenas/médias, não recomendo JRuby | Desempenho igual, mais memória, boot lento (erro R10 no Heroku) | 2016, JRuby 9.1, MRI 2.3 | Sim na essência; JRuby segue nicho [C] |
| "GIL impede paralelismo" é meia verdade | MRI paraleliza durante espera de I/O | 2016 | Sim [C: Ruby 3 ainda tem GVL; Ractors seguem experimentais] |
| A linguagem é só uma peça; arquitetura decide | Cache e stack pesam mais que o runtime | Geral | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| MRI (CRuby) | Ruby padrão | Padrão para Rails | — | Qualquer | Atual (Ruby 3.x, com YJIT) [C] |
| JRuby 9.x | Ruby sobre a JVM | Tráfego muito alto, máquinas grandes, integração Java | App pequena; gems com extensão em C | JVM | Vivo, nicho [C] |
| Puma | Servidor web Rails | Padrão | — | Qualquer | Atual |
| Heroku dynos 1X/2X | Hospedagem | — | — | PaaS | Planos mudaram; plano grátis acabou em 2022 [C] |
| Boom / Loader.io | Teste de carga HTTP | Benchmark | — | CLI | Boom virou `hey`; alternativas: `wrk`, `k6`, `oha` [C] |
| Memcachier / dalli | Cache | Cache de fragmentos | — | — | Hoje Rails usa Solid Cache ou Redis [C] |

## Receitas e comandos
- Gemfile com gems pareadas por plataforma: `gem 'pg', platforms: :ruby` e `gem 'activerecord-jdbcpostgresql-adapter', platforms: :jruby`. [A]
- Puma: só ativar `workers` e `preload_app!` se `WEB_CONCURRENCY > 1`; `threads` lido de `RAILS_MAX_THREADS`; `on_worker_boot { ActiveRecord::Base.establish_connection }` (Rails 4.1+). [A; em Rails 7+ o `establish_connection` não é mais necessário — conferir C]
- Benchmark: `boom -n 200 -c 50 http://site/` (200 requisições, 50 simultâneas). [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "vamos trocar de linguagem/runtime para ficar mais rápido", ele mediria primeiro e provavelmente diria que a arquitetura (cache) pesa mais. [A]
- Se a app é pequena, ele escolheria o caminho padrão e barato (MRI, servidor pequeno, escalar horizontal). [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** testes antes de trocar runtime; medir em vez de supor; pool ≥ threads.
- **Concordo em parte:** "mais de 1 GB por servidor" — com Ruby 3 + jemalloc e menos gems, apps pequenas cabem em 512 MB; meça. [C]
- **Discordo / alternativa:** para ganhar desempenho em Ruby hoje, ligue o YJIT (JIT do próprio MRI) antes de pensar em JRuby: ganho sem trocar gems. [C]

## Correções
| No original | Correto |
|---|---|
| "não consegui passar muito de 14 rpm" | Os números mostram ~12–13 requisições por **segundo** (rps), não por minuto |

## Termos explicados para o PM
- **MRI / JRuby:** duas "máquinas" que executam Ruby; a MRI é a oficial, a JRuby roda dentro da máquina virtual do Java.
- **Worker x thread:** worker é uma cópia inteira do programa (gasta memória); thread é uma linha de execução dentro da mesma cópia (gasta pouco).
- **GIL:** trava que impede duas threads Ruby de calcularem ao mesmo tempo; não impede que uma espere o banco enquanto outra trabalha.
- **Pool de conexões:** quantas conexões abertas com o banco a app mantém, como guichês de atendimento.

## Ligações
- Post citado sobre cache: https://www.akitaonrails.com/2015/05/20/dynamic-site-as-fast-as-a-static-generated-one-with-raptor
