# [Objective-C] Method Missing!

- **Fonte:** https://akitaonrails.com/2010/12/06/objective-c-method-missing/
- **Data:** 06/12/2010 · **Tipo:** tutorial (código: github.com/akitaonrails/ObjC_XmlBuilder)
- **Situação em 2026:** Obsoleto (tecnologia) · Objective-C legado; o conceito de encaminhamento de mensagens (proxy dinâmico) e de builders de XML/HTML segue útil.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Com `methodSignatureForSelector:` e `forwardInvocation:`, Objective-C consegue imitar o `method_missing` do Ruby e montar um XmlBuilder dinâmico.

## Quando a LLM deve consultar este cartão
- Gerar XML/HTML por código.
- Criar proxies ou adapters dinâmicos.
- Entender `method_missing` em Ruby.

## Regras práticas
1. Para gerar XML, use um builder (API que garante tags fechadas) em vez de concatenar strings ou manipular DOM verbosamente. [A]
2. Para proxies/adapters em Obj-C, use o padrão de message forwarding. [A]
3. Atenção ao `:` nos seletores: `foo` (sem argumento) ≠ `foo:` (um argumento); erro silencioso comum. [A]
4. Convenções no nome (ex.: sufixo `Block:`) são muleta; prefira detectar o tipo do argumento quando possível (ele deixou como pendência). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Builder::XmlMarkup do Ruby é uma API bonita | Pouco código, XML válido | 2010 | Sim (Builder ainda usado em Rails) [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `method_missing` (Ruby) | Responder a mensagens arbitrárias | DSLs, proxies | Uso excessivo (difícil de depurar); sempre defina `respond_to_missing?` [C] | Ruby | Atual |
| Builder::XmlMarkup | Gerar XML | Feeds, XML em Rails | — | Ruby | Atual |
| forwardInvocation (Obj-C) | Message forwarding | Legado | — | Apple | Legado |

## Como o Akita decidiria (heurísticas)
- Se o PM precisar exportar XML (ex.: nota fiscal, feed), usar uma biblioteca builder, nunca concatenar texto. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** builders; cuidado com magia dinâmica difícil de depurar.

## Correções
| No original | Correto |
|---|---|
| `NSString** method` e `NSInvocation **` | Ponteiro simples (`*`); asteriscos duplicados pela formatação [D] |
| Saídas XML aparecem renderizadas como Markdown | Perda de formatação; o resultado é XML indentado [D] |

## Termos explicados para o PM
- **method_missing:** "plano B" do objeto quando recebe um pedido que não conhece.
- **Proxy:** objeto intermediário que repassa pedidos a outro.
- **Builder:** ferramenta para montar estruturas (XML/HTML) passo a passo, sem erros de formato.

## Ligações
- [Objective-C] Brincando com Categorias e Blocos — https://akitaonrails.com/2010/11/28/objective-c-brincando-com-categorias-e-blocos/
- Micro-Tutorial de Ruby - Parte III — https://akitaonrails.com/2008/11/10/micro-tutorial-de-ruby-parte-iii/
