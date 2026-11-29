# [Akitando] #95 - Árvores: O Começo de TUDO | Estruturas de Dados e Algoritmos

- **Fonte:** https://akitaonrails.com/2021/04/06/akitando-95-arvores-o-comeco-de-tudo/ · vídeo https://www.youtube.com/watch?v=9GdesxWtOgs
- **Data:** 06/04/2021 · **Tipo:** transcrição Akitando #95 (fim da trilogia #93-#95)
- **Situação em 2026:** Atemporal · Árvores binárias, Red-Black, AVL, B-Tree/B+Tree e índices de banco funcionam do mesmo jeito.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Árvore é uma lista ordenada organizada de forma não linear: inserir já ordena e buscar custa O(log n) se ela estiver balanceada (Red-Black, AVL); B-Trees/B+Trees levam a mesma ideia para disco e são a base de sistemas de arquivos e de índices de banco de dados, que aceleram leituras e encarecem escritas.

## Quando a LLM deve consultar este cartão
- **Criar ou não criar índices no banco** (PostgreSQL, MySQL, SQLite).
- Consulta lenta com "table scan"/"seq scan".
- Precisa de dados ordenados, busca por faixa (ex.: valores entre X e Y, datas), ranking.
- Escolher entre dicionário (hash) e estrutura ordenada (árvore).
- Calcular disponibilidade (SLA 99,7% x 99,99%).
- Rotas e redes (grafos, caminho mais curto) — ex.: roteirização de coleta.
- Explicar ao PM DOM, AST, sistema de arquivos como árvores.

## Regras práticas
1. Crie índice nos campos usados para buscar/filtrar/ordenar com frequência (chave primária já tem). Não crie índice em tudo: cada índice é uma árvore a mais para atualizar em todo `INSERT/UPDATE/DELETE`. [A]
2. Se a consulta cai em table scan numa tabela grande, investigue índice faltando antes de culpar hardware. [A base · D regra]
3. Para busca exata por chave, hash é o mais rápido; para dados ordenados e consultas por faixa, use estrutura ordenada (árvore, índice B-Tree). [A em parte · C distinção]
4. Árvore só é rápida balanceada; inserir dados já ordenados numa árvore binária simples vira lista ligada (O(n)). Use as implementações balanceadas prontas (`TreeMap` em Java, `std::map` em C++). [A]
5. Mais inserções que buscas → Red-Black; buscas muito mais frequentes e inserção pouco importa → AVL. Na dúvida, Red-Black. [A]
6. Média e distribuição normal só valem para eventos independentes; salários e redes sociais seguem outras distribuições (lei de potência). Não use média cega para esses dados. [A]
7. 99,7% de disponibilidade parece muito, mas é cerca de 1 dia fora do ar por ano; defina SLA sabendo o que o número significa. [A]
8. Para hashtable genérica, use função de hash rápida com distribuição uniforme (djb2 é boa opção simples); SHA-256/512 são para segurança e são mais caros. [A]
9. Em C, inicialize ponteiros com `NULL` ou use `calloc`; `malloc` pode trazer lixo. [A, errata dele mesmo]
10. Erre e corrija rápido; o problema é repetir o mesmo erro. Experientes erram, mas reconhecem antes. [A]
11. Estude os livros (Cormen, Tanenbaum); sozinho ninguém chega em Red-Black ou B-Tree. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Árvore é a estrutura mais importante da matéria | Está em arquivos, DOM, AST, kernel, bancos | 2021 | Sim |
| Red-Black é a escolha padrão; AVL para casos de busca intensa | Trade-off inserção x busca | Atemporal | Sim |
| Linguagens interpretadas deveriam trazer Red-Black nativa | Seria melhor em C do que em Python/JS | 2021 | Opinião; Python continua sem árvore ordenada nativa (há `sortedcontainers`) [C] |
| Índices aceleram leitura e encarecem escrita | Cada índice é uma árvore a rebalancear | Atemporal | Sim |
| Programa lento raramente é culpa da CPU velha | Programas antigos rodavam rápido em hardware pior | 2021 | Sim |
| Quem pula a teoria nunca chega lá sozinho | Rotação e coloração não são intuitivas | 2021 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| BST (árvore de busca binária) | Lista ordenada com busca O(log n) | Estudo | Dados que chegam ordenados (degenera) | — | Conceito |
| Red-Black tree | Árvore balanceada | Muitas inserções | — | Kernel Linux, `std::map`, `TreeMap` | Atual |
| AVL tree | Árvore estritamente balanceada | Busca crítica | Muitas inserções | — | Atual |
| B-Tree / B+Tree | Árvores para disco | Índices, sistemas de arquivos | — | PostgreSQL, MySQL, SQLite, NTFS, APFS, ext4 (variações) | Atual |
| Índices de banco | Acelerar consultas | Campos de busca frequente | Tabelas com escrita massiva e pouca leitura | Qualquer SGBD | Atual |
| djb2, CRC32, SuperFastHash | Funções de hash não criptográficas | Hashtables, checagem | Segurança | — | Hoje xxHash/SipHash são comuns [C] |
| Dijkstra | Caminho mais curto em grafo | Rotas, redes | Grafos com peso negativo [C] | — | Atual |
| Tricolor marking | Marcação em garbage collectors | — | — | Go, JVM etc. | Atual |

