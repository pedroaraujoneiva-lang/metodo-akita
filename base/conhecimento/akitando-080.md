# Cartão: Akitando #80 · O Guia +Hardcore de Introdução à Computação

- **Fonte:** https://akitaonrails.com/2020/06/04/akitando-80-o-guia-hardcore-de-introducao-a-computacao/ · vídeo https://www.youtube.com/watch?v=8G80nuEyDN4
- **Data:** 04/06/2020 · **Situação:** Atemporal (os fundamentos de hardware não mudaram)
- **Base do episódio:** série "Build a 6502 computer", de Ben Eater
- **Marcação de origem:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento, não é do Akita

## Quando consultar

- Ler, gerar ou depurar dados binários: arquivos, protocolos, formatos proprietários.
- Manipular bits: flags, máscaras, permissões, cores em hexadecimal.
- Trocar dados entre sistemas ou arquiteturas diferentes (endianness).
- Recursão profunda, estouro de pilha, estado global.
- Integrar com hardware ou periféricos lentos (Arduino, sensores, displays).
- Decidir entre código claro e código rápido.
- Explicar ao PM um conceito de base.

## Regras

### Dados binários e formatos de arquivo

1. Para entender um arquivo, olhe os bytes crus antes de supor qualquer coisa. Use `xxd` ou `hexdump`. [A]
2. Identifique o formato pela assinatura no início do arquivo ("magic bytes"), não pela extensão. Exemplos: `NES`, `\x89PNG`, `FF D8 FF` (JPEG), `CA FE BA BE` (classe Java). [A exemplos · D regra]
3. Texto também é binário. Para ler um texto, o programa precisa saber a codificação. Use UTF-8 explicitamente ao abrir e salvar arquivos. [A base · C UTF-8]
4. Ao gerar um binário de tamanho fixo (ROM, firmware, cabeçalho), confira o tamanho exato e preencha o resto com um valor conhecido. [A]

### Bits, hexadecimal e flags

5. Escreva valores de bits, endereços, máscaras e cores em hexadecimal (`0xFF`) ou binário (`0b1010`), não em decimal: o tamanho e o padrão ficam visíveis. [A]
6. Para guardar várias opções num byte, use campos de bits: constantes com nome, combinadas com `|` (OR) e testadas com `&` (AND). Muito usado em protocolos de rede. [A]
7. Shift (`<<`, `>>`) multiplica e divide por 2. Use quando o domínio é bits; em conta comum, escreva `* 2` e deixe o compilador otimizar. [A shift · C conta comum]
8. Lembre os limites: 8 bits vão até 255, 16 bits até 65.535 (0xFFFF), 32 bits até ~4,3 bilhões. Um kilobyte (KiB) são 1024 bytes (0x400). [A, corrigido]

### Endianness (ordem dos bytes)

9. Antes de trocar números de vários bytes entre sistemas, defina a ordem dos bytes por escrito. Intel, AMD, ARM e Apple Silicon são little endian; protocolos de rede usam big endian ("network byte order"). [A a maior parte · C Apple Silicon e network order]
10. Prefira um serializador pronto (Protobuf, MessagePack, JSON) a montar bytes na mão. Se precisar montar, deixe a ordem explícita: Python `struct.pack("<H", x)` ou `x.to_bytes(2, "little")`. [A Protobuf · C exemplos]

### Pilha, recursão e estado

11. Cada chamada de função ocupa a pilha. Recursão sem limite garantido estoura a pilha (stack overflow). Se a profundidade depende da entrada do usuário, use iteração. [A conceito · D regra]
12. Em Python o limite padrão de recursão é cerca de 1000 chamadas; não aumente o limite para esconder um algoritmo ruim. [C]
13. Evite estado global. Se uma função precisa alterar algo compartilhado, salve e restaure o valor, ou passe-o como parâmetro e devolva o resultado. [A]
14. Proteção demais também custa: guardar tudo "por garantia" gasta memória e pode criar outro bug. Proteja o que é necessário. [A]

### Qualidade de código

