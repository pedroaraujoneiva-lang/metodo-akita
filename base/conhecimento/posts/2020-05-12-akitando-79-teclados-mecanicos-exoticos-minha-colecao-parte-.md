# [Akitando #79] Teclados Mecânicos Exóticos | Minha coleção - Parte 2

- **Fonte:** https://akitaonrails.com/2020/05/12/akitando-79-teclados-mecanicos-exoticos-minha-colecao-parte-2/
- **Data:** 12/05/2020 · **Tipo:** transcrição Akitando #79
- **Situação em 2026:** Atemporal · os modelos de teclado são de 2020, mas metade do episódio é aula atemporal: ergonomia, Baudot, ASCII/UTF-8, `\r\n`, TTY/PTY e escape codes VT-100.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Teclado caro é luxo, não produtividade (Keychron K2 é o custo-benefício de 2020); dor se resolve primeiro com postura e digitação correta; e o terminal Unix é herdeiro direto da máquina de escrever e do telex.

## Quando a LLM deve consultar este cartão
- Explicar ao PM o que é TTY, terminal, STDIN/STDOUT, pseudo-terminal.
- Bug de quebra de linha entre Windows e Linux (`\r\n` vs `\n`), arquivos com `^M`.
- Explicar escape codes de cor/cursor no terminal (VT-100/ANSI).
- Recuperar uma sessão gráfica travada no Linux.
- Ergonomia do posto de trabalho; layout US-International vs ABNT2.

## Regras práticas
1. Dor ao digitar: ajuste primeiro cadeira, mesa e monitor (pés no chão, antebraço a 90°, ombros relaxados, tela na altura dos olhos); depois corrija a técnica de digitação; só então pense em teclado ergonômico. [A]
2. Mãos flutuando um pouco acima do teclado; evite pulso apoiado na mesa. Teclado alto pede apoio de pulso. [A]
3. Escolha um layout (US-International ou ABNT2) e fique nele; trocar toda hora derruba a produtividade. Para programar, ele prefere US-International porque colchetes, `<>`, crase e barra invertida ficam no lugar padrão. [A]
4. Não crie macros e remapeamentos se você usa vários teclados em lugares diferentes: não vale criar memória muscular que só funciona em um. [A]
5. Teclado acima de US$ 200 quase não digita diferente de um de US$ 100; paga-se luxo, material e recursos. Abaixo de ~R$ 100 (2020) atrapalha. [A]
6. Prefira switch compatível com Cherry (Gateron, Kailh) para poder trocar keycaps; switches proprietários (Razer, Logitech Romer-G) prendem você. [A]
7. Texto vindo de Windows aparece com `\r` sobrando: configure o Git e o editor para normalizar finais de linha. [A] (Ex.: `git config core.autocrlf` ou `.gitattributes` [C])
8. Toda letra é uma convenção de bits (Baudot 5 bits, ASCII 7 bits, páginas de código de 8 bits, UTF-8). Nunca suponha a codificação. [A + D]
9. Interface gráfica do Linux travou: tente trocar de console com Ctrl+Alt+F3 (outro TTY), logar e matar o servidor gráfico em vez de reiniciar a máquina. [A]
10. Todo programador que usa Linux deve entender TTY (recomenda o artigo "The TTY demystified"). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Keychron K2 é o melhor custo-benefício | Metal, PBT doubleshot, 75% com Home/End/PgUp/PgDn, sem fio, US$ 70–90 | 2020 | Marca continua forte; modelos novos [C] |
| Drop Ctrl é lindo mas não compensa | US$ 200; Blackwidow entrega o mesmo por menos | 2020 | Datado |
| Ultimate Hacking Keyboard é caro demais | US$ 470 com módulos; layout 60% sem Esc | 2020 | Opinião sobre preço vale |
| Microsoft Sculpt seria a recomendação ergonômica | 75%, bem construído, ~60 euros | 2020 | Linha Sculpt foi descontinuada pela Microsoft [C, conferir] |
| Dvorak/Colemak não resolvem dor nem velocidade | Dor vem de postura e técnica | 2020 | Sim |
| Unicomp (Model M novo) vale US$ 95 | Buckling spring original | 2020 | Sim, se aceitar full-size e barulho |
| Imposto de importação brasileiro (60–100%) é estupidez | Experiência pessoal | 2020 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Keychron K2 | Teclado 75% sem fio | Custo-benefício, quem viaja | — | Mac/Win/Linux | Ainda existe (versões novas) |
| Teclados ergonômicos (Sculpt, Kinesis Advantage2/Freestyle, UHK) | Reduzir rotação do pulso | Já arrumou postura e técnica e ainda tem dor | Primeira medida contra dor | Qualquer | Atual |
| IBM Model M / Unicomp | Buckling spring | Entusiasta, trabalha sozinho | Escritório (muito barulhento) | USB (Unicomp) | Atual |
| `tty`, `/dev/pts/N`, `ps aux \| grep tty` | Ver em qual terminal você está e quem usa TTYs | Entender/depurar terminais | — | Linux/Unix | Atemporal |
| Windows Terminal | Terminal moderno com escape codes VT-100 | Windows | conhost antigo | Windows | Atual (padrão no Windows 11) [C] |
| Acentos em teclado bluetooth no Android/iPad | Option/Alt+e, Alt+i, Alt+n, Alt+c | Teclado físico em tablet | — | Android/iPadOS | Conferir |