## Receitas e comandos
- Ver se a consulta usa índice: `EXPLAIN ANALYZE SELECT ...` (PostgreSQL) — procure "Seq Scan" em tabela grande. [C]
- Criar índice: `CREATE INDEX idx_contratos_data ON contratos (data_assinatura);` [C]
- Percursos de árvore: pré-ordem (raiz, esq, dir), em ordem (esq, raiz, dir → sai ordenado), pós-ordem (esq, dir, raiz). [A]

## Como o Akita decidiria (heurísticas)
- Se o PM disser que uma tela de busca ficou lenta, ele verificaria índices e table scans antes de trocar servidor. [A/D]
- Se o PM pedir "indexa tudo para ficar rápido", ele recusaria: índice custa escrita. [A]
- Se o PM quiser relatório com médias salariais, ele alertaria que média engana em distribuições assimétricas (use mediana). [A base · D mediana]
- Se o PM pedir SLA "99,7%", ele traduziria para tempo fora do ar e perguntaria se é aceitável. [A]
- Se precisar de estrutura ordenada em Java/C++, usaria a biblioteca padrão, não implementação própria. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** índices com parcimônia; balanceamento; aprender teoria; cuidado com médias.
- **Discordo / corrijo:** "busca em árvore é melhor que em hashtable". Para chave exata, hashtable é O(1) médio e vence; árvore vence quando se precisa de ordem ou faixa. [C]
- **Discordo / corrijo:** "o segmento heap da memória é gerenciado pela estrutura de dados heap". São coisas diferentes com o mesmo nome; alocadores usam listas livres, "bins" e às vezes árvores, não um heap binário. [C]
- **Complemento para o PM:** PostgreSQL também tem índices GIN, GiST e BRIN (texto, geografia, séries temporais) além de B-Tree; o padrão continua B-Tree. [C]

## Correções
| No original | Correto |
|---|---|
| Regra empírica: 65% em 1 sigma | 68% (regra 68-95-99,7) |
| Errata dele: exponencial é O(nⁿ) e é mais cara que fatorial | Exponencial é O(2ⁿ) (ou cⁿ); fatorial n! cresce mais rápido que 2ⁿ; nⁿ é ainda maior. A errata original (#94) estava mais certa que esta |
| Errata dele: shift de 5 bits = ×32 | Correto (o #94 dizia ×3); djb2 faz `hash*32 + hash` = ×33 |
| Segmento heap da memória usa a estrutura de dados heap | Não; mesmo nome, coisas diferentes [C] |
| Busca em hashtable é O(n) | O(1) em média; O(n) só no pior caso |
| "B" de B-Tree = Balanced | A origem do "B" nunca foi definida pelos autores (Bayer e McCreight); "balanced" é uma das hipóteses |
| Array de exemplo "de 14 elementos" com laço até 17 | O array tem 13 números; o laço lê fora do array (bug) e `search` não devolve `NULL` no fim |
| Nicolau Wirth | Niklaus Wirth |

## Termos explicados para o PM
- **Árvore binária:** cada item tem até dois filhos (esquerda menor, direita maior).
- **Balanceada:** galhos com alturas parecidas, para nenhuma busca ficar longa.
- **Rotação:** troca de 2 ou 3 ponteiros que reequilibra a árvore.
- **Red-Black / AVL:** dois métodos de manter a árvore equilibrada.
- **B-Tree / B+Tree:** árvores com muitos filhos por nó, feitas para disco; base dos índices de banco.
- **Índice de banco:** um "sumário" ordenado que evita ler a tabela inteira.
- **Table scan:** ler todas as linhas da tabela para achar o que procura.
- **Grafo:** pontos ligados por conexões (rede social, mapa de ruas).
- **Distribuição normal / lei de potência:** "sino" simétrico x poucos casos enormes e muitos pequenos.
- **SLA:** acordo de nível de serviço (ex.: % de tempo no ar).

## Ligações
- Akitando #94 (listas, hashtable, Big O): https://akitaonrails.com/2021/03/22/akitando-94-o-que-vem-depois-do-hello-world-consertando-meu-c/
- Akitando #118 (banco de dados por dentro): https://akitaonrails.com/2022/05/09/akitando-118-fiz-um-servidor-de-sql-entendendo-banco-de-dados/
- Akitando #102 e #103 (sistemas de arquivos): https://akitaonrails.com/2021/07/20/akitando-102-entendendo-sistemas-de-arquivos-fat/ · https://akitaonrails.com/2021/08/03/akitando-103-todos-os-sistemas-de-arquivos-de-fat-a-zfs/
- Akitando #117 (compiladores, AST): https://akitaonrails.com/2022/04/15/akitando-117-linguagem-compilada-vs-interpretada-qual-e-melhor/
