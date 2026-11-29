# [Akitando] #102 - Entendendo Sistemas de Arquivos: FAT

- **Fonte:** https://akitaonrails.com/2021/07/20/akitando-102-entendendo-sistemas-de-arquivos-fat/ · vídeo https://www.youtube.com/watch?v=6YQve3KUqJs
- **Data:** 20/07/2021 · **Tipo:** transcrição Akitando #102
- **Situação em 2026:** Atemporal · FAT32/exFAT seguem em pendrives, cartões e na partição EFI; os conceitos (metadados custam espaço, clusters, bit flags, nomes 8.3) não mudaram.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Sistema de arquivos troca endereços crus por nomes e organização, ao custo de metadados; ele mostra isso partindo dos cartuchos (sem sistema de arquivos), passando por FAT12/16/VFAT/FAT32, nomes 8.3, bit flags, até HFS (B+Tree), resource forks e os alternate data streams do NTFS.

## Quando a LLM deve consultar este cartão
- Projeto que gera muitos arquivos pequenos (logs, imagens, PDFs de proposta) — avaliar se vale juntar em um arquivo ou banco.
- Pendrive/cartão que não aceita arquivo > 4 GB (FAT32).
- Arquivos estranhos `__MACOSX` e `._arquivo` em zips vindos de Mac.
- Nomes `PROGRA~1`, caminhos curtos no Windows.
- Guardar vários sim/não num campo (bit flags/bitmask).
- Dados escondidos em arquivos (ADS no NTFS) em análise de segurança.

