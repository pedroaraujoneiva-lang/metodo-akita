# [Akitando #81] Aprendendo sobre Computadores com Super Mario (do jeito Hardcore++)

- **Fonte:** https://akitaonrails.com/2020/06/18/akitando-81-aprendendo-sobre-computadores-com-super-mario-do-jeito-hardcore/
- **Data:** 18/06/2020 · **Tipo:** transcrição Akitando #81
- **Situação em 2026:** Atemporal · aula de arquitetura de computadores (somadores, aritmética multibyte, trade-off memória × CPU, mapa de memória, bank switching, emulação, engenharia reversa) usando o NES; os fundamentos não mudam.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Tudo o que uma linguagem te dá de graça (até o `*` da multiplicação) é fruto de décadas de trade-offs; programar bem é resolver problemas sob restrição, e o NES mostra cada camada: portas lógicas, somadores, memória mapeada, mappers, PPU, emulação e hacking.

## Quando a LLM deve consultar este cartão
- Explicar ao PM o trade-off memória × processamento (cache, índice, tabela pré-calculada).
- Decidir se vale uma lookup table / cache para acelerar algo.
- Explicar por que separar lógica de apresentação e fazer atualizações em lote na tela (Virtual DOM, vblank).
- Escrever um emulador, um interpretador ou um parser de formato binário (estrutura: tabela de opcodes → funções).
- Lógica de jogo: atrelar a quadros por segundo, não ao clock.
- Engenharia reversa de binário, cheats, depuração de memória.

## Regras práticas
1. Todo algoritmo troca memória por ciclos. Se precisa de velocidade, pré-calcule e guarde (lookup table); se falta memória, recalcule. Escolha medindo o caso real. [A]
2. Lookup table está em toda parte: cache Redis/Memcached e índices de banco são isso. Mas tabela grande demais também fica lenta para buscar e desperdiça espaço; planeje o tamanho. [A]
3. Não existe fórmula universal mais rápida; fórmulas gerais costumam ser lentas. Para casos específicos, use a fórmula específica (ex.: multiplicar por 2 = shift). [A]
4. "Funciona no meu computador" com números pequenos não prova nada: teste a solução com entradas grandes (somas sucessivas para multiplicar explodem). [A]
5. Separe lógica de apresentação e envie as mudanças de tela em lote, num momento seguro (no NES, o vblank; no navegador, o Virtual DOM do React). Não interrompa o desenho a cada mudança. [A]
6. Em jogos/animações, sincronize com a taxa de quadros (frame rate, vsync), não com o clock da CPU; senão o jogo fica rápido demais em máquina nova. [A]
7. Ao emular/interpretar uma máquina, modele cada componente como uma estrutura de dados (CPU, memória = array de bytes, mapeadores via interface) e as instruções como uma tabela indexada pelo opcode. [A]
8. Para variantes de um mesmo comportamento (os 400+ mappers do NES), defina uma interface comum e implemente cada variante; cubra primeiro as mais usadas. [A]
9. Engenharia reversa: comece pelo que é óbvio (endereços conhecidos de hardware, ex.: 0x4016 = controle), nomeie, e vá expandindo; use tracing e diffs de memória (salvar RAM antes e depois de um evento e comparar). [A]
10. Faça primeiro o que funciona, mas com testes unitários. Ele mostra o decodificador de Game Genie em Crystal "tosco mas testado". [A]
11. Um bom programador se mostra trabalhando com restrições: programar em hardware limitado ensina fundamentos melhor que clonar Flappy Bird. [A]
12. Macros de assembler (ca65) e C via cc65 reduzem a dor de escrever assembly, ao custo de binário menos otimizado. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| 300 ms de resposta numa aplicação web é lento | Comparação com o custo de uma multiplicação ingênua num 6502 | 2020 | Sim (meta comum é < 200 ms) [C] |
| Chips 10 milhões de vezes mais densos não geraram software 10 milhões de vezes melhor | Muito software não roda da melhor forma | 2020 | Sim |
| Cartucho não tem loading porque a ROM é memória | Acesso direto como RAM; trade-off é custo da ROM | Histórico | Sim |
| CRT tem imagem melhor que LCD para jogos antigos | Cita Digital Foundry | 2020 | Discutível; OLED de 2026 reduziu a distância [C] |
| Não existe "o" jeito correto de escrever software | Emuladores diferentes, organizações diferentes | 2020 | Sim |
| Nenhum livro ou curso ensina isso; só problemas difíceis | Filosofia do canal | 2020 | Sim, como atitude |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Wiki NESdev | Documentação completa do NES | Emulador, homebrew | — | Web | Atual (mudou para nesdev.org) [C] |
| Mesen | Emulador NES com depuradores visuais (PPU, memória) | Aprender, hackear | — | Windows, Linux (Mesen 2 multiplataforma) [C] | Atual |
| FCEUX | Emulador NES com TAS Editor e debug | Speedrun, TAS | — | Windows/Linux | Atual |
| cc65 / ca65 / da65 | Compilador C, assembler e disassembler para 6502 | Homebrew NES | Projeto comercial moderno | Linux/Mac/Win | Atual |
| Tile Layer Pro | Editar tiles de ROM | Hacks visuais | — | Windows | Antigo |
| Emulador NES em Go (fork akitaonrails/nes) | Exemplo de estrutura de emulador | Estudo | — | Qualquer | Exemplo |
| Crystal | Decodificador de Game Genie | "Só porque quis" | — | Linux/Mac | Linguagem de nicho |
| RetroArch | Emulador com banco de cheats | Jogar | — | Todos | Atual |
| tasvideos.org (.fm2) | Arquivo de inputs por quadro | Reproduzir speedruns | — | — | Atual |

