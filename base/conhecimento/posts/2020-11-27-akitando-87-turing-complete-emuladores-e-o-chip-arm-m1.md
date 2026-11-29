# [Akitando] #87 Turing Complete, Emuladores e o Chip ARM M1

- **Fonte:** https://akitaonrails.com/2020/11/27/akitando-87-turing-complete-emuladores-e-o-chip-arm-m1/ · vídeo https://www.youtube.com/watch?v=kz3649U2sJY
- **Data:** 27/11/2020 · **Tipo:** transcrição Akitando #87
- **Situação em 2026:** Atemporal · A teoria (programa = número, máquina universal, emulação, limites da computação) não muda; a parte sobre ARM x Intel acertou a tendência e hoje é histórica.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Todo programa é um número enorme, todo computador consegue simular outro (só mais devagar) e por isso emuladores existem; o ARM emula x86 com facilidade por ter instruções de tamanho fixo e mais registradores, o que ameaçava a hegemonia da Intel.

## Quando a LLM deve consultar este cartão
- Escolher máquina de desenvolvimento ou servidor: Mac com Apple Silicon, PC x86, servidor ARM (Graviton).
- Problemas de compatibilidade de binários e imagens Docker entre `arm64` e `amd64`.
- Explicar ao PM o que é emulador, máquina virtual, RISC x CISC.
- Pedidos "impossíveis": lembrar que existem problemas que nenhum computador resolve (problema da parada).

## Regras práticas
1. Antes de prometer que "com mais máquina resolve", lembre que existem problemas não computáveis (ex.: decidir se qualquer programa termina). Computador quântico também não muda isso. [A]
2. Desempenho não define um computador; capacidade sim. Um aparelho fraco que roda um emulador é um computador. [A]
3. Teste prático para "Turing completo": a linguagem consegue escrever um emulador? Então é. [A, definição informal dele]
4. Emulação de arquitetura mais rica para mais simples (x86 em ARM) é viável; o caminho inverso (ARM em x86) tende a ser lento. Considere isso ao planejar rodar binários de outra arquitetura. [A]
5. Ao usar Mac com Apple Silicon, prefira binários nativos `arm64`; Rosetta 2 funciona bem, mas é camada extra. [A Rosetta · D regra]
6. Não mexa com propriedade intelectual da Nintendo (emuladores/ROMs comerciais): risco jurídico alto. [A]
7. Pagar pelo software que usa é o justo quando se pode; pirataria tem papel de preservação de software que não está à venda, mas o Akita se declara neutro. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| A hegemonia da Intel está com os dias contados | ARM evoluiu nos celulares; emulação remove o lock-in de legado | Nov/2020, lançamento do M1 | Em boa parte se confirmou: Apple 100% ARM, Graviton na AWS, Windows on ARM com Snapdragon X (2024); x86 segue forte em PCs e servidores [C] |
| M1 é mais eficiente por decodificar 8 instruções por clock | Instruções de tamanho fixo permitem decodificador largo | 2020 | Explicação correta em parte; também pesam processo de 5 nm, memória unificada e suporte de hardware à ordem de memória do x86 para o Rosetta [C] |
| Surface Pro X (SQ1) decepcionou | Emulação lenta e só 32 bits | 2020 | Datado: Windows 11 on ARM emula x64 (Prism) e melhorou muito [C] |
| Computador quântico ainda é máquina de Turing | Mais rápido em alguns problemas, não mais capaz | 2020 | Sim |
| Neutro sobre pirataria | Sem solução completa para nenhum lado | 2020 | Opinião pessoal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Apple M1 (ARM64) | CPU de Mac | Desenvolvimento em macOS, bateria | Software só x86 sem tradução, ou que exija Windows x86 nativo [C] | macOS | Sucedido por M2 a M5 [C] |
| Rosetta 2 | Traduzir binário x86-64 para ARM | Rodar app antigo no Mac ARM | Quando há versão nativa | macOS 11+ | A Apple anunciou que vai reduzir o suporte nos próximos macOS (conferir) [C] |
| Rosetta (2006) | Rodar PowerPC em Intel | — | — | Mac OS X | Extinto |
| Surface Pro X / SQ1 | Windows em ARM | — | — | Windows 10 ARM | Superado por Snapdragon X [C] |
| OS/2 | SO com emulação de DOS/Win 3.1 | — | — | — | Histórico |
| Emuladores de console | Rodar jogos antigos, preservação | Hobby | ROMs sem direito | Qualquer | Ativos |

