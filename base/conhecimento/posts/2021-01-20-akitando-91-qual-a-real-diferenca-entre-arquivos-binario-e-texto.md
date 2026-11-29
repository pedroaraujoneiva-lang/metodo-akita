# [Akitando] #91 - Qual a REAL diferença entre Arquivos Binário e Texto??

- **Fonte:** https://akitaonrails.com/2021/01/20/akitando-91-qual-a-real-diferenca-entre-arquivos-binario-e-texto/ · vídeo https://www.youtube.com/watch?v=oSCVb4Ts-G4
- **Data:** 20/01/2021 · **Tipo:** transcrição Akitando #91
- **Situação em 2026:** Atemporal · Bytes, tabelas de caracteres, cabeçalhos ELF/PE/JPEG e shebang funcionam igual.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Todo arquivo é binário; "texto" é só um binário cujos bytes mapeiam para uma tabela de caracteres (ASCII/UTF-8), e o sistema decide o que fazer com um arquivo lendo os bytes do cabeçalho, não a extensão.

## Quando a LLM deve consultar este cartão
- Arquivos com acentos quebrados ("Ã§" no lugar de "ç"), CSV vindo de Excel, encoding errado.
- Script que não executa ("permission denied", erros estranhos de sintaxe do shell).
- Identificar tipo real de um arquivo recebido (upload, anexo), validar uploads.
- Links suspeitos com letras parecidas (phishing por homógrafos, typosquatting).
- Explicar ao PM a diferença entre código-fonte, script e executável.

