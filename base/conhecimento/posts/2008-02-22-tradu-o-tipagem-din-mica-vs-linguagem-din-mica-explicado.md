# Tradução: Tipagem Dinâmica vs Linguagem Dinâmica Explicado

- **Fonte:** https://akitaonrails.com/2008/02/22/tradu-o-tipagem-din-mica-vs-linguagem-din-mica-explicado/ (tradução de Steven Devijver)
- **Data:** 22/02/2008 · **Tipo:** ensaio (tradução)
- **Situação em 2026:** Atemporal · a distinção entre tipagem dinâmica e linguagem dinâmica (despacho em tempo de execução) continua correta e útil.
- **Marcação:** [A] o texto traduzido/nota do Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
"Tipagem dinâmica" (variável sem tipo fixo) é diferente de "linguagem dinâmica" (chamadas resolvidas em tempo de execução via protocolo de metaobjetos); Groovy tem tipos estáticos e ainda assim não pega erro de chamada na compilação, porque é linguagem dinâmica.

## Quando a LLM deve consultar este cartão
- Debate "tipagem estática é mais segura" com o PM.
- Escolher linguagem considerando onde os erros aparecem (compilação × execução).

## Regras práticas
1. Ao comparar linguagens, separe três coisas: tipo das variáveis (estático/dinâmico), resolução das chamadas (estática/dinâmica) e o que o compilador consegue verificar. [A base · D regra]
2. Em linguagem dinâmica, chamadas podem ser redirecionadas em execução (`method_missing`), então o compilador não tem como garantir a chamada; testes e caminhos de execução cobertos são a defesa. [A, D]
3. Em Ruby, pense em "enviar mensagem", não "chamar método". [A, nota do Akita]
4. Exemplos feitos para "pegar despreparados" (um ramo de código raro com erro) não provam que um paradigma é inferior; entenda o que está sendo comparado. [A]

## Decisões e opiniões
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| VBScript tem tipagem dinâmica mas não é linguagem dinâmica | Sem despacho dinâmico | 2008 | Sim |
| Groovy tem tipagem estática opcional mas é dinâmico | MOP decide em execução | 2008 | Sim; Groovy ganhou `@CompileStatic` [C] |
| Tipos estáticos em Ruby/Python não fariam sentido sem checagem em compilação | — | 2008 | Mudou: Python tem type hints + mypy; Ruby tem RBS/Sorbet, checados por ferramentas externas [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby, Python | Linguagens dinâmicas | Produtividade | Quando garantias em compilação são críticas [D] | Qualquer | Ativas, com tipos opcionais [C] |
| OCaml, Haskell | Tipagem estática forte | Correção formal | — | Qualquer | Nicho |
| Groovy | Dinâmica na JVM | Scripts Gradle/Jenkins [C] | — | JVM | Ativa (nicho) |
| VBScript | Exemplo | — | Sempre | Windows | Sendo removido do Windows [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM disser "tipagem estática evita bugs", a resposta é: evita uma classe de bugs; outra parte depende de testes. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a distinção é correta.
- **Concordo em parte:** em 2026 a combinação "linguagem dinâmica + verificador de tipos opcional" (TypeScript, Python+mypy, Ruby+Sorbet) reduz a diferença prática.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| `args + args1` no exemplo `method_missing` | provavelmente `args[0] + args[1]` (perdido na conversão) [C] |
| `ruby w -W2` | `ruby -w -W2` [C] |

## Termos explicados para o PM
- **Despacho dinâmico:** decidir, só na hora de rodar, qual código responde a uma chamada.
- **MOP (protocolo de metaobjetos):** regras que deixam o programa mudar como objetos e classes se comportam.
- **Tempo de compilação × execução:** antes de rodar × enquanto roda.

## Ligações
- "Tradução: De quem é essa variável, afinal?"; "Entrevista com Yukihiro Matsumoto: parte II" (robustez via testes), mesmo lote.
