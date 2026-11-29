# [Akitando #140] Desbloqueando o "Algoritmo" do Twitter - Introdução a Grafos

- **Fonte:** https://akitaonrails.com/2023/04/11/akitando-140-desbloqueando-o-algoritmo-do-twitter-introducao-a-grafos/ · vídeo https://www.youtube.com/watch?v=uIflMYQnp8A
- **Data:** 11/04/2023 · **Tipo:** transcrição Akitando #140 (análise de código + aula)
- **Situação em 2026:** Atemporal · grafos, PageRank/HITS, similaridade de cosseno, IDs distribuídos e serialização binária são fundamentos; só os detalhes do repositório do Twitter são de época.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Recomendação em escala é grafos + álgebra linear + estatística, construída em gerações sucessivas; código de produção é ordens de grandeza maior que "clones" de curso e nunca fica pronto.

## Quando a LLM deve consultar este cartão
- O PM quer "recomendações" ("você também pode gostar"), busca por relevância ou "itens parecidos".
- Escolher entre JSON e formato binário (Protobuf, Avro) para comunicação entre serviços.
- Gerar IDs únicos em sistema distribuído (auto-incremento x UUID x Snowflake/ULID).
- Explicar embeddings, busca vetorial e similaridade de cosseno (base de RAG em 2026).
- Avaliar o que se pode concluir lendo código incompleto ou um blog post sobre código.
- Explicar ao PM por que um "clone do Twitter" de tutorial não é o Twitter.

