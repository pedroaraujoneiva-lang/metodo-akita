# [Akitando #115] Caminho pro Melhor Teclado do Mundo!

- **Fonte:** https://akitaonrails.com/2022/03/07/akitando-115-caminho-pro-melhor-teclado-do-mundo/
- **Data:** 07/03/2022 · **Tipo:** transcrição Akitando #115
- **Situação em 2026:** Atemporal · os argumentos sobre ergonomia, tamanhos, layouts (QWERTY/Dvorak/Colemak/Workman), teclas desalinhadas como legado da máquina de escrever, firmware QMK e treino deliberado não envelheceram; modelos e preços mudam.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Teclado mecânico melhora a sensação, não a velocidade nem a dor; o que de fato ajuda é se mexer de hora em hora, digitar com os 10 dedos e abandonar o legado da máquina de escrever (teclas desalinhadas), com teclados ortolineares/colunares, split e programáveis em QMK, mesmo sem trocar o QWERTY.

## Quando a LLM deve consultar este cartão
- O PM tem dor no punho/ombro ou pergunta sobre ergonomia do posto de trabalho.
- Escolher tamanho de teclado (100%, TKL, 75%, 65%, 60%, 40%) ou teclado split.
- Avaliar trocar de layout (Dvorak, Colemak, Workman) ou "teclado mágico" que promete 300 palavras por minuto.
- Planejar como reaprender uma habilidade motora (treino deliberado).
- Configurar atalhos/camadas num teclado programável.

## Regras práticas
1. Invista no que você usa por mais horas: colchão, cadeira de escritório honesta (teste na loja; cadeira gamer não supera) e teclado. [A]
2. Dor vem mais de ficar horas parado na mesma posição do que de "postura errada": mude de posição pelo menos a cada hora, levante, estique. [A]
3. Mouse longe à direita força ombro e pescoço: use TKL ou menor, ou trackpad perto do teclado; quem vive no mouse (arte digital) deve considerar mesa digitalizadora. [A]
4. Teclado 100% só para quem digita muitos números (contabilidade, dados). Para o resto, TKL é a troca sem dor; 75% é o melhor para notebook. [A]
5. Não troque QWERTY por Dvorak/Colemak/Workman se você escreve em português e inglês e programa: esses layouts são otimizados para texto em inglês, quebram atalhos (Ctrl+C/V/X/Z no Dvorak) e o QWERTY é universal. Colemak/Workman só fazem sentido para quem escreve inglês o dia todo, e custam ~2 semanas de frustração. [A]
6. Antes de qualquer teclado novo, aprenda a digitar com os 10 dedos; a maioria usa 3 ou 4 e isso causa lesão. [A]
7. Teclado de 40% ou menor só presta se for totalmente programável (QMK): camadas, e teclas com até 4 comportamentos (tocar, segurar, toque duplo, tocar e segurar). Fuja de software proprietário que prioriza RGB (ex.: Razer Synapse no Huntsman Mini). [A]
8. Dê mais trabalho aos dedões (os dedos mais fortes): backspace e enter nos polegares. [A]
9. Use navegação estilo Vim (h j k l numa camada) para não tirar a mão da linha do meio; use Ctrl+Backspace para apagar palavras inteiras. [A]
10. Para reaprender: isole o erro (treine uma letra com o dedo certo centenas de vezes), treine com palavras sem sentido (keybr) para quebrar a memória muscular, depois palavras reais (Monkeytype). Ele voltou a 80–90 ppm em ~6 horas num fim de semana. [A]
11. Velocidade não é a meta: precisão é. Erros quebram a concentração; no dia a dia ninguém digita 100 ppm porque para para pensar. [A]
12. Desconfie de produtos que prometem 200–300 ppm (CharaChorder): é estenografia com dicionário e macros, existe há décadas (Open Steno) e é inútil para código. [A]
13. Teclado split exige digitar certo (cada mão no seu lado); posicione as metades levemente rotacionadas e abertas. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Moonlander MK1 é "o melhor teclado do mundo" para ele | Split, colunar, thumb clusters, camadas ilimitadas, QMK | 2022 | Opinião pessoal; o modelo continua vendido [C] |
| Planck EZ (40% ortolinear) é ótimo para levar na mochila | Cabe num case de Nintendo Switch | 2022 | Sim |
| Teclas desalinhadas só existem por causa das alavancas da máquina de escrever | Mostra na máquina de escrever | 2022 | Explicação aceita [C] |
| QWERTY foi feito para desacelerar o digitador e evitar travar martelos | "Consigo imaginar o raciocínio" | 2022 | História contestada; ele mesmo diz que não sabe [C] |
| Keychron Q1/Q2 eram os melhores da marca | Construção pesada, robusta | 2022 | Ver cartão de 2024 |
| Layout 33% (34 teclas) é o limite | Ben Vallack | 2022 | Curiosidade de entusiasta |
| Sem cadeias de Markov não se faz teclado virtual | Matemática importa | 2022 | Hoje há modelos neurais, mas a ideia (estatística de n-gramas) vale [C] |
| Cadeira Herman Miller Aeron é boa, mas há boas pela metade do preço | — | 2022 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ZSA Moonlander MK1 | Split colunar programável | Trabalho fixo, ergonomia | Orçamento curto (~US$ 360) | Qualquer (USB) | Atual |
| ZSA Planck EZ / OLKB Planck | 40% ortolinear | Mochila | Quem não quer reaprender | Qualquer | Atual (conferir estoque) |
| QMK | Firmware aberto de teclado | Sempre que possível | — | Qualquer | Atual (VIA/Vial também) [C] |
| Oryx + Wally | Configurador web da ZSA (sobre QMK) e gravador de firmware | Teclados ZSA | — | Web; Wally para Win/Mac/Linux | Wally substituído pelo Keymapp [C, conferir] |
| keybr.com, Monkeytype | Treino de digitação | Reaprender, treinar | — | Navegador | Atual |
| Open Steno Project (Plover) | Estenografia | Transcrição | Programação | Todos | Atual |
| CharaChorder | "Chording" | — | Programação | — | Ele considera marketing enganoso |
| Kinesis Advantage 2, Microsoft/Logitech ergonômicos | Teclados em tenda | Dor | — | — | Advantage 360 sucedeu o 2 [C] |
| GergoPlex, kits 3D/JLCPCB | Teclados DIY baratos | Entusiasta | — | — | Atual |
| Keychron K2/K8/K3/Q1/Q2 | Teclados mecânicos | Custo-benefício | — | — | Atual |
| Unicomp | Model M novo (agora TKL) | Buckling spring | Escritório | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM tem dor, ele mandaria primeiro mudar de posição a cada hora e revisar mesa/cadeira; teclado split e colunar seria o passo seguinte, não o primeiro. [A]
- Se o PM quer aprender Dvorak para ficar mais rápido, ele desaconselharia e mandaria treinar 10 dedos no QWERTY. [A]
- Se o PM quer um teclado pequeno, ele exigiria QMK. [A]
- Se aparece um produto milagroso, ele procuraria o conceito antigo por trás (estenografia) antes de acreditar. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** mexer-se a cada hora, precisão > velocidade, QMK, treino deliberado.
- **Concordo em parte:** "6 horas e voltei à velocidade". É o relato de um digitador com 30 anos de prática; para um iniciante, espere semanas. [D]
- **Discordo / alternativa:** a história do QWERTY "para desacelerar" é mito popular discutido por historiadores; o layout evoluiu por vários motivos (inclusive telegrafia). Não use como fato. [C]