## Receitas e comandos
```bash
tty                         # mostra o terminal atual, ex.: /dev/pts/0
ruby -e 'puts gets'         # num terminal, espera STDIN
echo "oi" > /dev/pts/0      # de outro terminal: escreve na TELA do pts/0
                            # (aparece na tela; o gets não recebe, ver Correções) [C]
ps aux | grep tty           # quem está pendurado em TTYs (X.org, gdm, shells)
# Ctrl+Alt+F3 = ir ao TTY3; Ctrl+Alt+F2 (ou F1/F7, conforme a distro) = voltar ao gráfico
```

## Como o Akita decidiria (heurísticas)
- Se o PM reclamar de dor no pulso, ele mandaria ajustar mesa/cadeira e treinar digitação (TypingClub, Keybr, ZType) antes de comprar teclado. [A]
- Se o PM quer o "melhor teclado", ele diria que acima de ~US$ 70–100 a diferença é luxo. [A]
- Se aparecer `^M` no código, ele explicaria a origem (carriage return da máquina de escrever) e normalizaria os finais de linha. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a parte de história e Unix é ótima base. Postura antes de equipamento.
- **Concordo em parte:** "editores modernos não usam mais `\r`". No Windows, o padrão de muitos programas ainda é CRLF; o VS Code respeita o arquivo e deixa escolher. Use `.gitattributes` com `* text=auto eol=lf` no projeto. [C]
- **Discordo / alternativa:** nada central.

## Correções
| No original | Correto |
|---|---|
| `echo` para `/dev/pts/0` vai "direto pro script Ruby" | Escrever no `/dev/pts/N` escreve na saída (tela) daquele terminal; o programa não recebe isso como entrada. Para injetar entrada é preciso outro mecanismo (ex.: ioctl TIOCSTI, hoje restrito) [C] |
| ASCII "limitado em 127 combinações" | 128 combinações (0 a 127) |
| Modem de 1200 baud com 8 bits por pulso = 9600 bps | A ideia (baud ≠ bit por segundo) está certa, mas o exemplo é ilustrativo; modems reais de 9600 bps usavam 2400 baud com 4 bits por símbolo [C] |
| GDM é o "gerenciador de janelas gráficas" | GDM é o gerenciador de login (display manager) do GNOME |
| Ctrl+Alt+Backspace reinicia o X | Vem desativado por padrão na maioria das distros; e em Wayland não se aplica [C] |
| "tty0 até tty63 = 64 dispositivos" | São consoles virtuais; não é limite de dispositivos de entrada [C] |
| "Tylix" | Tilix |
| "Kail Silver" | Kailh Silver |

## Termos explicados para o PM
- **TTY:** de TeleTYpewriter. Originalmente uma máquina de escrever ligada ao computador; hoje é o nome do "terminal" no Linux.
- **PTY / pts:** terminal "de mentira" criado por programas como o app de Terminal.
- **STDIN / STDOUT:** a entrada padrão (teclado) e a saída padrão (tela) de um programa.
- **Escape codes VT-100:** sequências invisíveis que mandam o terminal mudar cor, mover cursor etc.
- **`\n` e `\r`:** "nova linha" (desce o papel) e "retorno do carro" (volta ao início da linha). Windows usa os dois; Linux/Mac, só `\n`.
- **Baud:** símbolos por segundo numa linha de comunicação; um símbolo pode carregar vários bits.

## Ligações
- Parte 1: [Akitando #78] Entendendo Teclados Mecânicos (2020)
- [Akitando #80] O Guia Hardcore de Introdução à Computação (cartão `akitando-080.md`)
- [Akitando #115] Caminho pro Melhor Teclado do Mundo (2022)
