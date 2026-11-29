# [Objective-C] Categories, Static Libraries e Pegadinhas

- **Fonte:** https://akitaonrails.com/2011/04/23/objective-c-categories-static-libraries-and-gotchas/
- **Data:** 23/04/2011 · **Tipo:** tutorial (projeto ObjC_Rubyfication)
- **Situação em 2026:** Obsoleto · Xcode 4, LLVM GCC 4.2, iOS 3.0 e static libraries com `-all_load` deram lugar a Swift Package Manager e XCFrameworks. A lição de depuração (erro de runtime com compilação OK aponta para a fase de linking) é atemporal.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Static libraries que contêm só categories não são carregadas pelo linker sem a flag `-all_load`/`-force_load`; organizar targets com dependências explícitas evita compilar tudo junto "por acaso".

## Quando a LLM deve consultar este cartão
- Manter projeto iOS/macOS legado em Objective-C com bibliotecas estáticas.
- Erro "unrecognized selector" em runtime apesar de compilar.

## Regras práticas
1. Separe cada biblioteca em seu próprio target, com dependências declaradas, em vez de jogar todos os fontes no target de testes. Compilar "tudo junto" esconde dependências erradas. [A]
2. Quando compila mas falha em execução ("unrecognized selector"), suspeite do linking. [A]
3. Em static libraries só com categories, adicione `-all_load` (ou `-force_load caminho`) em Other Linker Flags. [A]
4. Defina o alvo mínimo de iOS conscientemente; o padrão (versão mais recente) exclui aparelhos antigos. [A]
5. Mantenha só os Schemes necessários. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Release com GCC por precaução, Debug com LLVM | Dúvida sobre LLVM em produção | 2011 | Obsoleto: GCC foi removido do Xcode [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Xcode targets/schemes | Organizar build | Projetos Apple | — | macOS | Atual (versões novas) |
| Static library `.a` | Reuso de código | Legado | Novo: Swift Package / XCFramework [C] | Apple | Datado |
| Kiwi | BDD em Obj-C | — | Hoje XCTest/Quick [C] | Apple | Obsoleto |
| CocoaOniguruma | Regex do Ruby em Obj-C | — | — | Apple | Obsoleto |

## Como o Akita decidiria (heurísticas)
- Diante de erro estranho de runtime, ele pesquisaria a fase do build onde a premissa falha, em vez de mexer aleatoriamente no código. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** diagnóstico por fase (compilação × linking × execução).

## Termos explicados para o PM
- **Linker:** etapa que junta pedaços compilados num programa final.
- **Static library:** pacote de código compilado que entra dentro do app.
- **Target:** cada "produto" que o projeto gera (app, biblioteca, testes).

## Ligações
- [Objective-C] É um sistema Unix! Eu sei mexer nisso! — https://akitaonrails.com/2011/04/23/objective-c-it's-a-unix-system-i-know-this/
- [Objective-C] Distribuindo sua Static Library — https://akitaonrails.com/2011/04/24/objective-c-distributing-your-static-library/
