# [Akitando] #93 - Hello World Como Você Nunca Viu! | Entendendo C

- **Fonte:** https://akitaonrails.com/2021/03/06/akitando-93-hello-world-como-voce-nunca-viu-entendendo-c/ · vídeo https://www.youtube.com/watch?v=Gp2m8ZuXoPg
- **Data:** 06/03/2021 · **Tipo:** transcrição Akitando #93
- **Situação em 2026:** Atemporal · Tipos primitivos, ponto flutuante, stack, heap, ponteiros e structs são iguais em qualquer linguagem moderna.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Usando C, ele mostra o que toda linguagem faz por baixo: inteiros com tamanho e sinal, float como aproximação, arrays contíguos, stack e heap, ponteiros, structs, ponteiros de função (callbacks) e um "objeto" como struct com ponteiros de função; quem só conhece linguagem "cola" acha tudo isso mágica.

## Quando a LLM deve consultar este cartão
- **Qualquer cálculo com dinheiro** (preço, imposto, desconto, saldo, juros).
- Escolher tipo numérico (inteiro, float, decimal) e tamanho de campo em banco.
- Lentidão ao crescer arrays/strings em laço; uso de memória alto.
- Estouro de pilha (recursão), segmentation fault.
- Escolher linguagem: "cola" (Python/JS/Ruby) x sistemas (C/Rust).
- Explicar ao PM passagem por valor x referência, callback, objeto.

## Regras práticas
1. **Nunca use float para dinheiro.** Use inteiro em centavos ou tipo decimal (BigDecimal, `Decimal` do Python, `NUMERIC` no banco). Erros pequenos de arredondamento se acumulam em volume. [A]
2. Não compare floats com `==` (0.1 + 0.2 ≠ 0.3 em quase toda linguagem); compare com tolerância ou use decimal. [A fato · C tolerância]
3. Escolha o tamanho do inteiro pelo valor máximo esperado; em arrays com milhões de itens, tipo maior desperdiça megabytes. Em campo isolado, não importa. [A]
4. Saiba os limites: inteiro sem sinal de 8 bits = 0 a 255; com sinal = -128 a 127. Passar do limite causa overflow silencioso. [A, corrigido]
5. Em JavaScript, todo `Number` é float de 64 bits: inteiros acima de `Number.MAX_SAFE_INTEGER` (2^53 − 1) perdem precisão. Use `BigInt` ou biblioteca decimal. [A base · C BigInt]
6. Crescer array/string em laço tem custo escondido (realocar e copiar). Em volume grande, pré-aloque ou use estrutura própria (StringBuilder/StringBuffer, `join`). [A]
7. Recursão precisa de condição de parada garantida; a stack é limitada (MB) e estoura com segmentation fault. Considere iteração ou tail recursion quando a linguagem suporta. [A]
8. Dado grande vai para o heap e é passado por referência (ponteiro), não duplicado na stack. [A]
9. Strings idealmente imutáveis: duplique só quando for modificar. [A]
10. Em C, todo `malloc` precisa de `free`; em linguagens com GC, saiba que o coletor reserva memória extra e causa pausas. [A]
11. Nomes (variáveis, campos) servem para humanos; o binário não precisa deles. Escreva código para outros programadores lerem. [A]
12. Copiar e colar é perigoso: ele mesmo esqueceu de trocar valores fixos ao copiar `createPerson`. [A, errata do vídeo]
13. Saiba ao menos uma linguagem de baixo nível (C ou Rust) e uma "cola" produtiva (JavaScript ou Python). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Quem pula baixo nível fica travado e acha tudo mágica | Não entende comportamentos estranhos da linguagem | 2021 | Sim; com LLMs gerando código, entender o que acontece por baixo ficou ainda mais útil para revisar [C] |
| JavaScript ter só float64 é "tosco" | Pesa mais e confunde inteiros | 2021 | Concordo em parte; BigInt (ES2020) amenizou [C] |
| Python/JS/Ruby/PHP são linguagens "cola" sobre C | As partes rápidas (cripto, I/O, ML) são C/C++/Fortran | 2021 | Sim, com ressalva: Rust também virou base de muitas ferramentas (ex.: Polars, uv, Ruff) [C] |
| GC sempre causa pausas; C, Rust, Swift evitam | Por isso são melhores para sistemas | 2021 | Em parte: GCs modernos (ZGC, Go) têm pausas de milissegundos; para apps web isso raramente importa [C] |
| Orientação a objetos = ponteiro para struct + funções que recebem `self` | Demonstração em C | Didático | Sim como modelo mental |
| Recomenda aprender C ou Rust | Base de "sistemas" | 2021 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| C (`gcc`/`cc`) | Sistemas, aprender baixo nível | Drivers, embarcados, estudo | App de negócio comum | Linux/macOS; Windows via WSL | Atual |
| Rust (`i8`...`i128`) | Sistemas com segurança de memória | Desempenho + segurança | Protótipo rápido de CRUD [C] | Qualquer | Em alta |
| JavaScript `Number` | Números (float64) | Contas comuns | Dinheiro, inteiros > 2^53 | Navegador/Node | Atual (+ `BigInt`) |
| BigInteger / BigDecimal | Números grandes / decimais exatos | Dinheiro, ciência | Laço crítico de desempenho | Java, C#, Ruby, Python (`decimal`) | Atual |
| IEEE 754 (float/double) | Números fracionários aproximados | Gráficos, ciência, física | Dinheiro | Hardware | Atual |
| Protobuf | Serialização binária compacta | Comunicação entre serviços | API pública simples (JSON basta) [C] | Qualquer | Atual |
| Garbage collector / ARC | Liberar heap automaticamente | Quase todo app | Tempo real rígido | Java, C#, Go, JS / Swift | Atual |
| TensorFlow, SciPy | ML e ciência (núcleo em C++/Fortran) | — | — | Python | TensorFlow perdeu espaço para PyTorch [C] |

