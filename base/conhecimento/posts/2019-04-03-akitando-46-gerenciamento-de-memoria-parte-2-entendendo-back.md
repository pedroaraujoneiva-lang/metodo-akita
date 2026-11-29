# [Akitando] #46 - Gerenciamento de Memória (Parte 2) | Entendendo Back-end para Iniciantes (Parte 6)

- **Fonte:** https://akitaonrails.com/2019/04/03/akitando-46-gerenciamento-de-memoria-parte-2-entendendo-back-end-para-iniciantes-parte-6/ · vídeo https://www.youtube.com/watch?v=DGU1awKrNiA
- **Data:** 03/04/2019 · **Tipo:** transcrição Akitando #46
- **Situação em 2026:** Atemporal (conceitos) · contagem de referências, mark-and-sweep, GC geracional, compactação e a troca CPU × memória seguem iguais; alguns retratos mudaram (Ruby compacta desde 2.7, Java tem ZGC/Shenandoah com pausas mínimas, PermGen sumiu no Java 8).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Garbage collector é um alocador em user-land que troca CPU por memória; quase todo vazamento em produção vem do código (carregar arquivos ou tabelas inteiras), não da falta de tuning; GC raramente devolve memória ao sistema, então picos de consumo deixam o processo inchado para sempre.

## Quando a LLM deve consultar este cartão
- App em produção consome cada vez mais memória ou tem pausas.
- Ler arquivo grande, exportar relatório, consultar tabela grande.
- Decidir entre app nativo e app "casca de navegador" (Electron, híbrido).
- Avaliar tuning de GC/alocador (Ruby, Java, Python).

## Regras práticas
1. Não carregue arquivos inteiros na memória: verifique o tamanho e leia em stream/pedaços quando for grande. [A]
2. Não puxe tabelas inteiras: use `WHERE` certo e `LIMIT`/lotes (em Rails, `find_each`). [A]
3. Teste com volume de produção; "na minha máquina funciona" com 10 linhas esconde o problema. [A]
4. Picos de memória incham o heap e o GC normalmente não devolve ao sistema; ache e elimine os picos. [A]
5. Antes de fazer tuning de GC, corrija o código; configuração padrão serve para 99% dos casos; tuning só depois de medir exaustivamente em produção. [A]
6. Em Ruby/Python no Linux com glibc, `MALLOC_ARENA_MAX=2` reduz desperdício de memória (recomendação do Heroku/Phusion) ou use jemalloc. [A]
7. Com contagem de referências (Swift, Objective-C, Python), quebre ciclos com referências fracas (`weak`/`unowned`). [A]
8. Nunca escreva seu próprio alocador sem muito tempo e dinheiro. [A]
9. Em celular não há swap: excesso de memória vira app morto pelo OOM Killer; prefira nativo bem feito a casca web quando memória importa. [A]
10. "Quanto mais conveniente, menos eficiente": GC e apps em Electron trocam memória/CPU por produtividade. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Prefere programas nativos a apps em casca de navegador (Slack, Spotify, Atom) | Consumo de memória crescente | 2019 | Opinião; Electron continua dominante; Tauri é alternativa leve [C] |
| Ponteiros expostos dificultam GC com compactação (Go, Ruby, Python) | Endereços fixos | 2019 | Em parte: Ruby compacta desde 2.7 (com objetos "pinados") [C] |
| Multiplicador de arenas do glibc é alto por foco enterprise da Red Hat | Opinião de Hongli Lai | 2019 | Hipótese de terceiros |
| Entender máquina e SO "divide as crianças dos adultos" | Discussões sem base | 2019 | Sim (tema recorrente) |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ARC (Swift/Objective-C) | Contagem de referências automática | Apps Apple | — | iOS/macOS | Atual |
| NSAutoreleasePool / `@autoreleasepool` | Liberar objetos em lote | Loops que criam muitos objetos | — | Apple | Atual |
| Smart pointers (C++) | Contagem/posse automática | C++ moderno | — | Qualquer | Atual |
| GC da JVM (Parallel, CMS, G1) | Coleta geracional | Java/Kotlin/Scala | — | JVM | CMS removido (Java 14); G1 padrão; ZGC/Shenandoah para pausas baixas [C] |
| GC do Ruby (incremental, geracional) | Coleta | Ruby | — | Ruby | Atual; compactação desde 2.7 [C] |
| `RUBY_GC_HEAP_INIT_SLOTS`, `MALLOC_ARENA_MAX` | Tuning | Após medir | Antes de corrigir o código | Ruby/glibc | Atuais |
| Electron (Slack, Atom) | Desktop com tecnologia web | Produtividade | Pouca memória | Desktop | Atual; Atom descontinuado (2022) [C] |

