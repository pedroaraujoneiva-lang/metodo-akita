# [Objective-C] É um sistema Unix! Eu sei mexer nisso!

- **Fonte:** https://akitaonrails.com/2011/04/23/objective-c-it's-a-unix-system-i-know-this/
- **Data:** 23/04/2011 · **Tipo:** tutorial
- **Situação em 2026:** Obsoleto (tecnologia) · Objective-C e CocoaOniguruma são legado; a ideia de reaproveitar bibliotecas C/POSIX dentro de linguagens que as aceitam continua valendo.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Como Objective-C é superconjunto de C e o iOS é Unix, dá para usar `strftime` e a biblioteca C de regex do Ruby (Oniguruma) direto, com wrappers de alto nível estilo Ruby.

## Quando a LLM deve consultar este cartão
- Linguagem/plataforma com API verbosa onde existe biblioteca C madura.
- Formatação de datas e expressões regulares entre plataformas diferentes.

## Regras práticas
1. Antes de reimplementar, veja se a plataforma aceita bibliotecas C/POSIX prontas e maduras. [A]
2. Embrulhe APIs de baixo nível em métodos "porcelana" de alto nível, mais legíveis. [A]
3. Atenção a padrões diferentes: formatos de data (Unicode TR-35 vs strftime) e dialetos de regex (ICU vs Oniguruma) não são intercambiáveis. [A]
4. Teste os wrappers com specs (ele usou Kiwi). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| APIs Cocoa de data e regex são verbosas demais | Faltam versões de alto nível | 2011 | Swift melhorou (Regex, `formatted()`) [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `strftime` (C) | Formatar datas | Código C/POSIX | Ignorar fuso/locale | Unix | Atemporal |
| Oniguruma | Regex do Ruby | Base do Ruby (Onigmo) [C] | — | C | Atual (como Onigmo) |
| NSDateFormatter, NSRegularExpression | Datas e regex Cocoa | Apps Apple | — | Apple | Atuais (Swift tem alternativas) |

## Como o Akita decidiria (heurísticas)
- Se a plataforma tem uma API ruim, ele criaria uma camada fina de conveniência em cima de uma biblioteca padrão, em vez de reinventar. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Cuidado:** `char buffer[30]` com `strftime` pode truncar formatos longos; e o exemplo de regex Ruby equivalente está errado (ver correções). [C]

## Correções
| No original | Correto |
|---|---|
| Regex Ruby `/\W*[a|b][c|d]\W*/` como equivalente de `\b(a|b)(c|d)\b` | Colchetes criam classe de caracteres (incluem `|`); o equivalente é `/\b(a|b)(c|d)\b/i`, e contar ocorrências é `string.scan(...).size`, não `match(...).size` [C] |
| `unitTime` | `unixTime` |

## Termos explicados para o PM
- **POSIX:** padrão comum de funções de sistemas Unix (Linux, macOS, iOS).
- **Expressão regular:** padrão para buscar e trocar texto.
- **Wrapper:** "capa" que torna uma biblioteca mais fácil de usar.

## Ligações
- [Objective-C] Categories, Static Libraries e Pegadinhas — https://akitaonrails.com/2011/04/23/objective-c-categories-static-libraries-and-gotchas/