## Correções
| No original | Correto |
|---|---|
| "ZFA" (fabricante do Planck EZ/Moonlander/ErgoDox EZ) | ZSA Technology Labs |
| "Hermann Miller" | Herman Miller |
| "Unreal Tournment", "Cormem", "tenleyless" | Unreal Tournament, Cormen, tenkeyless |
| Layout de 34 teclas = "33%" | Ele mesmo usa o termo de forma informal; 34 teclas é cerca de um terço de 104 [C] |
| Dvorak "cientificamente comprovado superior" | Os estudos originais foram conduzidos pelo próprio Dvorak; estudos independentes mostram ganho pequeno [C] |

## Termos explicados para o PM
- **Ortolinear:** teclas em grade perfeita, como uma planilha.
- **Colunar:** colunas alinhadas, mas deslocadas para cima/baixo conforme o tamanho de cada dedo.
- **Split:** teclado dividido em duas metades, uma para cada mão.
- **Camada (layer):** "modo" do teclado em que as mesmas teclas fazem outras coisas, como o Shift faz com letras.
- **QMK:** software livre que roda dentro do teclado; a configuração vai junto para qualquer computador.
- **Estenografia:** técnica de digitar sílabas/palavras inteiras com combinações de teclas, usada em tribunais.

## Ligações
- [Akitando #78] Entendendo Teclados Mecânicos (2020)
- [Akitando #79] Teclados Mecânicos Exóticos (2020)
- Meus Teclados Modernos Favoritos (2024)