## Receitas e comandos
```asm
; Soma de 24 bits num 6502: limpar o carry só no começo
START:  CLC
        LDA A_lo
        ADC B_lo
        STA B_lo
        LDA A_mid   ; não limpa o carry: ele leva o "vai um"
        ADC B_mid
        STA B_mid
        LDA A_hi
        ADC B_hi
        STA B_hi
```
- Multiplicação por quadrados: `a*b = ((a+b)² − (a−b)²) / 4`, com tabela de quadrados (n² = (n−1)² + próximo ímpar). Reduz a tabela de ~16 KB para ~0,5 KB. [A]
- Game Genie no emulador: um mapa endereço → {condição, valor}; na leitura da memória, se o endereço tem cheat e (não há condição ou a condição bate), devolve o valor falso. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para "deixar mais rápido", ele perguntaria primeiro onde está o gargalo e se dá para pré-calcular/cachear, avisando o custo de memória. [D]
- Se o PM pedir um jogo, ele separaria lógica de desenho e atrelaria ao frame rate. [A]
- Se aparecer um formato binário desconhecido, ele mapearia endereços/estruturas conhecidas primeiro e faria diffs. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** trade-off memória × CPU, interface para variantes, separar lógica e apresentação.
- **Concordo em parte:** a analogia Virtual DOM = vblank. O princípio (lote) é o mesmo; em 2026 vários frameworks (Svelte, Solid, signals) evitam o Virtual DOM e atualizam só o que mudou, chegando ao mesmo objetivo por outro caminho. [C]
- **Discordo / alternativa:** nada relevante.

## Correções
| No original | Correto |
|---|---|
| 278 × 7 = 1148 | 1946 (errata do próprio Akita) |
| Fórmula com cossenos sem dividir por 2 | Faltou dividir por 2 (errata dele) |
| Super Mario 3 usa o mapper MMC5 | Usa o MMC3 [C] |
| "Uma porta NOT pode ser feita com dois transistores" | Basta um transistor (com resistor); em CMOS usam-se dois [C] |
| CPU "enxerga uma grade de 16 por 15" tiles | A nametable tem 32×30 tiles de 8×8; 16×15 é a grade de atributos de cor (blocos 16×16) [C] |
| "4 cores por tile dentre 12 cores de uma paleta" | Cada paleta tem 4 cores (3 + fundo comum); 4 paletas de fundo e 4 de sprites, escolhidas de ~54 cores do sistema [C] |
| RAM de 0x0000 a 0x1FFF | 2 KB reais (0x0000–0x07FF), espelhados até 0x1FFF [C] |
| "6520" | 6502 |
| ASCII limitado a 127 | 128 valores (0–127) |

## Termos explicados para o PM
- **Porta lógica:** circuito mínimo que combina bits (E, OU, NÃO). Tudo no computador é montado com elas.
- **Carry ("vai um"):** o bit que sobra numa soma e passa para a próxima casa.
- **Lookup table:** tabela com respostas prontas; troca espaço por velocidade. Um cache é isso.
- **Mapper / bank switching:** um "síndico" no cartucho que troca qual pedaço da ROM a CPU enxerga no mesmo endereço.
- **PPU:** o chip de vídeo do NES, avô da placa de vídeo (GPU).
- **Vblank:** pausa entre um quadro e outro em que é seguro mudar o que vai ser desenhado.
- **Emulador:** programa que imita um hardware em software.
- **Disassembly:** transformar o binário de volta em instruções legíveis.

## Ligações
- [Akitando #80] O Guia Hardcore de Introdução à Computação (cartão `akitando-080.md`)
- [Akitando #89] Introdução a Videogames e Emuladores (2020)
- Tudo que Precisa Saber Sobre Retro-Gaming (2025)