## Receitas e comandos
Programa 6502 como número: `lda #$ff ; sta $6002` → bytes `a9 ff 8d 02 60` → um único número inteiro. [A] (Valor corrigido abaixo.)

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar se deve comprar Mac ARM para desenvolver, em 2020 ele via o M1 com entusiasmo pela eficiência e pela emulação rápida. [A/D] (Conferir cartões posteriores sobre a máquina que ele usa.)
- Se alguém se espantar com "Doom rodando em X", ele explicaria que qualquer computador simula outro, só que mais lento. [A]
- Se o PM pedir um algoritmo que "descubra se qualquer programa trava", ele diria que é impossível em geral. [A base · D aplicação]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** programa = número; limites da computação; emulação é questão de desempenho, não de possibilidade.
- **Concordo em parte:** "um M1 de 2 GHz é duas vezes mais veloz que um Intel de 2 GHz" é simplificação; IPC depende de muito mais que o decodificador. [C]
- **Atualização:** para o PM, em 2026 a escolha de arquitetura importa em Docker: imagens precisam existir em `linux/arm64` e `linux/amd64` (builds multiarquitetura). [C]

## Correções
| No original | Correto |
|---|---|
| `a9 ff 8d 02 60` = 365.068.452.192 | 0xA9FF8D0260 = 730.136.904.288; o binário na tela perdeu um dígito (o byte 0x60 é `01100000`) |
| Rosetta 2 "é um emulador" | É principalmente um tradutor de binário antecipado (AOT), com tradução em tempo de execução quando preciso [C] |
| ARM alterna entre instruções de 16 e 32 bits | Vale para ARM 32 bits (Thumb); no ARM64 (AArch64, o do M1) todas as instruções têm 32 bits [C] |
| Maior supercomputador do mundo usa ARM | Verdade em 2020 (Fugaku); em 2026 o topo da lista TOP500 é x86 com GPUs (conferir lista atual) [C] |
| Errata do próprio Akita | O teste de gravidez do @foone teve componentes trocados; não era o hardware original |

## Termos explicados para o PM
- **Emulador:** programa que imita outro hardware; o software emulado nem percebe.
- **RISC / CISC:** RISC = poucas instruções simples (ARM); CISC = muitas instruções complexas de tamanho variável (x86/Intel/AMD).
- **Registrador:** gaveta de memória dentro da CPU, a mais rápida que existe.
- **Clock / IPC:** clock é o "tique" do processador; IPC é quantas instruções ele faz por tique.
- **Problema da parada:** provar que não existe programa capaz de dizer, para qualquer programa, se ele termina.
- **arm64 / amd64:** nomes das arquiteturas ARM 64 bits e x86 64 bits.

## Ligações
- Akitando #86 (Turing e Von Neumann): https://akitaonrails.com/2020/10/23/akitando-86-o-computador-de-turing-e-von-neumann-por-que-calculadoras-nao-sao-computadores/
- Akitando #80 (6502): https://akitaonrails.com/2020/06/04/akitando-80-o-guia-hardcore-de-introducao-a-computacao/
- Akitando #97 (16 a 64 bits, registradores): https://akitaonrails.com/2021/05/13/akitando-97-so-precisamos-de-640-kb-de-memoria-16-bits-ate-64-bits/
- Akitando #117 (compilação, JIT): https://akitaonrails.com/2022/04/15/akitando-117-linguagem-compilada-vs-interpretada-qual-e-melhor/
