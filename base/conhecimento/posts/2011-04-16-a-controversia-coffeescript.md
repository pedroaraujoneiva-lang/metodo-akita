# A Controvérsia CoffeeScript

- **Fonte:** https://akitaonrails.com/2011/04/16/a-controversia-coffeescript/
- **Data:** 16/04/2011 · **Tipo:** ensaio
- **Situação em 2026:** Datado · CoffeeScript morreu (o ES6+ absorveu suas ideias), Sprockets deu lugar a importmap/esbuild/Propshaft, HAML é nicho; o critério de decisão (funcionalidade real vs. mera estética) segue útil. SASS segue vivo, embora CSS nativo hoje tenha variáveis e aninhamento.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Adote um pré-processador quando ele traz funcionalidade real (SASS: variáveis, aninhamento, mixins); quando é só estética 1-para-1 (HAML, CoffeeScript), a decisão é de gosto e cobra custo de aprendizado e de etapa extra de build.

## Quando a LLM deve consultar este cartão
- Escolher ferramentas de front-end (pré-processadores, transpiladores, TypeScript, Tailwind).
- Avaliar se uma camada extra de compilação vale o custo.

## Regras práticas
1. Avalie uma ferramenta nova perguntando: "o que eu ganho além de estética?". Funcionalidade (reuso, variáveis, organização) justifica; gosto pessoal não convence ninguém. [A]
2. Linhas a menos não são argumento definitivo; manutenção é. [A]
3. Toda etapa de compilação traz riscos: editar o arquivo gerado em vez da fonte, esquecer de compilar antes do deploy, erro difícil de rastrear até a fonte. Documente e automatize. [A]
4. Prefira frameworks modulares onde dá para remover o que não quer (ex.: tirar gems do Gemfile). [A]
5. HTML e CSS são linguagens de marcação, não de programação. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| SASS traz valor real; HAML e CoffeeScript são estética | 1-para-1 vs recursos novos | 2011 | Sim; o mercado confirmou (Coffee morreu, SASS ficou) [C] |
| Prefere HTML a HAML pessoalmente | Gosto | 2011 | — |
| Aprender Coffee leva 1 a 2 horas para um bom programador | — | 2011 | Irrelevante hoje |
| Rails começa a ficar mais complexo, mas está longe de virar J2EE | Pipeline de assets | 2011 | Rails 7/8 simplificou de novo (sem Node por padrão) [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| CoffeeScript | Sintaxe alternativa para JS | Nunca em novo projeto | Sempre (use JS moderno ou TypeScript) [C] | — | Obsoleto |
| SASS/SCSS | Pré-processador de CSS | Design systems grandes | Projeto simples (CSS nativo já tem variáveis e aninhamento) [C] | — | Atual |
| HAML | Sintaxe alternativa para HTML | Projeto que já usa | — | Ruby | Nicho |
| jQuery | Abstrair diferenças de navegador | Legado | Novo (APIs nativas resolvem) [C] | Navegador | Legado |
| Sprockets / Asset Packager | Empacotar assets | — | Hoje Propshaft + importmap/jsbundling [C] | Rails | Datado |
| Pré-processador C (macros) | Analogia | — | — | C | Atemporal |

## Como o Akita decidiria (heurísticas)
- Se a LLM propuser uma ferramenta de build extra, o PM deve ouvir qual funcionalidade ela traz e qual o custo de manutenção. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o critério funcionalidade × estética.
- **Complemento:** TypeScript passaria no teste dele: não é estética, traz checagem de tipos. [C]

## Correções
| No original | Correto |
|---|---|
| Exemplo de macro C `#define MYCASE` sem parâmetros | Macro deveria receber parâmetros, ex.: `#define MYCASE(item, id) case id: item##_##id = id; break` [C] |
| "Hampton Caitlin" | Hampton Catlin (com Natalie Weizenbaum e Chris Eppstein no SASS) [C] |

## Termos explicados para o PM
- **Pré-processador / transpilador:** ferramenta que converte um código escrito num formato mais cômodo para o formato que o navegador entende.
- **Pipeline de assets:** etapa que junta e comprime CSS/JS antes de publicar.
- **Minificar:** remover espaços e encurtar nomes para o arquivo ficar menor.

## Ligações
- [Off-Topic] Adendo à controvérsia HAML, SASS, Coffeescript: Tamanho do Documento — https://akitaonrails.com/2011/04/19/off-topic-adendo-a-controversia-haml-sass-coffeescript-tamanho-do-documento/
- A Controvérsia Test::Unit vs RSpec/Cucumber — https://akitaonrails.com/2011/04/17/a-controversia-test-unit-vs-rspec-cucumber/
