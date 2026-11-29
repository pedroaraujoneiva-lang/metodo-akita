# [Akitando] #80 - O Guia +Hardcore de Introdução à COMPUTAÇÃO

- **Fonte:** https://akitaonrails.com/2020/06/04/akitando-80-o-guia-hardcore-de-introducao-a-computacao/ · vídeo https://www.youtube.com/watch?v=8G80nuEyDN4
- **Data:** 04/06/2020 · **Tipo:** transcrição Akitando #80 (parte 1 de 2; base: série "Build a 6502 computer", de Ben Eater)
- **Situação em 2026:** Atemporal · Bits, hexadecimal, CPU, barramento, memória, Assembly e pilha funcionam igual desde 1975.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita
- **Nota:** existe um cartão de referência mais longo em `llm/conhecimento/akitando-080.md`; este cartão segue o modelo novo e resume o mesmo conteúdo.

## Em uma frase
Todo programa, em qualquer linguagem, vira bytes de instrução que uma CPU simples executa lendo e escrevendo endereços de memória; ter essa imagem mental torna você um programador melhor, e "linguagem de máquina" é só Lego que ninguém te mostrou.

## Quando a LLM deve consultar este cartão
- Ler, gerar ou depurar dados binários (arquivos, protocolos, formatos proprietários).
- Manipular bits: flags, máscaras, permissões, cores em hexadecimal.
- Trocar números de vários bytes entre sistemas (endianness).
- Recursão profunda, estouro de pilha, estado global.
- Integrar com hardware lento (Arduino, sensores, displays).
- Decidir entre código claro e código rápido.
- Explicar ao PM conceitos de base (byte, endereço, CPU, Assembly).

