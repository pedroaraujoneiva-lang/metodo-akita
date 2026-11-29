# Ex Manga Downloadr - Parte 4: Aprendendo Através do Refactoring

- **Fonte:** https://akitaonrails.com/2015/12/03/ex-manga-downloadr-part-4-learning-through-refactoring/
- **Data:** 03/12/2015 · **Tipo:** tutorial (refatoração de projeto real; repo github.com/akitaonrails/ex_manga_downloadr)
- **Situação em 2026:** Atemporal (método) · refatorar protegido por testes e reduzir duplicação com abstrações da linguagem vale sempre; HTTPotion foi abandonado (hoje Req/Finch) e os sites de mangá mudaram.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Com uma suíte de testes, dá para mudar assinaturas e mover código com segurança; em Elixir, macros (`quote`/`unquote`, `__using__`) eliminam código repetido, e ler a documentação da biblioteca evita reinventar helpers.

## Quando a LLM deve consultar este cartão
- Refatorar código com duplicação.
- Decidir se testes devem bater em serviços reais ou usar fixtures.
- Avaliar quando usar macros/metaprogramação.

## Regras práticas
1. Refatore em passos pequenos, rodando os testes a cada passo até ficar verde; sem testes, a refatoração vira aposta. [A]
2. Testes que acessam o serviço real são lentos, mas avisam quando a fonte externa mudou de formato; fixtures são rápidas, mas podem esconder a mudança. Escolha conscientemente. [A]
3. Quando o mesmo bloco aparece em vários módulos, extraia (função ou macro); em Elixir, macro com `quote`/`unquote` permite reaproveitar estrutura com blocos `do`. [A]
4. Prefira funções a macros quando funções resolvem; macro é para estrutura de código. [D/C]
5. Leia a documentação da biblioteca: ele usava Floki "errado" e havia helpers prontos (`Floki.text`, `Floki.attribute`). [A]
6. Copie padrões de projetos maduros do ecossistema (ex.: `use MyApp, :controller` do Phoenix). [A]
7. Salve progresso intermediário de processos longos (dump) para retomar após falha. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Testes "pagaram dividendos" no refactoring | Mudou assinaturas e formatos com segurança | 2015 | Sim |
| Objetivo do parser é estar correto, por isso testes online | — | 2015 | Escolha válida para scraper [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ExUnit / `mix test` | Testes Elixir | Sempre | — | Elixir | Atual |
| Macros (`defmacro`, `quote`, `unquote`, `__using__`) | Metaprogramação | Eliminar boilerplate estrutural | Onde função basta | Elixir | Atual |
| HTTPotion | Cliente HTTP | — | Abandonado; use Req/Finch [C] | Elixir | Obsoleto |
| Floki | Parse HTML | Scraping | — | Elixir | Atual |
| `:erlang.term_to_binary` | Serializar estado | Dumps locais | Entrada não confiável (`binary_to_term` inseguro) [C] | BEAM | Atual |

## Como o Akita decidiria (heurísticas)
- Antes de refatorar código do PM, a LLM garante (ou cria) testes que cobrem o comportamento atual. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** testes antes de refatorar; ler a doc.
- **Cuidado:** `:erlang.binary_to_term` com dados não confiáveis pode criar atoms e executar ataques; use a opção `[:safe]`. [C]

## Correções
| No original | Correto |
|---|---|
| `defmodule Foo` sem `do` | `defmodule Foo do` [D] |
| Analogia com `eval` de JavaScript | É só metáfora; macros operam na AST em compilação, sem os riscos do eval [A ressalva] |

## Termos explicados para o PM
- **Refatoração:** reorganizar código sem mudar o que ele faz.
- **Fixture:** dado de teste gravado, para não depender do serviço real.
- **Macro:** código que escreve código em tempo de compilação.

## Ligações
- Elixir 101 - Apresentando a Sintaxe — https://akitaonrails.com/2015/11/25/elixir-101-introducing-the-syntax/
- Ex Manga Downloadr - Parte 5: Deixando mais robusto! — https://akitaonrails.com/2015/12/06/ex-manga-downloadr-part-5-making-it-more-robust/
