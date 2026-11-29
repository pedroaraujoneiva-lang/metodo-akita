# [Objective-C] Brincando com Categorias e Blocos

- **Fonte:** https://akitaonrails.com/2010/11/28/objective-c-brincando-com-categorias-e-blocos/
- **Data:** 28/11/2010 · **Tipo:** tutorial
- **Situação em 2026:** Obsoleto (tecnologia) · Objective-C foi substituído por Swift (que tem extensions e closures); o conceito de estender classes existentes e usar blocos segue em várias linguagens.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Objective-C, mesmo sendo extensão de C, permite reabrir classes (categorias) e passar blocos (closures), aproximando-se de Ruby.

## Quando a LLM deve consultar este cartão
- Estender uma classe que você não controla (biblioteca, framework).
- Decidir entre herança e extensão.

## Regras práticas
1. Prefira estender a classe existente (categoria/extension) a criar subclasse só para adicionar métodos; evite herança quando não faz sentido. [A]
2. Use extensões também para dividir classes muito grandes em vários arquivos. [A]
3. Convenção de nome: `Classe+Categoria.h/.m` (ex.: `NSArray+functional`). [A]
4. Classes utilitárias tipo `StringUtils` (Java) são sintoma de linguagem sem extensão; ele as acha deselegantes. [A]
5. Pense em "enviar mensagens" (protocolos) mais do que "chamar métodos". [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Obj-C e Ruby são "orientadas a protocolo" | Mensagens checadas em execução | 2010 | Swift também se diz orientada a protocolo [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Categorias (Obj-C) | Estender classes | Legado | Novo: Swift extensions [C] | Apple | Legado |
| Blocos `^` | Closures em C/Obj-C | Legado, APIs C da Apple | — | Apple | Legado |
| Ruby (classes abertas, blocos) | Comparação | — | — | — | Atual |

## Receitas e comandos
```objc
@interface NSArray (functional)
- (void)each:(void (^)(id))block;
@end
@implementation NSArray (functional)
- (void)each:(void (^)(id))block { for (id obj in self) block(obj); }
@end
```

## Como o Akita decidiria (heurísticas)
- Se precisar de um método extra numa classe de biblioteca, ele estenderia a classe (com cuidado) em vez de criar utilitário. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo em parte:** reabrir classes globais tem risco de colisão de nomes; em Obj-C a convenção é prefixar métodos de categoria. [C]

## Correções
| No original | Correto |
|---|---|
| `[NSMutableArray arrayWithObjects:";` e `msg` não declarada | Trecho corrompido na formatação; faltam os objetos e a declaração `NSString *msg = @"%@";` [D] |
| `NSLog(msg)` com string variável | Use `NSLog(@"%@", msg)` (formato fixo evita falhas) [C] |

## Termos explicados para o PM
- **Categoria/extension:** adicionar métodos a uma classe sem mexer no código original.
- **Bloco/closure:** pedaço de código passado como argumento.

## Ligações
- [Objective-C] Method Missing! — https://akitaonrails.com/2010/12/06/objective-c-method-missing/
