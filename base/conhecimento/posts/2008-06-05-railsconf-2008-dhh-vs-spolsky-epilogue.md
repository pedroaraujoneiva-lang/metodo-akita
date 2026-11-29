# RailsConf 2008 - DHH vs Spolsky, epilogue

- **Fonte:** https://akitaonrails.com/2008/06/05/railsconf-2008-dhh-vs-spolsky-epilogue/
- **Data:** 05/06/2008 · **Tipo:** post (cobertura de keynotes)
- **Situação em 2026:** Atemporal · as ideias de produto (Spolsky), de convenções e investimento pessoal (DHH) e de TDD (Kent Beck) continuam válidas.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Produtos vencem por fazer o usuário feliz, por estética e por cultura; programadores vencem fazendo o que importa primeiro, investindo em si mesmos, dormindo e ensinando; brigas de ego fazem mal aos dois lados.

## Quando a LLM deve consultar este cartão
- Discutir com o PM o que torna um produto bem-sucedido (UX, estética, percepção).
- Decidir entre dar muitas opções de configuração ou escolher padrões sensatos.
- Priorizar backlog ("10x produtivo" = fazer só o necessário).
- Explicar o espírito de convenções do Rails e do TDD.

## Regras práticas
1. Ao desenhar um fluxo, dê ao usuário a sensação de controle: prefira uma tela onde ele faz as coisas na ordem que quiser (checkout da Amazon) a um "assistente" rígido passo a passo. [A, relatando Spolsky]
2. Leve estética a sério: as pessoas preferem o bonito ao que só funciona; mas skin não conserta software que não funciona. [A, relatando Spolsky]
3. Escolha padrões por quem usa: as pessoas gostam de ter escolhas mais do que de fazer escolhas. Decida o padrão e permita mudar (convenção sobre configuração). [A, relatando DHH]
4. Ser 10x mais produtivo é codificar só o que é necessário e priorizar o que interessa primeiro, não digitar mais. [A]
5. Não trabalhe com privação de sono: atenção, foco e produtividade caem. Ele admite que dorme pouco, mas não recomenda. [A]
6. De tempos em tempos comece algo do zero; ensina mais do que só manter. [A, relatando DHH]
7. Ensine e compartilhe: quem transmite conhecimento aprende mais. [A]
8. Em TDD, escreva primeiro o teste que falha, depois o mínimo para passar (relato de Kent Beck). [A]
9. Numa crítica agressiva, retire os palavrões e veja o que sobra: às vezes há uma sugestão útil (Kent Beck sobre Zed Shaw). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Rails é mais cultura que tecnologia | Felicidade do programador, estética do código | 2008 | Sim [D] |
| O "surplus" do Rails não dura para sempre | Algo vai mudar as regras; invista em você | 2008 | Sim; confirmou-se com a ascensão do JavaScript/IA [C] |
| Rixas de ego são nocivas | DHH x Spolsky terminou com os dois no palco | 2008 | Sim |
| Diversifique suas capacidades | Não seja "soldadinho de chumbo" | 2008 | Sim, tema recorrente |
| 20% do tempo livre (37signals) compensa | Um programador que rende muito mais vale | 2008 | Em parte; poucas empresas mantêm [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Rails (convention over configuration) | Framework web com padrões prontos | Apps web de negócio | — | Todos | Atual (Rails 8) [C] |
| TDD | Escrever teste antes do código | Lógica de negócio | Protótipos descartáveis [C] | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir uma tela de configurações com dezenas de opções, ele tenderia a escolher bons padrões e esconder o resto. [D]
- Se o PM quiser "mais funcionalidades" para competir, ele lembraria que estética e experiência podem pesar mais que a lista de recursos. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** padrões sensatos e foco no essencial; TDD como disciplina.
- **Concordo em parte:** "obsessão por estética" (bateria não removível do iPhone) também gera custos de reparo e sustentabilidade. [C]
- **Discordo / alternativa:** nada relevante.

## Termos explicados para o PM
- **Convention over configuration:** o framework já decide nomes e estrutura; você só configura o que foge do padrão.
- **TDD (desenvolvimento guiado por testes):** escrever o teste que diz o que o código deve fazer antes do código.
- **Keynote:** palestra principal de um evento.

## Ligações
- RailsConf 09 - DHH - O Segredo da Produtividade: https://akitaonrails.com/2009/05/08/railsconf-09-dhh-o-segredo-da-produtividade/
