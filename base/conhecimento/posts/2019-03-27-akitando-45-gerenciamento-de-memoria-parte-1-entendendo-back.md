# [Akitando] #45 - Gerenciamento de Memória (Parte 1) | Entendendo Back-end para Iniciantes (Parte 5)

- **Fonte:** https://akitaonrails.com/2019/03/27/akitando-45-gerenciamento-de-memoria-parte-1-entendendo-back-end-para-iniciantes-parte-5/ · vídeo https://www.youtube.com/watch?v=9AK_1gqEfkQ
- **Data:** 27/03/2019 · **Tipo:** transcrição Akitando #45
- **Situação em 2026:** Atemporal · memória virtual, 32 × 64 bits, fragmentação e alocadores (ptmalloc2, tcmalloc, jemalloc) continuam a base; alguns detalhes estão imprecisos (ver Correções).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
A memória que seu processo "vê" é virtual e só parte dela é utilizável; alocações precisam de blocos contíguos e a memória fragmenta com o tempo; o alocador (malloc do glibc, tcmalloc, jemalloc) decide quanto um servidor de longa duração desperdiça, e trocá-lo pode reduzir uso de memória sem mudar código.

## Quando a LLM deve consultar este cartão
- Um servidor de longa duração (Ruby, Python, C/C++) cresce em memória com o tempo.
- Explicar ao PM por que "tem RAM sobrando" e mesmo assim falta memória.
- Decidir trocar o alocador (jemalloc) de um app Ruby/Python.
- Ler números em hexadecimal/binário, limites de 32 × 64 bits.

## Regras práticas
1. A memória total da máquina não está toda à disposição do processo: parte dos endereços é reservada ao sistema e a bibliotecas compartilhadas. [A]
2. Alocação exige bloco contíguo; liberar e alocar tamanhos diferentes fragmenta a memória, e o processo passa a ocupar mais do que usa. [A]
3. Servidores que rodam por dias tendem a crescer por fragmentação e por código que não devolve memória (leak). Monitore o uso ao longo do tempo. [A + D]
4. Em Ruby/Python no Linux, considere usar jemalloc no interpretador para reduzir fragmentação. [A] Meça antes e depois; em Ruby, `MALLOC_ARENA_MAX=2` é alternativa simples com glibc. [C]
5. Em celulares e Linux, quando a memória acaba, o OOM Killer encerra processos; não conte com memória infinita. [A]
6. Use máquinas 64 bits; em 32 bits um processo fica limitado a ~2–3 GB de endereços. [A]
7. Aprenda a ler hexadecimal e binário com naturalidade (16 F's = maior número de 64 bits; shift à esquerda multiplica por 2). [A]
8. "Saber usar memória diferencia amador de profissional", mesmo em linguagens com GC. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| jemalloc desperdiça menos que tcmalloc e ptmalloc2 | Firefox, Facebook | 2019 | Em geral sim; em 2025 o desenvolvimento ativo do jemalloc foi encerrado pelo autor (precisa conferir); mimalloc (Microsoft) é outra opção [C] |
| Go "reinventa a roda" com alocador próprio inspirado no tcmalloc | — | 2019 | Fato; é escolha de projeto para o GC [C] |
| Ele resolveu um servidor SAP/Java 32 bits fazendo rebase de DLLs | Fragmentação do espaço virtual | 2003 | Histórico |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ptmalloc2 (malloc do glibc) | Alocador padrão | Padrão | Servidores multithread que fragmentam muito | Linux | Atual |
| tcmalloc | Alocador do Google com cache por thread | Serviços C++ | — | Linux | Atual (nova versão) [C] |
| jemalloc | Alocador com baixa fragmentação | Ruby, Redis, servidores longos | — | Linux, BSD | Muito usado; manutenção reduzida (conferir) [C] |
| OOM Killer | Matar processos quando falta memória | — | — | Linux, Android | Atual |
| `ps`, `top`, `htop`, Gerenciador de Tarefas | Ver memória por processo | Diagnóstico | — | Linux/Windows | Atuais |
| PAE | >4 GB em 32 bits | — | Hoje | x86 32 bits | Histórico |

## Receitas e comandos
Ruby com jemalloc [C]:
```bash
sudo apt install libjemalloc2
LD_PRELOAD=/usr/lib/x86_64-linux-gnu/libjemalloc.so.2 bundle exec puma
# ou compilar o Ruby com --with-jemalloc; alternativa: MALLOC_ARENA_MAX=2
```

## Como o Akita decidiria (heurísticas)
- Se o PM disser que o servidor "vai engordando até travar", ele investigaria fragmentação/leak e testaria outro alocador antes de comprar mais RAM. [D]
- Se alguém disser "tem 4 GB, sobra memória", ele lembraria do espaço reservado e da fragmentação. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** memória virtual, fragmentação e alocador como fatores reais de custo.
- **Concordo em parte:** os números (300 ns por malloc, 6× mais rápido) variam muito por carga; meça no seu caso. [C]
- **Discordo / alternativa:** nada central além das correções.

## Correções
| No original | Correto |
|---|---|
| "Rust desde o começo sempre usou jemalloc" | O Rust deixou de usar jemalloc como padrão na versão 1.32 (jan/2019) e passou ao alocador do sistema [C] |
| "2 bits fazem muita diferença, é o quadrado do quadrado" | Cada bit dobra o espaço; 2 bits a mais = 4×. De 42 para 48 bits são 6 bits = 64× (4 TB → 256 TB, números que ele dá corretamente) [C] |
| "A pilha carrega as instruções do programa" | Instruções ficam no segmento de código (text); a pilha guarda endereços de retorno, variáveis locais e parâmetros [C] |
| "free sinaliza ao sistema operacional que o endereço pode ser liberado" | `free` devolve ao alocador; ele só devolve ao sistema às vezes (por isso o processo não "emagrece") [C] |
| Arenas como faixas fixas de endereço por thread; limite 2× núcleos | Arenas são heaps separados para reduzir disputa; o limite padrão é 8× núcleos em 64 bits (2× em 32 bits) [C] |
| Dados "copiados de uma arena para outra" | Memória não é copiada entre arenas; o problema é cada arena reter memória livre e fragmentar (conferir o relato citado) [C] |

## Termos explicados para o PM
- **Memória virtual:** cada programa acha que tem a memória toda só para ele; o sistema traduz para a memória real.
- **Fragmentação:** buracos livres pequenos demais para o que se precisa, como vagas de estacionamento espalhadas.
- **Alocador (malloc):** "gerente" que entrega e recebe de volta pedaços de memória.
- **Stack × heap:** área automática e rápida para dados temporários × área geral para dados que vivem mais.
- **OOM Killer:** mecanismo que fecha programas quando a memória acaba.

## Ligações
- Akitando #46 - Gerenciamento de Memória (Parte 2): https://akitaonrails.com/2019/04/03/akitando-46-gerenciamento-de-memoria-parte-2-entendendo-back-end-para-iniciantes-parte-6/
- Akitando #80 (bits, hexadecimal, pilha): cartão `conhecimento/akitando-080.md`
- Akitando #44 - Concorrência e Paralelismo (Parte 2): https://akitaonrails.com/2019/03/20/akitando-44-concorrencia-e-paralelismo-parte-2-entendendo-back-end-para-iniciantes-parte-4/