## Receitas e comandos
```c
char *hello2 = malloc(sizeof(hello));  // aloca no heap
strcpy(hello2, hello);                 // única cópia
char *hello3 = hello2 + 6;             // aponta para "World" sem copiar
free(hello2);                          // [C] libere o que alocou
```
```c
struct Person { char nome[10]; uint8_t age; uint8_t height; };  // 12 bytes
// "Fabio",43,172 -> 46 61 62 69 6f 00 00 00 00 00 2B AC
```
Dinheiro: `total_centavos = preco_centavos * qtd`; só formate para reais na exibição. [A ideia · C exemplo]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir cálculo de preços, impostos ou medições, ele usaria inteiros em centavos ou decimal, nunca float. [A]
- Se um laço que concatena strings ficar lento, ele procuraria realocação escondida. [A]
- Se o PM perguntar "Python é lento para ML?", ele diria que Python é só a cola; o trabalho pesado é C++. [A]
- Se alguém propuser recursão sobre entrada do usuário sem limite, ele apontaria o risco de estouro de pilha. [A]
- Se o PM quiser aprender a programar de verdade, ele recomendaria C ou Rust junto de uma linguagem produtiva. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** dinheiro sem float; custo escondido de abstrações; stack x heap; aprender uma linguagem de baixo nível.
- **Concordo em parte:** "linguagens cola nunca servem para sistemas". Para o PM, a maioria dos produtos é sistema de negócio, e aí linguagem "cola" com framework maduro (Rails, Django) é a escolha certa. [C]
- **Complemento:** no banco de dados, use `NUMERIC(14,2)` (PostgreSQL) ou inteiro em centavos para valores monetários; evite `FLOAT`/`REAL`. [C]

## Correções
| No original | Correto |
|---|---|
| Inteiro de 8 bits com sinal: -127 a 128 (errata dele) | -128 a 127 |
| Endereço/inteiro de 64 bits "tem 4 bytes"; binary64 "de 4 bytes"; `long` "tem 4 bytes" | 64 bits = 8 bytes; `long` em C#/Java = 8 bytes |
| MAX_SAFE_INTEGER = 2^53 | 2^53 − 1 (9.007.199.254.740.991); a representação binária mostrada também está errada (expoente 10000110011) |
| Valores de 0.1, 0.2, 0.3 mostrados como binary64 | Os números da tela são binary32 (float de 32 bits); em 64 bits, 0.1+0.2 = 0.30000000000000004 |
| C# devolve verdadeiro para 0.1+0.2 == 0.3 | Com `double` é falso também; verdadeiro só com o tipo `decimal` |
| 8086 é CPU de 8 bits | O 8086 é de 16 bits (o 8088 tem barramento externo de 8 bits) |
| Pilhas podem ser FIFO ou LIFO | Pilha é LIFO; FIFO é fila (queue) |
| Passar string para `f1`/`f2` duplica a string (errata dele) | Array em C é passado como endereço; só o ponteiro é copiado |
| 255 bytes = 1/4 de megabyte (errata dele) | 1/4 de kilobyte |
| `sizeof` do `hello` no exemplo (errata dele) | Mediu o ponteiro, não o array |
| `createPerson` ignora argumentos (errata dele) | Deveria usar `name`, `age`, `height` |
| AMD "EPIC" | EPYC |

## Termos explicados para o PM
- **Tipo primitivo:** número, caractere, booleano: o dado mais simples, sem enfeites.
- **Signed / unsigned:** com ou sem sinal de negativo.
- **Ponto flutuante (float/double):** número com vírgula guardado como aproximação; ótimo para física, péssimo para dinheiro.
- **Decimal / BigDecimal:** tipo que guarda casas decimais exatas, mais lento.
- **Stack (pilha):** memória pequena e rápida das chamadas de função; esvazia sozinha.
- **Heap:** memória grande para dados que vivem mais; precisa ser liberada (manual ou por GC).
- **Ponteiro / referência:** um endereço, como uma URL que aponta para o dado.
- **Struct:** molde que agrupa campos de tipos diferentes (como uma linha de tabela).
- **Callback / função de ordem superior:** passar uma função como argumento para outra.
- **Garbage collector:** faxineiro automático da memória; às vezes pausa o programa.
- **Segmentation fault:** o programa tentou mexer em memória que não é dele e foi derrubado.

## Ligações
- Akitando #94 (continuação: consertando o C): https://akitaonrails.com/2021/03/22/akitando-94-o-que-vem-depois-do-hello-world-consertando-meu-c/
- Akitando #91 (binário x texto, ELF): https://akitaonrails.com/2021/01/20/akitando-91-qual-a-real-diferenca-entre-arquivos-binario-e-texto/
- Akitando #80 (pilha no 6502): https://akitaonrails.com/2020/06/04/akitando-80-o-guia-hardcore-de-introducao-a-computacao/
- Akitando #97 (memória, 16 a 64 bits): https://akitaonrails.com/2021/05/13/akitando-97-so-precisamos-de-640-kb-de-memoria-16-bits-ate-64-bits/
- Akitando #117 (compilada x interpretada): https://akitaonrails.com/2022/04/15/akitando-117-linguagem-compilada-vs-interpretada-qual-e-melhor/