15. Faça primeiro a versão mais simples que funciona. Quando aparecer repetição ou dificuldade de mudar, refatore. [A]
16. Copiar e colar só vale para testar se uma ideia funciona. Antes de entregar, extraia em função. Código duplicado é mais difícil de manter e gera binários maiores. [A]
17. Nenhum número mágico: endereços, limites e códigos viram constantes com nome ou rótulos. [A]
18. Prefira legibilidade. Só troque clareza por desempenho depois de medir (profiling) e se o ganho compensar; diga quanto ganhou. [A]
19. Organize os dados para o cálculo ficar simples. Ex.: datas em ISO 8601 (`AAAA-MM-DD`) se ordenam corretamente como texto. [A exemplo · D regra]

### Depuração e hardware

20. Para achar um bug difícil, desacelere: execute passo a passo (debugger, logs por etapa) e observe o estado em cada passo até achar onde diverge do esperado. [A no hardware · D regra geral]
21. Leitura de sinais deve seguir um evento (interrupção, callback), não um laço que pergunta sem parar. [A]
22. Periféricos lentos não acompanham a CPU: espere o sinal de "pronto" (busy flag, handshake) antes de mandar o próximo dado. Em software, o equivalente é respeitar limites de taxa e filas. [A hardware · D software]
23. Antes de depurar em produção, confira o mapa: qual componente responde a qual endereço, porta ou rota. Endereço sem dono vira dado perdido em silêncio. [D]

## Ferramentas e tecnologias citadas

| Ferramenta | Para quê | Sistema operacional | Quando evitar ou observação |
|---|---|---|---|
| `xxd` | Ver bytes em hexa ou binário (`-b`) e converter de volta para binário | Linux e macOS nativos; Windows via Git Bash ou WSL [C] | Com o `vim`, permite editar binários; para leitura simples, `hexdump` também serve [A] |
| `hexdump` | Ver bytes em hexa; `*` indica linhas repetidas | Linux e macOS | Só leitura [A] |
| `Format-Hex` | Ver bytes em hexa | Windows PowerShell | [C] |
| Python (`bytearray`, `open(..., "wb")`) | Gerar arquivos binários de forma legível | Qualquer | Para formatos complexos, use uma biblioteca do formato [A uso · C observação] |
| Console do navegador (F12) | Experimentar `0b`, `0x`, `<<`, `>>` sem instalar nada | Qualquer | Só para testes rápidos [A] |
| Assembly 6502 + `vasm` (`vasm6502_oldstyle`) | Aprender como a CPU executa; programar hardware retrô | Linux (pacote `vasm`); Windows e macOS pelo site | Não use Assembly em projeto de produto, a não ser que o PM peça hardware dedicado [A ferramenta · D observação] |
| Arduino | Monitorar sinais e prototipar hardware | Qualquer (IDE do Arduino) | Prototipagem, não produção [A] |
| Protobuf | Trocar dados binários entre sistemas, cuidando da ordem dos bytes | Qualquer | Para APIs web simples, JSON basta [A Protobuf · C JSON] |

## Leitura crítica

- **Concordo:** todas as regras de base. São fundamentos de 1975 que continuam valendo em 2026.
- **Concordo em parte:** "mais abstração deixa mais lento". Vale como tendência, mas compiladores e máquinas virtuais modernas (JIT) reduzem muito esse custo. Meça antes de trocar de linguagem por desempenho.
- **Alternativa ao "entenda tudo por baixo" em projeto com prazo:** para um CRUD (sistema de cadastro simples) não é preciso descer ao hardware para entregar. Use a regra para escolher ferramentas e depurar, não como pré-requisito para começar.

### Correções da transcrição

| No original | Correto |
|---|---|
| 4 bits contam até 255 | 4 bits vão até 15; 8 bits vão até 255 |
| 1 megabyte = 1024 bytes (0x400) | 1 kilobyte = 1024 bytes; 1 megabyte = 1024 × 1024 |
| Pinos D9 a D0 | D7 a D0 |
| "Entre 0 e 65353" | 65535 |
| LDA = 0x9a | 0xA9 |
| Posição 4 recebe 0x6000 | Recebe 0x60 |
| `lda 11` | `lda $aa` (errata oficial do vídeo) |
| Pilha estoura com 255 jumps | Cada JSR empilha 2 bytes; cabem cerca de 128 chamadas aninhadas |
| O 6502 "inicia a pilha em 0x0124" | O SP não tem valor definido ao ligar; empilhar diminui o SP |
