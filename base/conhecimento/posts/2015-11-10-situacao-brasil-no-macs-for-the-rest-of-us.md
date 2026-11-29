# Situação Brasil: No Macs for the Rest of Us

- **Fonte:** https://akitaonrails.com/2015/11/10/situacao-brasil-no-macs-for-the-rest-of-us/
- **Data:** 10/11/2015 · **Tipo:** post (análise de hardware e sistemas)
- **Situação em 2026:** Datado · preços, modelos e Ubuntu 14.04/Unity ficaram para trás; a matriz "perfil de dev → sistema" e a tese sobre software comoditizado vs. proprietário continuam úteis. É o primeiro passo da migração dele de Mac para Linux (2016-2017).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Com o dólar caro, o desenvolvedor brasileiro que não pode pagar um MacBook deve comprar um PC razoável e rodar Linux (Ubuntu LTS para web, Arch para baixo nível); só fique no Windows se for .NET, e tenha um Mac à mão se depender de software proprietário criativo.

## Quando a LLM deve consultar este cartão
- O PM vai comprar computador para desenvolver e tem orçamento limitado.
- Escolher sistema operacional conforme o tipo de desenvolvimento.
- Avaliar se dá para trocar Office/Adobe/Keynote por alternativas abertas.
- Escolher distribuição Linux.

## Regras práticas
1. Escolha o sistema pelo perfil: .NET → Windows; iOS → Mac (Xcode, sem alternativa); web/open source → Linux ou Mac; baixo nível/sistemas → Linux puro. [A]
2. Distro: mais baixo nível → Arch; web apps → Ubuntu LTS (na época 14.04); "estável mas não comum" → Fedora. [A]
3. Prefira o hardware/distro que o fabricante suporta (Dell com Ubuntu pré-instalado): drivers funcionam. [A]
4. Em PC de orçamento apertado, priorize RAM (8 GB+) para evitar swap; SSD se couber. [A] Em 2026: 16 GB e SSD NVMe são o mínimo razoável para dev. [C]
5. Customizar o Linux a fundo é rito de passagem para programador jovem, mas não faça por mais de ~5 anos: depois, produza em vez de customizar. [A]
6. Se seu trabalho depende de software proprietário (Office avançado, Adobe, Final Cut, Keynote), não saia do Windows/Mac; para uso eventual, resolva com VM, Wine ou um Mac antigo. [A]
7. Hackintosh em VirtualBox é instável e lento demais para uso real. [A]
8. Teclado e trackpad de notebook PC barato são ruins; use periféricos externos bons. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| MacBook Pro é o melhor hardware, OS X o melhor SO (com Linux virtualizado para dev) | Acabamento, teclado, trackpad, nada a customizar | 2015 | Ele muda de ideia em 2016-2017 (Arch + Dell XPS); em 2026 os Macs Apple Silicon recuperaram muito terreno [C] |
| Windows fora de cogitação para dev não-.NET | 15 anos de experiência, testou 7 a 10 | 2015 | Revisto após WSL (2016/2019) |
| Open source é o melhor custo-benefício para manter software comoditizado | Linguagens, libs e ferramentas são commodities; core business segue fechado (AdSense) | 2015 | Sim, tese central dele sobre open source |
| Office ainda imbatível; LibreOffice/Google Docs não chegam perto em planilhas complexas | Uso real | 2015 | Em grande parte ainda verdade em 2026 [C] |
| Canonical é a única focada em usabilidade no Linux | Unity, suporte | 2015 | Datado: Unity morreu em 2017; GNOME e KDE amadureceram [C] |
| Abaixo de dólar a R$ 2,50, fica com Mac sem pensar | Custo | 2015 | Referência de preço |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| MacBook Pro | Notebook de dev | Se puder pagar; iOS obrigatório | Orçamento apertado | macOS | Apple Silicon (M-series) muito forte [C] |
| Dell Inspiron 15 5000 | PC custo-benefício | 2015 | — | Ubuntu | Modelo antigo |
| ThinkPad, Vaio | Acabamento melhor | — | — | — | ThinkPad segue boa opção para Linux [C] |
| Asus, Acer | — | — | Durabilidade (opinião 2015) | — | Opinião datada [C] |
| Ubuntu LTS + Unity | Desktop dev web | Iniciantes em Linux | — | Linux | Ubuntu atual (24.04/26.04); Unity extinto [C] |
| Arch / Antergos | Distro para quem quer controle | Baixo nível | — | Linux | Arch atual; Antergos morreu (EndeavourOS sucedeu) [C] |
| Fedora | Estável e atual | — | — | Linux | Atual |
| Homebrew, Xcode, LLVM-Clang | Toolchain no Mac | Dev open source no Mac | Dev de sistemas/baixo nível | macOS | Atuais |
| VirtualBox / VMware Fusion + Vagrant | Linux virtualizado no Mac | 2015 | — | macOS | Ver cartões de Vagrant |
| Wine | Rodar app Windows no Linux | 1Password, Office (eventual) | Dependência diária | Linux | Atual (Proton também) |
| Inkscape, GIMP, Blender | Criação aberta | — | Quando usabilidade profissional é crítica (A) | Linux | Blender virou referência [C] |
| Office, Adobe, Final Cut, Logic, Keynote | Produtividade/criação | Profissionais da área | — | Win/Mac | Atuais |
| Sublime Text 3 | Editor | 2015 | — | Todos | Ver cartão de editores |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "Mac ou PC?", ele perguntaria o perfil: iOS → Mac; .NET → Windows; web → Linux (ou Mac se couber no bolso). [A]
- Se o PM quiser passar dias customizando o desktop Linux, ele diria para usar a distro com bons padrões e trabalhar. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** perfil define sistema; software proprietário prende ao Windows/Mac; open source como commodity.
- **Concordo em parte:** "Windows fora de cogitação": com WSL2 (2019+) o Windows virou opção viável para dev web, como o próprio Akita reconhece no Akitando #56 e #60.
- **Atualização:** em 2026 o PM iniciante pode usar Mac (Apple Silicon), Linux (Ubuntu/Fedora) ou Windows + WSL2 para web; a escolha depende mais de orçamento e preferência. [C]

## Termos explicados para o PM
- **Distro:** "sabor" de Linux (Ubuntu, Fedora, Arch), cada um com suas escolhas de pacotes e atualizações.
- **Swap:** quando a RAM acaba, o sistema usa o disco como memória, muito mais lento.
- **Software comoditizado:** software que virou "mercadoria básica" (compiladores, bibliotecas), onde ninguém ganha dinheiro vendendo, então é mais barato compartilhar.
- **Wine:** camada que permite rodar programas de Windows no Linux.

## Ligações
- [Off-Topic] Software Livre: Exercício de CAPITALISMO · https://akitaonrails.com/2016/04/22/off-topic-software-livre-exercicio-de-capitalismo/
- Arch Linux: A Melhor Distro de Todas · https://akitaonrails.com/2017/01/10/arch-linux-a-melhor-distro-de-todas/
- Off-Topic: Por que Estamos Todos Migrando para Longe da Apple? · https://akitaonrails.com/2017/01/12/off-topic-por-que-estamos-todos-migrando-para-longe-da-apple/