## Receitas e comandos
```bash
export MALLOC_ARENA_MAX=2   # Ruby/Python com glibc, servidores pequenos
```
```ruby
User.where(ativo: true).find_each(batch_size: 1000) { |u| processa(u) }   # [C] em vez de .all
File.foreach("grande.csv") { |linha| processa(linha) }                   # [C] stream, linha a linha
```

## Como o Akita decidiria (heurísticas)
- Se a memória do servidor sobe com o tempo, ele procuraria primeiro o código que carrega dados demais, depois testaria arenas/jemalloc. [A]
- Se o PM quiser app móvel em casca web por conveniência, ele alertaria para consumo de memória e OOM; preferiria nativo quando a experiência importa. [A]
- Se a LLM gerar `Model.all.each` ou `File.read` em arquivo de tamanho desconhecido, ele trocaria por lotes/stream. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** código > tuning; streams e lotes; troca conveniência × eficiência.
- **Concordo em parte:** casca web "é sempre ruim": para equipes pequenas, React Native/Flutter/Electron entregam rápido e são aceitáveis na maioria dos casos. [C]
- **Discordo / alternativa:** nada central além das correções.

## Correções
| No original | Correto |
|---|---|
| Ruby e Python "não podem ser copy/compact collectors" | Ruby tem compactação desde 2.7 (`GC.compact`, automática opcional) [C] |
| Geração "Permanent"/Permsize no Java | PermGen foi removido no Java 8 e substituído por Metaspace (que guarda metadados de classes, não objetos "promovidos") [C] |
| Erlang evita pausas com "tracing collector" tri-color | O GC do Erlang é por processo (cada processo tem seu heap), o que deixa as pausas pequenas e locais; tri-color é técnica geral de marcação incremental [C] |
| Objetos promovidos à geração permanente "podem ser esquecidos" | Gerações antigas também são coletadas (com menos frequência) [C] |

## Termos explicados para o PM
- **Garbage collector:** parte da linguagem que libera sozinha a memória que ninguém usa mais.
- **Contagem de referências:** cada objeto conta quantos o usam; chegou a zero, é liberado.
- **Mark and sweep:** marcar o que não está em uso e depois varrer.
- **GC geracional:** olhar com mais frequência para objetos novos, que morrem cedo.
- **Stop the world:** pausa do programa enquanto o coletor trabalha.
- **Compactação:** juntar os objetos para eliminar buracos na memória.
- **Stream:** ler/processar aos pedaços em vez de tudo de uma vez.

## Ligações
- Akitando #45 - Gerenciamento de Memória (Parte 1): https://akitaonrails.com/2019/03/27/akitando-45-gerenciamento-de-memoria-parte-1-entendendo-back-end-para-iniciantes-parte-5/
- Akitando #44 - Concorrência e Paralelismo (Parte 2): https://akitaonrails.com/2019/03/20/akitando-44-concorrencia-e-paralelismo-parte-2-entendendo-back-end-para-iniciantes-parte-4/
- [Heroku Tips] Usando Followers do Heroku Postgresql: https://akitaonrails.com/2014/11/10/heroku-tips-usando-followers-do-heroku-postgresql/
