# [Akitando] #94 - O que vem DEPOIS do Hello World | Consertando meu C

- **Fonte:** https://akitaonrails.com/2021/03/22/akitando-94-o-que-vem-depois-do-hello-world-consertando-meu-c/ · vídeo https://www.youtube.com/watch?v=YyWMN_0g3BQ
- **Data:** 22/03/2021 · **Tipo:** transcrição Akitando #94
- **Situação em 2026:** Atemporal · Estruturas de dados (array, lista ligada, hashtable, pilha, fila) e complexidade Big O são base permanente.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Depois de corrigir os erros do #93, ele mostra por que existem tantas coleções (array, lista ligada, hashtable), introduz Big O e ensina que todo código é um algoritmo com melhor, pior e caso médio; não existe bala de prata, o trabalho é escolher.

## Quando a LLM deve consultar este cartão
- Código lento só com dados reais/produção ("na minha máquina rodava").
- Escolher estrutura: lista, dicionário/mapa, conjunto, fila.
- Processar muitos registros (milhares a milhões de linhas do banco ou de arquivos).
- Decidir se implementa uma estrutura própria ou usa a da linguagem.
- Filas de jobs, controle de carga, processamento em segundo plano.
- Problemas de rota/otimização (caixeiro viajante): coleta de lixo, roteirização de veículos.
- Servidor que vaza memória e é derrubado (OOM).

## Regras práticas
1. Se sabe quantos itens terá, pré-aloque o array/lista com esse tamanho; crescer aos poucos custa cópias e memória. [A]
2. Precisa buscar por chave? Use o dicionário/hash nativo da linguagem (busca média O(1)). Precisa acessar por posição? Array. Insere/remove muito no meio e percorre em ordem? Lista ligada. [A]
3. Nunca reimplemente em Python/JS/Ruby puro uma estrutura que a linguagem já tem (o `dict` do CPython tem mais de 5 mil linhas de C otimizado). Implemente só para aprender. [A]
4. Teste com volume realista (mil, cem mil, um milhão de itens). Com 10 itens todo algoritmo parece igual. [A]
5. Desconfie da primeira versão: ela tende a ser quadrática (laço dentro de laço sobre os mesmos dados). [A]
6. Não compare algoritmos só pelo Big O; olhe o pior caso e o perfil dos dados. Um algoritmo um pouco mais lento, mas com pior caso seguro, pode ser melhor (por isso Python usa Timsort, não quicksort). [A]
7. Problemas de rota com muitos pontos (caixeiro viajante) não têm solução exata barata (NP-difícil); use heurísticas ou bibliotecas de otimização, não força bruta. [A NP · C ferramentas]
8. Use filas para segurar trabalho que não dá para fazer de uma vez: requisições, jobs em segundo plano, controle de paralelismo em sistemas distribuídos. [A]
9. Em programa de longa duração (servidor, navegador), libere memória (`free` em C; em linguagens com GC, não segure referências à toa); senão o OOM Killer mata o processo. [A]
10. Use constante com nome em vez de número mágico (`#define HASH_SIZE 100`). [A]
11. Cuidado com copiar e colar: foi assim que ele deixou valores fixos no exemplo do #93. [A]
12. Estude um livro de algoritmos e estruturas de dados (qualquer bom; Cormen é a referência sugerida). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Algoritmos e estruturas de dados são obrigatórios para avançar | Sem eles você não sabe por que escolher X ou Y | 2021 | Sim |
| Swift (ARC) e Rust (borrow checker) têm o melhor equilíbrio de memória | Sem GC, sem gestão manual | 2021 | Sim |
| Não existe bala de prata | Cada algoritmo/arquitetura serve a um problema | Cita Mythical Man-Month | Sim |
| Não recomenda Knuth para iniciante | Caro e difícil | 2021 | Sim |
| Livro do Wirth está defasado; Cormen é melhor | — | 2021 | Sim |
| Big Omega/Theta interessam mais ao acadêmico | Programador precisa da noção de ordem de grandeza | 2021 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `objdump -h` | Ver segmentos do ELF (.text, .rodata, .bss) | Estudo | — | Linux | Atual |
| OOM Killer | Mata processo que estoura memória | — | — | Linux | Atual |
| ARC (Swift) / borrow checker (Rust) | Memória sem GC | Sistemas, apps nativos | — | — | Atuais |
| Stackless Python | Python sem pilha de C | Curiosidade | Projetos comuns | — | Nicho, praticamente parado [C] |
| Java Collections (ArrayList, LinkedList, HashSet...) | Coleções prontas | Sempre preferir às próprias | — | JVM | Atuais |
| CPython `dict` | Hashtable nativa | Sempre | — | Python | Atual |
| Timsort | Ordenação estável | Padrão em Python/Java (objetos)/V8 | — | — | Atual (Python 3.11+ usa a política "powersort" de merge) [C] |
| Livros: Cormen (CLRS), Knuth (TAOCP), Wirth | Estudo | Cormen para estudo sério | Knuth para iniciante | — | Knuth já publicou o volume 4B (2022) [C] |