## Regras práticas
1. Para entender um arquivo, olhe os bytes crus antes de supor; use `xxd` ou `hexdump`. [A]
2. Identifique formato pela assinatura no início (magic bytes), não pela extensão. [A exemplos · D regra]
3. Escreva endereços, máscaras e cores em hexadecimal (`0xFF`) ou binário (`0b1010`), não decimal. [A]
4. Várias opções num byte = campos de bits com constantes nomeadas, combinadas com `|` e testadas com `&`. [A]
5. Lembre os limites: 8 bits = 0 a 255; 16 bits = 0 a 65.535; 1 KiB = 1024 bytes. Overflow acontece silenciosamente. [A, corrigido]
6. Antes de trocar números de vários bytes entre sistemas, defina a ordem dos bytes (little/big endian); prefira serializador pronto (Protobuf, JSON). [A Protobuf · C resto]
7. Recursão sem limite estoura a pilha; se a profundidade depende da entrada do usuário, use iteração. [A conceito · D regra]
8. Evite estado global; se precisar alterar algo compartilhado, salve e restaure, ou passe como parâmetro. [A]
9. Primeiro a versão mais simples que funciona; copiar e colar só para provar ideia; depois extraia em função/sub-rotina. [A]
10. Nada de números mágicos: endereços e limites viram constantes ou rótulos. [A]
11. Legibilidade antes de otimização; troque clareza por velocidade só depois de medir. [A]
12. Leitura de entrada deve reagir a evento (interrupção, callback), não a laço que pergunta sem parar (polling). [A]
13. Periférico lento: espere o sinal de "pronto" antes do próximo dado; em software, respeite filas e limites de taxa. [A hardware · D software]
14. Para achar bug difícil, desacelere: passo a passo, observando o estado em cada etapa. [A no hardware · D geral]
15. Mais conveniência na linguagem = mais abstração = tende a ser mais lento; sempre há troca entre conveniente, rápido e seguro. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| O 6502 é bom ponto de partida para entender computação | Simples, usado no NES, Apple II, Commodore; princípios iguais aos de hoje | 2020 | Sim |
| Linguagem de máquina não é inatingível | Hardware é Lego; parece difícil só porque você nunca viu | Atemporal | Sim |
| Todo código vira instruções parecidas com as do 6502 | Compilador/interpretador sempre termina em bytes de máquina | Atemporal | Sim |
| Abstração custa desempenho | Cada camada de conveniência adiciona trabalho | 2020 | Em parte: JIT e compiladores modernos reduzem o custo [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `xxd` / `hexdump` | Ver bytes em hexa/binário | Inspecionar arquivos | — | Linux/macOS; Windows via WSL/Git Bash [C] | Atemporal |
| Python (`bytearray`, `open(...,"wb")`) | Gerar binários (ROM) | Formatos simples | Formatos complexos (use biblioteca) [C] | Qualquer | Atual |
| Assembly 6502 + `vasm` | Aprender CPU; hardware retrô | Estudo | Produto comercial | Linux (pacote), Windows/macOS pelo site | Nicho educacional |
| Arduino | Monitorar sinais, prototipar | Protótipo | Produção | Qualquer | Atual |
| Kit Ben Eater 6502 | Montar computador em protoboard | Estudo | — | Hardware | Atual |
| RetroArch e emuladores | Rodar jogos antigos | Hobby/estudo | — | Qualquer | Atual |
| Console do navegador (F12) | Testar `0x`, `0b`, `<<`, `>>` | Testes rápidos | — | Qualquer | Atual |

## Receitas e comandos
```python
rom = bytearray([0xea] * 32768)   # 32 KB preenchidos com NOP
rom[0x7ffc] = 0x00; rom[0x7ffd] = 0x80   # vetor de reset -> 0x8000
open("rom.bin", "wb").write(rom)
```
```bash
hexdump -C rom.bin
vasm6502_oldstyle -Fbin -dotdir programa.s   # gera a.out binário
```
(Endereços e opções conforme o vídeo; confira na documentação do vasm.) [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para "ler um arquivo de formato estranho", ele começaria abrindo o arquivo em hexa e procurando a assinatura. [A]
- Se houver valor solto no código, ele exigiria constante com nome. [A]
- Se o PM pedir otimização prematura, ele pediria medição antes. [A]
- Se a dúvida for "qual linguagem é mais rápida", ele explicaria que tudo vira instrução de máquina e que a diferença está nas camadas de abstração. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** todas as regras de base.
- **Concordo em parte:** "mais abstração = mais lento". Tendência, não lei; meça.
- **Alternativa:** para um CRUD simples não é preciso descer ao hardware para entregar. Use este conhecimento para escolher e depurar, não como pré-requisito. [C]

## Correções
| No original | Correto |
|---|---|
| 4 bits contam até 255 | 4 bits até 15; 8 bits até 255 |
| 1 megabyte = 1024 bytes (0x400) | 1 kilobyte = 1024 bytes |
| Pinos D9 a D0 | D7 a D0 |
| "Entre 0 e 65353" | 65535 |
| LDA = 0x9a | 0xA9 |
| `lda 11` | `lda $aa` (errata oficial) |
| Pilha estoura com 255 jumps | Cada JSR empilha 2 bytes; cabem ~128 chamadas aninhadas |

## Termos explicados para o PM
- **Bit/byte:** bit é 0 ou 1; byte são 8 bits (0 a 255).
- **Hexadecimal:** base 16 (0-9, A-F); 2 dígitos = 1 byte.
- **CPU:** o chip que executa instruções uma por vez.
- **Barramento de endereços/dados:** os "fios" por onde a CPU diz qual endereço quer e recebe o valor.
- **Assembly:** linguagem que é um apelido legível para cada instrução de máquina.
- **Pilha (stack):** área de memória onde a CPU guarda o caminho de volta de cada função chamada.
- **Interrupção:** sinal que faz a CPU parar e atender um evento.
- **Endianness:** a ordem em que os bytes de um número são guardados.

## Ligações
- Akitando #86 (Turing e Von Neumann): https://akitaonrails.com/2020/10/23/akitando-86-o-computador-de-turing-e-von-neumann-por-que-calculadoras-nao-sao-computadores/
- Akitando #87 (emuladores, M1): https://akitaonrails.com/2020/11/27/akitando-87-turing-complete-emuladores-e-o-chip-arm-m1/
- Akitando #97 (16 a 64 bits, memória): https://akitaonrails.com/2021/05/13/akitando-97-so-precisamos-de-640-kb-de-memoria-16-bits-ate-64-bits/
- Akitando #93 (Hello World em C): https://akitaonrails.com/2021/03/06/akitando-93-hello-world-como-voce-nunca-viu-entendendo-c/
