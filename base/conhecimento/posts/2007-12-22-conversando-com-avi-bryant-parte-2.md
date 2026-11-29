# Conversando com Avi Bryant - Parte 2

- **Fonte:** https://akitaonrails.com/2007/12/22/conversando-com-avi-bryant-parte-2/
- **Data:** 22/12/2007 · **Tipo:** entrevista (Avi Bryant, criador do Seaside e do Dabble DB)
- **Situação em 2026:** Histórico · as ideias de fundo (troca entre recurso de servidor e produtividade do time; abstrair URLs e HTML) seguem úteis; o cenário de VMs Ruby (Rubinius, YARV recém-chegado) é de época.
- **Marcação:** [A] o Akita diz · [Av] Avi Bryant diz (o Akita só pergunta) · [D] deduzido · [C] complemento seu

## Em uma frase
Arquitetura é troca de recursos: "compartilhar tudo" gasta mais servidor e economiza desenvolvedor, o que vale para uma startup pequena que serve milhares, não milhões, de usuários.

## Quando a LLM deve consultar este cartão
- Decidir quanto otimizar para escala num produto pequeno ou em começo.
- Escolher entre framework de componentes com estado (Seaside, LiveView) e framework de requisição/URL (Rails).
- Discutir se URLs "bonitas" importam em telas internas.

## Regras práticas
1. Dimensione a arquitetura para o modelo de negócio: se o produto serve milhares de usuários por dia com 4 desenvolvedores, gaste mais hardware para ganhar produtividade do time. [Av] Arquiteturas "share nothing" valem quando se servem milhões (Yahoo, Facebook). [Av]
2. Exponha URLs significativas só onde elas são referenciadas de fora (páginas públicas, links compartilháveis); nas telas internas, não se obceque. [Av]
3. Linguagem pequena e consistente facilita ferramentas, VMs e persistência; considere isso ao avaliar plataformas. [Av]
4. Pessoas inteligentes não brigam por mesquinharias de tecnologia; dá para respeitar visões opostas. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Ruby tem problemas, muitos sendo melhorados (1.9, JRuby, Rubinius) | — | 2007 | Ruby melhorou muito (YJIT); Rubinius morreu [C] |
| Smalltalk é ótima plataforma para aprender | Décadas de maturidade | 2007 | Sim, como estudo |
| Aposta: Rubinius seria a "próxima grande coisa" | — | 2007 | Não se confirmou [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Seaside | Web com componentes e continuations (Smalltalk) | Estudo | Produção comum | Pharo | Nicho |
| Dabble DB | Banco de dados online | — | — | — | Extinto (comprado pelo Twitter em 2010) [C] |
| Rubinius | VM Ruby escrita em Ruby | — | — | — | Abandonado [C] |
| YARV | VM oficial do Ruby desde 1.9 | Sempre (é o Ruby padrão) | — | — | Atual [C] |
| JRuby / IronRuby | Ruby na JVM / .NET | JRuby: integração Java | IronRuby: morto | — | JRuby atual; IronRuby obsoleto [C] |
| WebObjects | Framework web da NeXT/Apple | — | — | — | Obsoleto |
| HAML / Markaby | HTML gerado por código Ruby | — | — | Ruby | HAML nicho; Markaby morto [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "precisamos aguentar milhões de usuários desde o início?", a resposta coerente com esta entrevista é não: otimize para o time, escale depois. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a troca hardware × desenvolvedor; continua valendo (servidor é barato, gente é cara).
- **Concordo em parte:** "AJAX substitui lógica de estado no servidor" — o pêndulo voltou: Phoenix LiveView e Hotwire recolocaram estado e HTML no servidor. [C]

## Termos explicados para o PM
- **Share nothing:** cada servidor não guarda estado próprio; fácil de multiplicar.
- **Share everything:** o servidor guarda o estado da sessão do usuário na memória; mais simples de programar, mais pesado.
- **Continuations:** técnica que "congela" o ponto do programa para retomar depois, como um marcador de livro.
- **VM:** máquina virtual que executa o código da linguagem.

## Ligações
- class Ruby; include Smalltalk; end — https://akitaonrails.com/2007/12/02/class-ruby-include-smalltalk-end/