## Receitas e comandos
Hashtable didática em C: array fixo de 100 posições; cada posição guarda uma lista ligada; índice = `djb2(chave) % 100`; colisões vão para o fim da lista. [A]
```c
unsigned long hash = 5381;
while ((c = *key++)) hash = ((hash << 5) + hash) + c;  // hash*33 + c
return hash % HASH_SIZE;
```
Bubble sort: n(n−1)/2 comparações (15 itens = 105) → O(n²). [A]
**Atenção:** os exemplos do vídeo usam `malloc` sem zerar memória; `previous`/`next` e o array do hash podem conter lixo. Use `calloc` ou inicialize com `NULL`. [C]

## Como o Akita decidiria (heurísticas)
- Se o PM reclamar que "ficou lento quando entrou dado real", ele procuraria complexidade quadrática e estrutura errada antes de culpar linguagem ou framework. [A]
- Se alguém propuser escrever um hashtable/ordenação própria em linguagem de alto nível, ele mandaria usar a nativa. [A]
- Se o PM pedir roteirização ótima de caminhões para muitos endereços, ele explicaria que é problema NP-difícil e que precisa de aproximação. [A base · D aplicação]
- Se houver muitas tarefas assíncronas, ele colocaria uma fila com limite de paralelismo. [A]
- Diante de duas soluções que dão o mesmo resultado, ele perguntaria qual a complexidade de cada uma. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** tudo o que é conceito; a ênfase em testar com volume real é a lição mais prática para o PM.
- **Concordo em parte:** "lista ligada insere em O(1) no meio". Só depois de chegar na posição (que é O(n)); e na prática arrays costumam ganhar por causa do cache da CPU. [C]
- **Complemento:** para roteirização há bibliotecas prontas (ex.: Google OR-Tools) que resolvem bem casos reais com heurísticas. [C]

## Correções
| No original | Correto |
|---|---|
| Função de hash ideal tem distribuição "gaussiana/normal" | O ideal é distribuição uniforme (cada posição recebe mais ou menos o mesmo número de chaves); o próprio Akita descreve o efeito certo |
| djb2 soma "o endereço da primeira letra" | Soma o valor (código) do caractere |
| "Exponencial seria 15 ao quadrado = 225" | 15² é quadrático; exponencial seria 2^15 = 32.768 |
| Quicksort sempre fica quadrático com lista ordenada | Só com escolha ingênua de pivô (primeiro/último elemento); implementações reais evitam isso |
| Hashtable com todas as chaves colidindo: inserção vira linear | Correto; acrescente que tabelas reais redimensionam quando enchem [C] |
| Exemplos com `malloc` deixam ponteiros sem inicializar | Use `calloc` ou atribua `NULL` [C] |
| Knuth: "faltam 3 volumes; 4 existem" | Em 2026: volumes 1, 2, 3, 4A e 4B publicados [C] |

## Termos explicados para o PM
- **Estrutura de dados:** jeito de organizar dados na memória (lista, dicionário, fila...).
- **Lista ligada:** cada item aponta para o próximo, como vagões de trem.
- **Hashtable / dicionário:** guarda pares chave → valor e acha pela chave quase instantaneamente.
- **Colisão:** duas chaves caindo na mesma gaveta da hashtable.
- **Pilha (LIFO) / fila (FIFO):** pilha = último que entra sai primeiro (pilha de pratos); fila = primeiro que entra sai primeiro (fila do banco).
- **Big O:** ordem de grandeza de quanto o tempo cresce quando os dados crescem. O(1) constante, O(n) linear, O(n log n), O(n²) quadrático, O(n!) fatorial.
- **NP-difícil:** problema sem solução exata rápida conhecida; resolve-se com aproximações.
- **OOM Killer:** "segurança" do Linux que derruba o programa que comeu memória demais.
- **Segmentos .text, .rodata, .bss:** áreas do executável para código, dados fixos (textos do programa) e variáveis globais zeradas.

## Ligações
- Akitando #93 (o episódio corrigido): https://akitaonrails.com/2021/03/06/akitando-93-hello-world-como-voce-nunca-viu-entendendo-c/
- Akitando #95 (árvores): https://akitaonrails.com/2021/04/06/akitando-95-arvores-o-comeco-de-tudo/
- Akitando #118 (banco de dados e índices): https://akitaonrails.com/2022/05/09/akitando-118-fiz-um-servidor-de-sql-entendendo-banco-de-dados/
- Akitando #110 (filas e escala web): https://akitaonrails.com/2021/12/08/akitando-110-como-fazer-o-ingresso-com-escalar-conceitos-intermediarios-de-web/
