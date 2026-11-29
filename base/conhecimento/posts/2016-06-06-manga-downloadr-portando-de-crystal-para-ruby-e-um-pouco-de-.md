# [Manga-Downloadr] Portando de Crystal para Ruby (e um pouco de JRuby)

- **Fonte:** https://akitaonrails.com/2016/06/06/manga-downloadr-portando-de-crystal-para-ruby-e-um-pouco-de-jruby/ (código: akitaonrails/cr_manga_downloadr e akitaonrails/manga-downloadr)
- **Data:** 06/06/2016 · **Tipo:** benchmark / experimento
- **Situação em 2026:** Atemporal na lição principal (arquitetura e algoritmo pesam mais que a linguagem; Ruby lida bem com I/O concorrente apesar do GIL); números e versões (Ruby 2.3, JRuby 9.1, Crystal 0.x) são datados.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
O mesmo crawler em Elixir, Crystal, Ruby e JRuby mostrou que Elixir venceu (15 s × ~45–60 s) não por ser mais rápido, mas por usar um fluxo contínuo com pool de 50 workers, enquanto as outras versões usavam lotes que esperam a requisição mais lenta; Ruby com threads ficou no mesmo nível do Crystal porque o trabalho é de I/O.

## Quando a LLM deve consultar este cartão
- **"Vamos trocar de linguagem por desempenho?"**
- Implementar downloads/requisições concorrentes em Ruby.
- Entender o GIL do Ruby (threads × processos).

## Regras práticas
1. Antes de culpar a linguagem, revise o algoritmo e a arquitetura: fluxo contínuo com pool de workers vence "rajadas" em lotes que esperam o mais lento. [A]
2. Ruby (MRI) tem GIL: threads não rodam código Ruby em paralelo, mas I/O libera o lock; para tarefas de I/O (HTTP, arquivos, sockets) threads funcionam bem. [A]
3. Para CPU intensiva em Ruby, use vários processos (fork; gem `parallel`; modo workers do Puma). [A] (Ruby 3: Ractors, ainda experimentais [C])
4. Ao acumular resultados de várias threads num array compartilhado, proteja com Mutex. [A] (ou use `Queue`/`Thread#value` [C])
5. Limite a concorrência pelo que o serviço externo aguenta, não pelo que a linguagem permite. [A]
6. Tipos estáticos (Crystal) pegam chamadas em nil em tempo de compilação e reduzem a quantidade de testes de permutação; não eliminam specs. [A]
7. Partes que exigem muitas anotações de tipo costumam ser espertas demais ou complexas por natureza: candidatas a mais testes. [A]
8. Teste de desempenho deve ser justo (mesmo algoritmo) antes de comparar linguagens. [A]
9. Experimente JRuby quando houver concorrência: foi o mais rápido entre as versões em lotes. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Portar Crystal → Ruby foi quase trivial (99% Ruby sem os tipos) | Stdlib muito parecida | 2016 | Sim |
| Não descarte Ruby; experimente JRuby mais vezes | Benchmark de I/O | 2016 | Sim |
| Elixir facilita fluxos contínuos; Crystal/CSP facilita rajadas | Arquitetura natural de cada um | 2016 | Opinião razoável [D] |
| Discutir tipos "a década inteira" é chato | Pragmatismo | 2016 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby MRI (Thread, Mutex, Net::HTTP) | I/O concorrente | Crawlers, integrações | CPU pesada em threads | Linux/macOS | Ativo |
| JRuby | Threads reais | Concorrência | Gems só com extensão C | JVM | Ativo |
| Crystal (HTTP::Client, XML, Fibers, Channels, Generics) | Versão compilada | — | — | Linux/macOS | Nicho |
| Elixir + Poolboy | Pool de 50 workers | — | — | BEAM | — |
| gem `parallel`, WebMock, Typhoeus, Sidekiq.cr | Processos, mock HTTP, HTTP paralelo, filas | — | — | Ruby/Crystal | Ativos (exceto Sidekiq.cr pouco usado) [C] |

## Receitas e comandos
```ruby
# Pool simples com fila (fluxo contínuo) em Ruby [C]
queue = Queue.new; links.each { queue << _1 }
results = Queue.new
workers = 40.times.map do
  Thread.new { while (l = (queue.pop(true) rescue nil)) do results << fetch(l) end }
end
workers.each(&:join)
```
```ruby
# Gemfile para rodar no JRuby (forma do post)
ruby "2.3.0", engine: "jruby", engine_version: "9.1.1.0"
```

## Como o Akita decidiria (heurísticas)
- Lento com muitas chamadas de rede: pool de workers com fila contínua antes de trocar de linguagem. [A/D]
- Processamento de CPU em Ruby: processos paralelos ou mover só o trecho crítico para linguagem compilada. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** "arquitetura > linguagem" e a explicação do GIL.
- **Concordo em parte:** comparar com rede real e um site instável introduz muito ruído; repetir várias vezes e usar mediana. [C]
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "GIL proíbe código de rodar concorrentemente" | Proíbe execução **paralela** de código Ruby; concorrência (intercalada) existe. O nome oficial é GVL [C] |
| "Threads são inicializadas em estado pausado" | Em Ruby, `Thread.new` já começa a executar; `join` só espera [C] |

## Termos explicados para o PM
- **GIL/GVL:** trava que deixa só uma thread executar código Ruby por vez.
- **I/O intensivo × CPU intensivo:** passa o tempo esperando rede/disco × passa o tempo calculando.
- **Mutex:** cadeado que garante que só uma thread mexa num dado por vez.
- **Generic:** classe ou função que funciona para vários tipos, definidos na hora do uso.

## Ligações
- "Flertando com Crystal" (2016), "Ex Manga Downloadr, um exercício com Elixir" (2015), "Conversando com Ola Bini (JRuby)" (2007), mesmo lote.
