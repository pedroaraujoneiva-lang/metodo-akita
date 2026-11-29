# Flertando com Crystal, a Perspectiva de um Rubyista

- **Fonte:** https://akitaonrails.com/2016/05/31/flertando-com-crystal-perspectiva-de-um-rubyista/
- **Data:** 31/05/2016 · **Tipo:** ensaio técnico + tutorial
- **Situação em 2026:** Datado nos detalhes (Crystal 0.17, `crystal deps`, Boehm GC single-thread); Crystal chegou à 1.0 em 2021 mas continua nicho e o paralelismo multi-thread ainda é recente/experimental (conferir versão atual). O **mapa de quando usar cada linguagem** (Elixir, Go, Rust, Crystal, Java/Clojure) é dos trechos mais úteis do lote.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Crystal é uma linguagem compilada (LLVM), estaticamente tipada com inferência, de sintaxe quase Ruby, com concorrência cooperativa por Fibers e Channels (estilo Go) e macros em tempo de compilação; serve onde Ruby é lento e você usaria Go ou Rust (crawlers, processamento de grandes volumes, APIs muito rápidas), mas não roda código Ruby existente nem substitui Rails.

## Quando a LLM deve consultar este cartão
- **Escolher linguagem por tipo de problema** (sistemas distribuídos, ferramentas de sistema, baixo nível, desempenho com sintaxe Ruby).
- Ruby ficou lento para uma tarefa específica de CPU/I/O em massa.
- Explicar concorrência × paralelismo, fibers, channels, event loop.

## Regras práticas
1. **Sistemas distribuídos e altamente confiáveis:** Elixir/Erlang (OTP); quem não usa acaba reimplementando o que o OTP já tem. [A]
2. **Go:** ferramentas de sistema e orquestração (ex.: ecossistema Docker), microsserviços e crawlers; o Akita não se anima em fazer grandes aplicações nele e não gosta da sintaxe. [A]
3. **Rust:** baixo nível, substituto de C e bibliotecas consumidas por outras linguagens, com segurança de memória; o borrow checker é burocrático para quem vem de Ruby/Python. [A]
4. **Crystal:** entre Rust e Go: binário nativo rápido, concorrência estilo Go, sintaxe Ruby; para tarefas pequenas onde desempenho e concorrência importam (processar gigabytes, crawlear milhares de sites, APIs HTTP rápidas, ex.: Sidekiq.cr, Kemal). [A]
5. **Java/JVM:** ecossistema gigante para sistemas distribuídos (Hadoop, Spark, Cassandra); Clojure vale pela interoperabilidade com Java. [A]
6. Concorrência não é paralelismo: fibers cooperativas num único thread são ótimas para I/O, ruins para CPU pesada (uma fiber pesada bloqueia todas, como no Node.js). [A]
7. Linguagem que nasce single-thread cria ecossistema sem sincronização; adicionar threads depois é arriscado. [A, citando Charles Nutter]
8. Desconfie de benchmarks sintéticos; use-os só como ordem de grandeza. [A]
9. Em linguagem estática, dados como JSON pedem esquema (mapping) ou tipo genérico (`JSON::Any`); esquemas são mais rápidos e seguros. [A]
10. Gerenciador de dependências, testes e estrutura de projeto embutidos na linguagem evitam discussões inúteis. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Hadoop, Spark e Cassandra teriam se beneficiado da arquitetura OTP | Distribuição e tolerância a falhas | 2016 | Opinião |
| Java ainda sofre contra C++ (Cassandra × ScyllaDB) | Desempenho | 2016 | Sim em bancos de alto desempenho [C] |
| Rust pode substituir C em muitos casos | Segurança (Heartbleed) | 2016 | Sim: Rust no kernel Linux, Windows, Android [C] |
| Prefere Crystal a Go/Rust/JS quando possível | Sintaxe agradável | 2016 | Opinião; ecossistema de Crystal é pequeno [C] |
| Crystal ~8× mais rápido que Node.js num servidor HTTP simples | Benchmark sintético | 2016 | Ordem de grandeza plausível; desconfiar [A/C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Crystal (+ Shards, Kemal, Sidekiq.cr) | Compilada com sintaxe Ruby | Utilitários e serviços de alto desempenho para time Ruby | Projetos que dependem de gems Ruby; Windows (suporte chegou tarde) [C] | Linux/macOS | 1.x, nicho [C] |
| Elixir/Erlang (OTP, HiPE) | Distribuídos confiáveis | Alta disponibilidade e concorrência | CPU numérica pesada [D] | BEAM | Ativos; HiPE substituído pelo JIT do OTP 24+ [C] |
| Go | Ferramentas de sistema, serviços | CLIs, infra, microsserviços | — | Qualquer (binário estático) | Muito ativo [C] |
| Rust | Baixo nível seguro | Substituir C/C++, libs nativas | Prototipagem rápida | Qualquer | Muito ativo [C] |
| Java/Scala/Clojure, Akka | JVM | Ecossistema JVM, big data | — | JVM | Ativos (Scala/Akka em declínio) [C] |
| Node.js | Event loop single-thread | I/O | CPU pesada | — | Ativo |
| RubyMotion | Ruby compilado para mobile | — | — | — | Nicho [C] |
| LLVM | Backend de compiladores | — | — | — | Ativo |

## Receitas e comandos
```bash
crystal run test.cr                  # rodar script
crystal build test.cr --release      # binário nativo otimizado
crystal init app meuapp && shards install && crystal spec   # hoje `shards install` substitui `crystal deps` [C]
```
```crystal
pings = Channel(String).new
spawn { pings.send "oi" }
puts pings.receive
```

## Como o Akita decidiria (heurísticas)
- Sistema que não pode cair e tem muitas conexões: Elixir. [A]
- Ferramenta de linha de comando/infra: Go. [A]
- Componente de baixo nível crítico em segurança: Rust. [A]
- Time Ruby precisa de um processador de dados rápido e pequeno: Crystal (ou Go, se o ecossistema importar mais). [A/D]
- App web de negócio: continua Rails (ver "Rails Venceu"). [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o mapa por tipo de problema e a distinção concorrência × paralelismo.
- **Concordo em parte:** apostar em Crystal tem risco de ecossistema e contratação; em 2026, para o mesmo nicho, Go e Rust são escolhas mais seguras, e o próprio Ruby com YJIT/Ractors diminuiu a lacuna em alguns casos. [C]
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| Ruby "hook `included?`" | o callback é `self.included(base)` (sem `?`) [C] |
| JSON.mapping com vírgulas faltando entre campos | exemplo com erros de sintaxe; hoje usa-se `JSON::Serializable` [C] |
| "SimpleHTTPServer 785 rpm a 1.91ms" | números do benchmark parecem inconsistentes (latência menor com vazão menor) [C] |

## Termos explicados para o PM
- **Inferência de tipos:** o compilador descobre o tipo sozinho, sem você escrever.
- **Fiber:** tarefa leve que se pausa voluntariamente para outra rodar.
- **Channel:** "cano" por onde tarefas trocam mensagens.
- **Concorrência × paralelismo:** alternar entre tarefas × executá-las ao mesmo tempo em vários núcleos.
- **Borrow checker:** regra do Rust que verifica, ao compilar, quem pode usar cada pedaço de memória.

## Ligações
- "Personal Thoughts on the Current Functional Programming Bandwagon" (2015), "[Manga-Downloadr] Portando de Crystal para Ruby" (2016), "A Resposta sobre Bun em Rust..." (2026), mesmo lote.
