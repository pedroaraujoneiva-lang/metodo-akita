# Entrevista com Yukihiro Matsumoto: parte III (Blocos e Fechamentos)

- **Fonte:** https://akitaonrails.com/2006/11/07/entrevista-com-yukihiro-matsumoto-parte-iii/ (tradução de Artima, 2003)
- **Data:** 07/11/2006 · **Tipo:** entrevista (tradução)
- **Situação em 2026:** Atemporal · blocos e closures funcionam igual no Ruby 3.x.
- **Marcação:** [A] texto traduzido (falas do Matz) · [D] deduzido · [C] complemento seu

## Em uma frase
Blocos são funções anônimas passadas implicitamente a qualquer método; servem para esconder a lógica de iteração dentro da classe dona dos dados, e viram closures (objetos) que capturam o escopo local.

## Quando a LLM deve consultar este cartão
- Escrever ou revisar código Ruby com `each`, `map`, `yield`, `proc`, `lambda`.
- Desenhar uma API em que o cliente não precisa saber como os dados são percorridos.

## Regras práticas
1. Coloque a lógica de "como percorrer" na classe que tem os dados e exponha métodos que recebem bloco (`each`, `reverse_each`, `each_depth_first`). O cliente só diz o que fazer com cada item. [A]
2. Uma classe pode ter vários iteradores (ex.: árvore em profundidade e em largura). [A]
3. Use bloco também para customizar comportamento, como a comparação de um `sort`. [A]
4. Converta o bloco em objeto (proc/lambda) só quando precisar guardá-lo ou passá-lo a mais de um método. [A]
5. Lembre que a closure compartilha as variáveis locais (não é cópia): alterar dentro altera fora. [A]

## Decisões e opiniões (do Matz)
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Blocos nasceram para abstrair loops | Esconder índice, início, fim e incremento | 2003 | Sim |
| Closure real é homenagem ao Lisp; compartilhar contexto raramente importa no dia a dia | Cópia (inner class Java) basta na maioria | 2003 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Blocos/`yield` (Ruby) | Iteração e customização | Sempre que houver coleção | — | Qualquer | Atual |
| Proc/lambda (Ruby) | Closure como objeto | Guardar ou reutilizar código | Uso gratuito que dificulta leitura [C] | Qualquer | Atual |
| Iterator (Java), iterador C# | Contraste | — | — | — | Java ganhou lambdas e streams no Java 8 [C] |

## Como o Akita decidiria (heurísticas)
- Se aparecer `for i in 0...lista.size` em Ruby, troque por métodos de coleção com bloco. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** tudo; hoje quase toda linguagem popular tem lambdas (Java 8+, C#, JS, Python).
- **Concordo em parte:** —
- **Discordo / alternativa:** —

## Termos explicados para o PM
- **Bloco:** trecho de código entregue a um método para ele executar.
- **Closure (fechamento):** função que leva junto as variáveis de onde foi criada, como uma mochila.
- **Função de alta ordem:** função que recebe ou devolve outra função.

## Ligações
- "Anatomia de Ruby Blocks/Closures" (2007, mesmo lote); partes I, II e IV.