## Regras práticas
1. Metadados custam espaço: nome, datas, permissões e a unidade mínima de alocação (cluster/bloco) fazem um arquivo pequeno ocupar muito mais que seu conteúdo. Não guarde milhões de coisas minúsculas como arquivos separados; junte num arquivo, num array ou num banco. [A base · D regra]
2. Para vários campos verdadeiro/falso, use um campo de bits (bitmask): 6 flags cabem em 1 byte em vez de 6. [A] Em sistema de negócio, só faça isso se espaço importar; legibilidade costuma valer mais. [C]
3. Cluster grande desperdiça espaço no fim de cada arquivo; cluster pequeno limita o tamanho do volume. É troca. [A]
4. Pendrive em FAT32 não aceita arquivo > 4 GB; use exFAT para portabilidade entre Windows/Mac/Linux. [A limite · C exFAT]
5. Ao compactar no Mac para enviar a Windows/Linux, os `._` e `__MACOSX` são metadados (resource fork); podem ser removidos se não forem necessários. [A base · C dica]
6. Datas com ano de 2 dígitos (YYMMDD) foram economia que gerou o bug do ano 2000; use ano com 4 dígitos (ISO 8601). [A formato · C bug/ISO]
7. Nomes abreviados (CODCLI, NOMCLI) eram necessidade de espaço nos anos 80-90; hoje use nomes claros. [A contexto · D regra]
8. Em análise de segurança no Windows, lembre que arquivos NTFS podem carregar dados escondidos em ADS (`arquivo.txt:segredo`). [A fato · D uso]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| FAT corrompia fácil; NTFS foi um "adianto de vida" | Experiência dos anos 80-90 | Histórico | Sim |
| Windows 95 era um "sistema parasita" sobre o DOS; 95/98/ME foram uma zona | Misturava 16 e 32 bits | Histórico | Opinião comum |
| OS/2 era mais sofisticado que o Windows 95 | 32 bits de verdade | Histórico | Opinião defensável |
| Plug and play de hoje é muito melhor que portas serial/paralela/IDE | Configuração era um sofrimento | 2021 | Sim |
| ADS do NTFS é recurso desperdiçado | Quase nenhum programa usa | 2021 | Sim (exceção: o Windows marca downloads com o stream `Zone.Identifier`) [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| FAT12/FAT16 | Disquetes/HDs antigos | Retro | — | DOS | Obsoletos |
| VFAT / FAT32 | Nomes longos / volumes maiores | Pendrive pequeno, partição EFI | Arquivos > 4 GB | Todos leem | Atual em nichos |
| exFAT | FAT moderno sem limite de 4 GB [C] | Pendrives, cartões SD | Disco de sistema | Todos | Atual |
| NTFS (ADS) | Sistema de arquivos do Windows | Windows | Pendrive para Mac (escrita limitada) [C] | Windows | Atual |
| HFS / HFS+ | Sistema de arquivos antigo do Mac (B+Tree, forks) | — | — | macOS antigo | Substituído pelo APFS |
| HPFS | Sistema de arquivos do OS/2 | — | — | OS/2 | Histórico |
| Mesen | Ver tiles e paletas do NES | Estudo | — | Windows/Linux | Ativo |
| ACPI / AHCI / SATA / PCIe | Interfaces de hardware modernas | — | — | — | Atuais (NVMe substitui AHCI para SSD) [C] |

## Receitas e comandos
```bat
cd c:\progra~1                     :: nome 8.3 ainda funciona
echo "hello world" > hello.txt
echo "isto é um segredo" > hello.txt:segredo
more < hello.txt:segredo           :: lê o stream escondido
```
[A] (Windows, `cmd`.) Listar streams: `dir /r`. [C]

## Como o Akita decidiria (heurísticas)
- Se o PM quiser salvar cada item minúsculo como arquivo próprio, ele apontaria o custo de metadados e sugeriria agrupar. [A base · D]
- Se for preciso economizar bytes em vários sim/não, ele usaria bitmask. [A]
- Se o pendrive recusar arquivo grande, ele explicaria o limite do FAT32. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** metadados custam; bit flags; história útil para entender limites.
- **Complemento:** para o PM, a lição prática é guardar documentos gerados (ex.: PDFs de propostas) em armazenamento de objetos (S3 ou similar) com metadados no banco, não em milhares de arquivos soltos num servidor. [C]

## Correções
| No original | Correto |
|---|---|
| FF hexadecimal = 256 | 0xFF = 255 |
| 2 bits = "meio byte" | 2 bits = 1/4 de byte |
| Cada tile de 8×8 com 2 bits por pixel ocupa 32 bytes | 8×8×2 = 128 bits = 16 bytes (512 × 16 = 8.192 bytes, que bate com a conta dele) |
| Cada arquivo no Linux tem "2 kilobytes de metadados" | Um inode ext4 tem 256 bytes; o que pesa é a alocação mínima de 1 bloco (normalmente 4 KB) por arquivo |
| FAT32 endereça 2^32 clusters, "4 milhões" | Usa 28 bits (~268 milhões de clusters); 2^32 seriam ~4 bilhões |
| Entrada de nome longo tem atributo 0xF = 11111111 | 0x0F = 00001111 |
| VFAT foi "substituído" pelo FAT32 | VFAT (nomes longos) continua dentro do FAT32; o FAT32 mudou o tamanho da tabela |

## Termos explicados para o PM
- **Sistema de arquivos:** o "arquivista" do disco: guarda nomes, pastas e onde está cada pedaço.
- **FAT:** tabela que lista quais blocos do disco pertencem a cada arquivo.
- **Cluster/bloco:** menor pedaço de disco que um arquivo pode ocupar.
- **Metadados:** dados sobre os dados (nome, data, permissões).
- **Nome 8.3:** limite antigo de 8 letras + 3 de extensão.
- **Bitmask / bit flags:** guardar várias opções liga/desliga em um único número.
- **Resource fork / ADS:** "bolso escondido" no arquivo para dados extras.
- **B+Tree:** árvore usada para achar arquivos rápido (ver #95).

## Ligações
- Akitando #101 (partições, boot): https://akitaonrails.com/2021/07/06/akitando-101-tudo-que-voce-queria-saber-sobre-dispositivos-de-armazenamento/
- Akitando #103 (de FAT a ZFS): https://akitaonrails.com/2021/08/03/akitando-103-todos-os-sistemas-de-arquivos-de-fat-a-zfs/
- Akitando #95 (B-Trees): https://akitaonrails.com/2021/04/06/akitando-95-arvores-o-comeco-de-tudo/
- Akitando #97 (memória e cartuchos): https://akitaonrails.com/2021/05/13/akitando-97-so-precisamos-de-640-kb-de-memoria-16-bits-ate-64-bits/
