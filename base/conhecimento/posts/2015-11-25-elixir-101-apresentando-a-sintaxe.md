# Elixir 101 - Apresentando a Sintaxe

- **Fonte:** https://akitaonrails.com/2015/11/25/elixir-101-introducing-the-syntax/
- **Data:** 25/11/2015 · **Tipo:** tutorial
- **Situação em 2026:** Atual (conceitos) · pattern matching, guardas, keyword lists vs maps, pipe e macros continuam iguais em Elixir 1.17+; Poison/Floki e links mudaram pouco.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Em Elixir, "=" casa padrões (não atribui), funções são escolhidas por padrão e guarda, keyword lists são listas de tuplas (diferentes de maps), e o pipe `|>` deixa cadeias de transformação legíveis.

## Quando a LLM deve consultar este cartão
- Escrever ou revisar código Elixir.
- Explicar pattern matching e pipelines ao PM.

## Regras práticas
1. Toda função vive dentro de um módulo; função é identificada por nome + aridade (`element_at/2`). [A]
2. Use várias cláusulas da mesma função com padrões diferentes, do mais específico para o mais genérico, e guardas (`when`) para restringir. [A]
3. Inclua uma cláusula genérica final se quiser tratar entradas inesperadas; senão o erro é `FunctionClauseError`. [A]
4. Prefira funções prontas do módulo `Enum` a recursão manual quando existirem. [A]
5. Keyword list (`[a: 1]`) é conveniente para opções de função; para buscar por chave em coleção, use Map (`%{a: 1}`). [A]
6. `=` é casamento de padrão; erro de padrão é `MatchError`. [A]
7. Use `|>` sempre que um valor passa por uma cadeia de transformações; o resultado vira o primeiro argumento da próxima. [A]
8. Entenda que `do ... end` é açúcar para keyword list `[do: ...]` (macros). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Elixir não é interessante pela sintaxe, mas pela plataforma Erlang | Maturidade, concorrência | 2015 | Sim |
| Valim fez a "escolha inteligente": sintaxe moderna sobre núcleo de 25 anos | — | 2015 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Elixir / IEx | Linguagem e shell interativo | — | — | BEAM | Atual |
| OptionParser | Argumentos de linha de comando | CLIs | — | Elixir | Atual |
| Floki | Parse de HTML | Scraping | — | Elixir | Atual |
| Prolog / Erlang | Origem da sintaxe | Estudo | — | — | Atuais (nicho) |

## Receitas e comandos
```elixir
def element_at([found | _], 1), do: found
def element_at([_ | rest], pos) when pos > 1, do: element_at(rest, pos - 1)
def element_at(_list, _pos), do: nil
# equivalente com Enum (índice começa em 0!): Enum.at(list, pos - 1)
```

## Como o Akita decidiria (heurísticas)
- Em transformações encadeadas de dados, ele preferiria pipeline legível a funções aninhadas lidas de trás para frente. [A]

## Leitura crítica (perspectiva de 2026)
- **Correções abaixo.**

## Correções
| No original | Correto |
|---|---|
| `Enum.at(list, position)` como equivalente de `element_at` | `Enum.at` começa em 0; o equivalente é `Enum.at(list, position - 1)` [C] |
| Na versão "explícita", `{ aliases: [...] }` | Deveria ser `{:aliases, [...]}` (tupla), como `{:switches, ...}` [C] |
| Módulo vira o atom "Elixir.My.Process" | "Elixir.My.Module" (nome do exemplo) [D] |
| Lists em Elixir "são o que chamamos de Array" e fáceis de inserir/remover | São listas ligadas: inserir no início é barato; acesso por índice e fim da lista são caros [C] |
| Pattern `[name: ..., url: ..., directory: ...]` casa "pelo menos 3 tuplas" | Casa exatamente essas 3 tuplas, nessa ordem [C] |

## Termos explicados para o PM
- **Aridade:** número de argumentos de uma função.
- **Guarda:** condição extra que uma cláusula exige.
- **Pipe `|>`:** "esteira" que passa o resultado de uma etapa para a próxima.
- **Macro:** código que gera código na compilação.

## Ligações
- Minha primeira semana aprendendo Elixir — https://akitaonrails.com/2015/11/03/my-first-week-learning-elixir/
- Ex Manga Downloadr - Parte 4: Aprendendo Através do Refactoring — https://akitaonrails.com/2015/12/03/ex-manga-downloadr-part-4-learning-through-refactoring/
