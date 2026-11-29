# Ruby 1.9 e Tail Call Optimization

- **Fonte:** https://akitaonrails.com/2013/04/11/ruby-1-9-e-tail-call-optimization/
- **Data:** 11/04/2013 · **Tipo:** experimento / benchmark
- **Situação em 2026:** Datado (não obsoleto) · o Ruby atual (MRI 3.x) ainda tem TCO desligado por padrão e a mesma opção `RubyVM::InstructionSequence.compile_option` existe; a regra prática (prefira iteração) segue.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
O MRI tem otimização de chamada de cauda (TCO), mas desligada por padrão; com ela, uma recursão em cauda não estoura a pilha, porém a versão iterativa continua a escolha prática.

## Quando a LLM deve consultar este cartão
- Recursão profunda em Ruby (ou Python) dando "stack level too deep".
- Decidir entre recursão e iteração.

## Regras práticas
1. Quando a profundidade da recursão depende da entrada, prefira versão iterativa (em Ruby, blocos tornam isso expressivo). [A]
2. Recursão em cauda = a última ação da função é a chamada recursiva (com acumulador). Só ela se beneficia de TCO. [A]
3. Em Ruby, TCO pode ser ativado só dentro de código compilado via `RubyVM::InstructionSequence` com `tailcall_optimization: true`; não conte com isso como padrão. [A]
4. Meça: no teste dele, iterativa e recursiva-com-cauda ficaram próximas; a recursiva comum estourou perto de n = 8180. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Detonamos o mito" de que Ruby não suporta TCO | Opção existe no MRI 1.9 | 2013 | Em parte: existe, mas desligada e pouco usada [C] |
| Não vê caso de uso prático | — | 2013 | Concordo [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `RubyVM::InstructionSequence` | Compilar Ruby com opções | Experimentos | Produção | MRI | Atual |
| `Benchmark.bm` | Medir tempo | Comparações simples | Microbenchmarks sérios (use benchmark-ips) [C] | Ruby | Atual |
| Python | Sem TCO por decisão de Guido | — | — | — | Atual |

## Receitas e comandos
```ruby
def fact(n) = (1..n).reduce(1, :*)          # iterativa, forma idiomática atual [C]
def fact_tail(n, acc = 1) = n < 2 ? acc : fact_tail(n - 1, acc * n)
RubyVM::InstructionSequence.compile_option = { tailcall_optimization: true, trace_instruction: false }
RubyVM::InstructionSequence.new("...código...").eval
```

## Como o Akita decidiria (heurísticas)
- Se aparecer estouro de pilha, ele reescreveria de forma iterativa em vez de ligar flags exóticas. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** experimento correto e didático.

## Termos explicados para o PM
- **Pilha de chamadas:** a "pilha de pratos" de funções em andamento; cheia demais, o programa cai.
- **Recursão:** função que chama a si mesma.
- **TCO:** truque do compilador que reaproveita o mesmo "prato" quando a chamada é a última coisa da função.

## Ligações
- Cartão akitando-080 (pilha e recursão) — conhecimento/akitando-080.md
