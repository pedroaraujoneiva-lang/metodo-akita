# MVC vs Model 2

- **Fonte:** https://akitaonrails.com/2006/11/01/mvc-vs-model-2/
- **Data:** 01/11/2006 · **Tipo:** tradução comentada (Brian McCallister, 2004)
- **Situação em 2026:** Atemporal · a história do MVC (Smalltalk → NeXT → Model 2 na web) é conceito; as ferramentas citadas (Struts, JSF, Tapestry) é que envelheceram.
- **Marcação:** [A] o Akita diz ou endossa ao traduzir · [D] deduzido · [C] complemento seu

## Em uma frase
O "MVC" dos frameworks web (incluindo Rails) é, academicamente, Model 2: uma adaptação do MVC de interfaces desktop para o ciclo requisição/resposta da web.

## Quando a LLM deve consultar este cartão
- Explicar ao PM o que é MVC e como um framework web organiza o código.
- Decidir se cria uma camada extra (DTO, "view model") ou usa o modelo direto na view.
- Escolher entre interface orientada a páginas (workflow) e orientada a eventos (app rico).

## Regras práticas
1. Na web, aceite que a view conheça o modelo; criar uma camada de mapeamento (DTO) que espelha o modelo quase sempre custa mais do que ajustar o template quando o modelo muda. [A] Não vale quando a API é pública e precisa de contrato estável. [C]
2. O modelo representa o domínio e não deve saber nada da view nem do controller. [A]
3. Mantenha o controller como "encanamento": recebe a requisição, chama o modelo, entrega dados à view. [A]
4. Escolha o estilo pela natureza da interface: fluxo de páginas (requisição = transição) para a maioria dos apps web; orientado a eventos para apps tipo Gmail. "Pegue a ferramenta certa para o trabalho." [A]
5. Não trate conceitos como absolutos e imexíveis; discuta definições. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Rails, academicamente, não é MVC, é Model 2 | MVC original pressupõe view que observa o modelo; a web não guarda estado | 2006 | Sim |
| Nada é imexível | Instigar discussão sobre conceitos | 2006 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Struts (Model 2) | Framework web Java | — | Projeto novo | JVM | Obsoleto |
| JSF / Tapestry / RIFE / WebObjects | Componentes de view com estado | — | Projeto novo | JVM | Datado/obsoleto |
| InterfaceBuilder | Montar UI desktop arrastando | Apps Apple (hoje via Xcode/SwiftUI) [C] | — | macOS | Datado (SwiftUI substitui) [C] |
| Seaside | Web com continuations em Smalltalk | Estudo | Produção comum | Smalltalk | Nicho |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "um app com camadas bem separadas", ele usaria o MVC do framework como vem, sem inventar camadas de mapeamento desnecessárias. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a distinção e o pragmatismo sobre DTOs.
- **Concordo em parte:** hoje SPAs (React) trouxeram de volta componentes com estado no cliente, mais parecido com o MVC da NeXT; e o Hotwire/LiveView mistura os dois mundos. [C]

## Termos explicados para o PM
- **MVC:** Model (dados e regras), View (tela), Controller (quem recebe o pedido e coordena). Como restaurante: cozinha, prato, garçom.
- **Model 2:** a versão web do MVC, onde cada página é um pedido novo.
- **DTO:** objeto só para transportar dados entre camadas.

## Ligações
- Design Patterns representam defeitos nas Linguagens — https://akitaonrails.com/2006/10/30/design-patterns-representam-defeitos-nas-linguagens/
