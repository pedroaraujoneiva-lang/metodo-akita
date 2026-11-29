# [Objective-C] Entendendo NSAutoreleasePool

- **Fonte:** https://akitaonrails.com/2010/11/25/objective-c-entendendo-nsautoreleasepool/
- **Data:** 25/11/2010 · **Tipo:** tutorial
- **Situação em 2026:** Obsoleto · desde 2011 o ARC gerencia retain/release automaticamente, `NSAutoreleasePool` virou `@autoreleasepool { }` e o desenvolvimento Apple migrou para Swift. A lição de memória (limitar picos em laços longos) continua válida.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Em laços longos que criam muitos objetos temporários, crie um pool de liberação local e esvazie-o periodicamente para o consumo de memória ter teto em vez de crescer até o fim do laço.

## Quando a LLM deve consultar este cartão
- Processar streams grandes (arquivo, API, parser) em laço.
- Investigar picos de memória em apps iOS/macOS legados.
- Explicar contagem de referências ao PM.

## Regras práticas
1. Procure laços longos (centenas ou milhares de iterações) que criam objetos temporários: são candidatos a picos de memória. [A]
2. Dentro deles, use um pool local e libere-o a cada N iterações (ex.: 1000). [A] Hoje: `@autoreleasepool { ... }` dentro do laço, em Objective-C ou Swift. [C]
3. Mais importante que consumir pouco é ter consumo com teto, não crescente. [A]
4. Meça com ferramenta de perfil (Instruments) antes e depois. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Gosta muito do Objective-C; Xcode "dá pro gasto" | Fluxo agradável | 2010 | Histórico |
| Gerenciar memória manualmente é simples na prática | — | 2010 | ARC tornou desnecessário [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Objective-C | Apps Apple | Manter legado | Projeto novo (use Swift) [C] | macOS/Xcode | Legado |
| NSAutoreleasePool | Pool de liberação | — | Use `@autoreleasepool` [C] | Apple | Obsoleto |
| Instruments | Perfil de memória/CPU | Medir | — | macOS | Atual |

## Receitas e comandos
```objc
for (int i = 0; i < 50000; i++) {
  @autoreleasepool {             // forma moderna [C]
    NSString *s = [NSString stringWithFormat:@"Teste %i", i];
    NSLog(@"X: %@", s);
  }
}
```

## Como o Akita decidiria (heurísticas)
- Se um processo consome memória crescente num laço, ele limitaria o escopo dos temporários e mediria. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** princípio de memória com teto.
- **Alternativa:** projeto novo para iPhone: Swift + SwiftUI; memória gerenciada por ARC. [C]

## Termos explicados para o PM
- **Contagem de referências:** cada objeto conta quantos "donos" tem; com zero, é destruído.
- **Autorelease pool:** "saco de lixo" que libera de uma vez os objetos temporários.
- **ARC:** contagem automática feita pelo compilador.

## Ligações
- [Objective-C] Brincando com Categorias e Blocos — https://akitaonrails.com/2010/11/28/objective-c-brincando-com-categorias-e-blocos/
