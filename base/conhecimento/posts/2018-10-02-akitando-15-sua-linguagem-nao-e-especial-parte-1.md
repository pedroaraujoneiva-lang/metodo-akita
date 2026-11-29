# [Akitando] #15 - Sua Linguagem NÃO É Especial! (Parte 1)

- **Fonte:** https://akitaonrails.com/2018/10/02/akitando-15-sua-linguagem-nao-e-especial-parte-1/ · vídeo https://www.youtube.com/watch?v=p9-WuJbVHHc
- **Data:** 02/10/2018 · **Tipo:** transcrição Akitando #15
- **Situação em 2026:** Atemporal · história das linguagens (linhagem ALGOL → Pascal, BCPL → B → C, Bourne shell → bash → zsh) e a tese "linguagem é ferramenta, não religião".
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Linguagens de programação não são filosofias de vida nem merecem lealdade: todas derivam de outras (quase tudo vem do ALGOL), e saber de onde vieram ajuda a entender para onde vão.

## Quando a LLM deve consultar este cartão
- O PM (ou a própria LLM) quer escolher linguagem por gosto, torcida ou "porque é a que eu sei".
- Explicar ao PM por que Java, C#, JavaScript, Python se parecem.
- Contexto para shells (sh, bash, zsh) em scripts e servidores.

## Regras práticas
1. Trate linguagem como ferramenta que serve ao problema; "você não é sua linguagem de programação". [A]
2. Para desmistificar uma tecnologia, abra e disseque: do que é feita, quem fez, de onde veio. Nada merece pedestal. [A]
3. Recursos que parecem únicos de uma linguagem (protótipos do JS, CSP do Go, GC do Java, pattern matching do Elixir) quase sempre têm décadas de história. [A]
4. Existem centenas de linguagens ativas; conhecer só uma ou duas distorce a visão. [A]
5. Fortran já não gera binário mais rápido que C por natureza: com `restrict` (C99) o C evita o mesmo problema de aliasing de ponteiros. [A]
6. Gramáticas de linguagens são descritas em BNF; geradores de parser como YACC/Bison usam isso. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Linguagens não são religiões | São ferramentas | 2018 | Sim |
| C# é "filho bastardo de Delphi com J++" | Ambos de Anders Hejlsberg | 2018 | Boa síntese histórica (Hejlsberg também criou o TypeScript) [C] |
| Speedcoding (1953, Backus) é anterior a Fortran e COBOL como linguagem de alto nível | Histórico | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Fortran | Cálculo numérico | Bibliotecas científicas | App web | Qualquer | Atual (nicho científico) |
| Pascal / Delphi | Ensino, desktop Windows | Legado | Projeto novo | Windows | Delphi ainda vendido; nicho [C] |
| C | Sistemas | Baixo nível | App de negócio | Qualquer | Atual |
| bash / zsh / sh | Shell e scripts | Automação em Linux/macOS | Lógica complexa (use Python) [C] | Linux, macOS (zsh padrão desde Catalina) [C] | Atuais |
| YACC / Bison | Geradores de parser | Compiladores | — | Unix | Atuais |

## Como o Akita decidiria (heurísticas)
- Se o PM disser "vamos usar X porque é a melhor linguagem", ele perguntaria para qual problema e compararia com alternativas sem paixão. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** desapego de linguagem; conhecer a genealogia.
- **Concordo em parte:** para um time pequeno, ficar numa linguagem que o time domina é decisão racional, não religião; o ponto é escolher por critério. [C]
- **Discordo / alternativa:** nada relevante.

## Correções
| No original | Correto |
|---|---|
| B veio de BCPL, "coincidentemente" seguindo ALGOL = A | O nome B vem de BCPL; a associação "A = ALGOL" é brincadeira, não origem [C] |
| B inventou "mais igual" (+=) | B usava a forma `=+`; o C inverteu para `+=` [C] |
| Pascal entre 1968 e 69 | Pascal foi publicado em 1970 (projeto iniciado em 1968) [C] |

## Termos explicados para o PM
- **ALGOL:** linguagem de 1958–60 que é "avó" da maioria das linguagens atuais.
- **BNF:** notação para escrever as regras de sintaxe de uma linguagem.
- **Aliasing de ponteiros:** dois nomes apontando para a mesma memória, o que atrapalha o compilador a otimizar.
- **Shell:** programa de linha de comando que interpreta seus comandos (bash, zsh).

## Ligações
- Akitando #16 - Sua Linguagem NÃO É Especial! (Parte 2): https://akitaonrails.com/2018/10/04/akitando-16-sua-linguagem-nao-e-especial-parte-2/
- [Off-Topic] Carreira em Programação - Codificar não é Programar: https://akitaonrails.com/2014/05/02/off-topic-carreira-em-programacao-codificar-nao-e-programar/