## Regras práticas
1. Antes de afirmar algo sobre um código, confira se o valor está no código executado ou só num README/config de exemplo; siga quem chama quem. Sem build, sem dados e sem testes, a conclusão é "inconclusivo". [A]
2. Não repita blog post sobre código sem checar a fonte; informação incompleta vira "fato" pela repetição. [A]
3. Não perca tempo com bikeshedding (discutir detalhe irrelevante, ex.: um contador de métrica com nome engraçado). [A]
4. Para relevância de texto, represente documentos e consultas como vetores e use produto escalar/similaridade de cosseno; é a base do Lucene/Elasticsearch e dos bancos vetoriais. Para busca textual com ranking, use Lucene/Elastic/Solr em vez de `LIKE '%x%'` no SQL. [A]
5. Use amostragem (random walk) e algoritmos aproximados (ANN, LSH) quando o cálculo exato é caro demais; troca-se um pouco de precisão por muito desempenho. [A]
6. Recomendação baseada em grafo social é um dos poucos casos em que banco relacional claramente não serve em grande escala. [A] Para app pequeno, SQL basta. [D]
7. Prefira expiração por janela de tempo a apagar dados (vale para cache e para grafos de interações recentes). [A]
8. Guarde só a precisão de dado que o produto precisa (ex.: "há 5 horas", não o timestamp exato no grafo em memória). [A]
9. Especialize a solução só depois de ter experiência no problema; o Twitter só fez o GraphJet, com API mínima, na 3ª geração. Evite overengineering de um banco genérico. [A]
10. Em sistema distribuído, não use ID auto-incremental: use IDs com timestamp + nó + sequência (Snowflake, TimeUUID). Eles ordenam por tempo e facilitam particionar. [A] Auto-incremento também tem problema de segurança (enumeração). [A]
11. Para comunicação interna entre serviços em alto volume, prefira serialização binária com schema (Protobuf + gRPC, Avro em streaming); JSON é para APIs que humanos leem e para sistemas pequenos. "Pro ecommerce da esquina, tanto faz." [A]
12. Num projeto novo, escolha a tecnologia que venceu (Protobuf/gRPC), não a que perdeu (Thrift/Finagle), salvo legado. [A]
13. Testes automatizados são documentação viva; código grande sem testes é "uma grande burrice". [A]
14. Sinais de código bom num legado: métodos curtos, baixa complexidade ciclomática, nomes claros, pouco valor fixo no código, configuração separada, comentários onde precisa. [A]
15. Antes de usar regressão linear ou outro modelo, entenda a matemática para saber se se aplica ("nem tudo que parece uma reta é uma reta"). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Rails não escala" é meme; nada da época escalaria para o Twitter | Faltavam Kafka, Cassandra, Redis, AWS madura; problema era de dados/grafos | 2007-2010 | Sim |
| Scala na JVM foi escolha acertada em 2007 | Linguagem moderna + VM madura; C++ seria mais doloroso | 2007 | Sim, em retrospecto; hoje haveria Go, Rust, Elixir [A] |
| Clones de curso são "caixa de sapato" frente ao "Burj Khalifa" | 10x menos código, só front, sem recomendação nem escala | 2023 | Sim |
| Software relevante nunca acaba | 3 gerações só do motor de recomendação | Atemporal | Sim |
| Liberar o código foi marketing do Twitter | Empresa privada não é obrigada | 2023 | Opinião |
| Matemática é opcional para software pequeno, obrigatória para sistemas como este | — | Atemporal | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Apache Lucene / Elasticsearch / Solr | Busca textual com ranking | Qualquer campo de busca sério | Busca trivial em poucos registros | JVM | Atual (Postgres full-text e SQLite FTS5 cobrem casos menores [C]) |
| Bancos vetoriais (Pinecone, Weaviate) | Busca por similaridade de embeddings | Recomendação, RAG | Sem entender a álgebra por trás | Nuvem/servidor | Atual; pgvector é alternativa simples [C] |
| Protobuf + gRPC | Serialização binária e RPC entre serviços | Microsserviços de alto volume, Android | API pública para humanos | Qualquer | Atual |
| Apache Avro | Serialização em streaming (Kafka) | Pipelines Java/Kafka | — | JVM | Atual |
| Thrift / Finagle | Equivalentes do Facebook/Twitter | Só legado | Projeto novo | JVM | Legado |
| Snowflake ID, TimeUUID | IDs únicos distribuídos ordenáveis | Bancos distribuídos | — | Qualquer | Atual (ULID, UUIDv7 também [C]) |
| Hadoop/HDFS/MapReduce/Pig | Big data em lote | Terabytes+ | Projeto pequeno | Cluster | Em declínio, substituído por Spark e data lakes [C] |
| Spark GraphX | Processar grafos distribuídos | Grafos enormes | — | Cluster | Atual |
| Bazel | Build de monorepo | Monorepos grandes | Projetos pequenos | Qualquer | Atual |
| Tokei | Contar linhas de código | Avaliar tamanho de projeto | — | CLI | Atual |
| ONNX | Formato para trocar modelos entre frameworks | Interoperar PyTorch/TensorFlow | — | Qualquer | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "recomendações como a Netflix" num app pequeno, ele explicaria que a versão séria é grafos + ML em várias gerações, e começaria simples (similaridade de cosseno, regras), evoluindo com dados reais. [D]
- Se o PM perguntar "JSON ou Protobuf?", ele diria JSON para app pequeno/API pública e binário para alto volume interno. [A]
- Se o PM trouxer uma notícia "o código mostra que X", ele perguntaria: compila? roda? está no caminho executado? há testes? [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** praticamente tudo; é aula de fundamentos.
- **Concordo em parte:** "JSON é um dos protocolos mais porcaria" entre sistemas. Com compressão e HTTP/2, JSON entre serviços é aceitável em volume médio; o custo de debug do binário existe. Meça antes.
- **Discordo / alternativa:** nada relevante. Em 2026, a parte de embeddings e similaridade de cosseno virou base de RAG com LLMs; este cartão é bom ponto de partida para explicar isso ao PM.

## Correções
| No original | Correto |
|---|---|
| Grafos com "nós e vértices" (vértices como ligações) | Vértice = nó; a ligação chama-se aresta (edge). O Akita alterna os termos |
| Criou a conta "em abril de 2007, durante a Railsconf 2008" | Ano inconsistente na fala; RailsConf em Portland houve em 2007 e 2008 |
| Mergesort criado por Von Neumann para fitas | Von Neumann criou o mergesort (1945); a associação com fitas é uma boa intuição, mas a motivação histórica é discutível [C] |
| Protobuf "tamanho fixo de cada campo" | Protobuf usa codificação de tamanho variável (varints) e tags; não é tamanho fixo |
| Produto escalar com "0 banana vezes 4 bananas" no doc 2 | O doc 2 tinha 3 bananas; o resultado (1) não muda |

## Termos explicados para o PM
- **Grafo:** pontos (nós) ligados por linhas (arestas); ex.: pessoas e quem segue quem.
- **PageRank / HITS:** formas de medir importância num grafo; HITS separa "hub" (quem aponta para muitos, tipo influenciador) de "autoridade" (quem é apontado pelos hubs num tema).
- **Embedding:** transformar algo (texto, usuário) numa lista de números para comparar por proximidade.
- **Similaridade de cosseno:** mede se dois vetores "apontam para o mesmo lado"; quanto mais perto de 1, mais parecidos.
- **Serialização:** transformar dados em bytes para enviar ou guardar.
- **Bikeshedding:** gastar energia discutindo detalhe sem importância.

## Ligações
- [Akitando #84] Dilema Social e Bayes · https://akitaonrails.com/2020/09/30/akitando-84-entendendo-o-dilema-social-e-como-voce-e-manipulado/
- [Akitando #142] Entendendo como ChatGPT funciona · https://akitaonrails.com/2023/06/19/akitando-142-entendendo-como-chatgpt-funciona-rodando-sua-propria-ia/
- Chatting with Blaine Cook (Twitter), 2008 · https://www.akitaonrails.com/2008/6/17/chatting-with-blaine-cook-twitter