## Regras práticas
1. Para saber o que um arquivo é, use `file` ou olhe os primeiros bytes com `xxd`; não confie na extensão. [A]
2. Ao validar upload de usuário, cheque a assinatura (magic bytes: `FF D8` JPEG, `7F 45 4C 46` ELF, `4D 5A` executável Windows, `50 4B` ZIP), não só a extensão. [A assinaturas · D regra de segurança]
3. Texto sempre tem um encoding. Grave e leia em UTF-8 explicitamente; se aparecer lixo, provavelmente é outra tabela (Latin-1, Windows-1252, Shift-JIS). [A base · C UTF-8 como padrão]
4. Script em Linux precisa de duas coisas: permissão de execução (`chmod +x`) e shebang na primeira linha (`#!/usr/bin/env python3`). Sem shebang, o shell atual tenta interpretar e dá erro de sintaxe. [A]
5. C (e outras linguagens compiladas) não se executa direto: compile (`gcc hello.c -o hello`) e rode o binário. [A]
6. Desconfie de domínios que parecem certos: letras de alfabetos diferentes podem ter o mesmo desenho (ataque homógrafo) e erros de digitação viram golpe (typosquatting). [A]
7. Protocolo binário = campos em posições fixas de bytes. Para ler/escrever um, siga a especificação byte a byte. [A]
8. Fique íntimo do computador: hexadecimal, binários e streams não são "coisa de outro mundo"; evitar isso limita o programador. Saiba fazer suas próprias peças de Lego. [A]
9. Saiba o que é comando embutido do shell (`cd`, `alias`) e o que é executável (`/usr/bin/echo`): ajuda a depurar PATH e scripts. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Programador não deve fugir de binários e hexadecimal | Quem só monta Lego de alto nível fica limitado | 2021 | Sim |
| Se você acha que entende Unicode, não entende | É assunto complexo | 2021 | Sim |
| Ocidentais têm sorte por usar ASCII/UTF-8 | Línguas com ideogramas exigem tabelas grandes e complicam busca e ordenação | 2021 | Sim, embora UTF-8 hoje resolva o armazenamento para todas as línguas [C] |
| Ataque homógrafo "hoje não é mais possível" | Registradores filtram | 2021 | Em parte: navegadores mostram punycode em casos suspeitos, mas variações ainda aparecem em phishing [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `xxd` (`-b` binário) | Ver bytes | Diagnóstico | — | Linux/macOS (vem com vim) | Atual |
| `file` | Identificar tipo pelo cabeçalho | Sempre que o tipo for duvidoso | — | Linux/macOS | Atual |
| `objdump` | Desmontar executável em Assembly | Estudo, depuração baixa | — | Linux (binutils) | Atual |
| `gcc` / `clang` | Compilar C | — | — | Linux/macOS; Windows via WSL/MSYS2 [C] | Atual |
| `chmod +x` | Dar permissão de execução | Scripts | — | Unix | Atual |
| Bash, Zsh, Fish, PowerShell | Shells (interpretadores de comando) | Automação | — | Bash padrão em Linux; Zsh padrão no macOS desde 2019 [C]; PowerShell no Windows | Atuais |
| IRB / REPLs | Testar código interativamente | Experimentos rápidos | — | Ruby, Python, Node | Atuais |
| Mesen | Emulador NES com depurador | Estudar ROMs | — | Windows/Linux | Ativo |
| ELF / PE / JPEG (JFIF/EXIF) | Formatos de arquivo | — | — | Linux / Windows / qualquer | Atuais |
| ASCII, EUC-JP, Shift-JIS, UTF-8/16/32 | Tabelas de caracteres | UTF-8 para tudo novo [C] | Shift-JIS/EUC só em legado | — | UTF-8 dominante [C] |

## Receitas e comandos
```bash
./hello.c                 # permission denied
chmod +x hello.c && ./hello.c   # erros de sintaxe do bash (não é script)
gcc hello.c -o hello && ./hello # Hello World
xxd -b hello.c | head     # bits
xxd hello | head          # começa com 7f 45 4c 46 ("\x7fELF")
objdump -d hello | less   # Assembly (ex.: endbr64 = f3 0f 1e fa)
file hello Mesen.exe      # ELF 64-bit x86-64 / PE32 .NET
```

## Como o Akita decidiria (heurísticas)
- Se o PM disser "o arquivo veio corrompido", ele abriria em hexa antes de qualquer hipótese. [A/D]
- Se um script não roda, ele checaria permissão e shebang primeiro. [A]
- Se um sistema aceita arquivos de usuários, ele validaria pelo conteúdo, não pela extensão. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** tudo.
- **Corrijo:** a ideia de que UTF-8 é "para línguas ocidentais". UTF-8 codifica todo o Unicode (1 a 4 bytes por caractere) e é o padrão para qualquer idioma; UTF-16 sobrevive por dentro de Windows, Java e JavaScript. [C]
- **Complemento:** em CSV para Excel no Brasil, problemas de acento vêm de Windows-1252 x UTF-8; gravar UTF-8 com BOM costuma resolver. [C]

## Correções
| No original | Correto |
|---|---|
| "10 em decimal é A" (errata dele) | 10 em hexadecimal é A |
| Depois de 0x69 vem 0x70 (errata dele) | 0x6A ... 0x6F, depois 0x70 |
| UTF-8 para línguas ocidentais; UTF-16/32 para outras | UTF-8 serve para todas as línguas [C] |
| MBR são os 512 primeiros bytes da primeira partição | São os 512 primeiros bytes do disco (setor 0), antes das partições |
| ELF = Executable and Linking Format | Executable and Linkable Format |
| Bytes 0 a 4 contêm "ELF" | Bytes 0 a 3: `7F 45 4C 46`; o byte de índice 4 diz 32 (1) ou 64 bits (2) |
| Programa "começa no endereço 0x1000" | Vale para esse binário; o ponto de entrada vem do cabeçalho e varia |
| `echo` é executável em `/usr/echo`, exceto no Zsh | `/usr/bin/echo`; Bash e Zsh também têm `echo` embutido |
| "esse arquivo texto, que agora chamamos de shebang" | ... que agora chamamos de script |

## Termos explicados para o PM
- **Encoding (codificação):** a tabela que diz qual número vira qual letra.
- **ASCII / Unicode / UTF-8:** ASCII tem 128 caracteres; Unicode é a lista universal de todos os símbolos; UTF-8 é o jeito mais comum de gravar Unicode em bytes.
- **Glifo:** o desenho de uma letra numa fonte.
- **Magic bytes / cabeçalho:** os primeiros bytes que identificam o tipo do arquivo.
- **Executável (ELF, PE):** arquivo com instruções de máquina prontas para a CPU.
- **Shebang:** a linha `#!` no topo de um script que diz qual programa vai interpretá-lo.
- **Shell / REPL:** programa que lê um comando, executa e mostra o resultado, em loop.
- **Homógrafo / typosquatting:** domínio falso que parece o verdadeiro.

## Ligações
- Akitando #80 (bytes, hexadecimal): https://akitaonrails.com/2020/06/04/akitando-80-o-guia-hardcore-de-introducao-a-computacao/
- Akitando #93 (Hello World em C, compilação e linkagem): https://akitaonrails.com/2021/03/06/akitando-93-hello-world-como-voce-nunca-viu-entendendo-c/
- Akitando #117 (compilada x interpretada): https://akitaonrails.com/2022/04/15/akitando-117-linguagem-compilada-vs-interpretada-qual-e-melhor/
- Akitando #70 (Git e objetos binários comprimidos): https://akitaonrails.com/2020/02/05/akitando-70-entendendo-git-nao-e-um-tutorial/
