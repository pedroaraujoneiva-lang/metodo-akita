# [Akitando] #103 - Todos os Sistemas de Arquivos: de FAT a ZFS

- **Fonte:** https://akitaonrails.com/2021/08/03/akitando-103-todos-os-sistemas-de-arquivos-de-fat-a-zfs/ · vídeo https://www.youtube.com/watch?v=71o6Tyh2MUk
- **Data:** 03/08/2021 · **Tipo:** transcrição Akitando #103
- **Situação em 2026:** Atual · O panorama (ext4, NTFS, APFS, ZFS, btrfs, exFAT) e os conceitos (journaling, checksum, copy-on-write, snapshots, criptografia) continuam corretos; detalhes de suporte em distros e protocolos de rede mudaram.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
A evolução dos sistemas de arquivos foi de tabelas simples (FAT) a árvores com journaling (NTFS, ext3/4, HFS+) e depois a sistemas com checksum, copy-on-write e snapshots que também gerenciam volumes (ZFS, btrfs, APFS); para guardar dados sérios use ZFS, para trocar arquivos entre sistemas use exFAT, e criptografe sempre o disco.

## Quando a LLM deve consultar este cartão
- Montar servidor de arquivos/backup (ZFS, btrfs, snapshots).
- Escolher sistema de arquivos ao instalar Linux.
- Proteger notebook contra roubo (criptografia de disco).
- Descartar computador/disco com dados sensíveis.
- Trocar arquivos entre Windows, Mac e Linux (pendrive, rede).
- Fazer atualização arriscada e querer "voltar no tempo" (snapshot).
- Escolher cartão SD para câmera/drone.

## Regras práticas
1. **Criptografe o disco de todo notebook e computador de trabalho** (BitLocker no Windows, FileVault no Mac, LUKS no Linux). Senha de login não protege se o disco for montado em outra máquina; a perda de desempenho é imperceptível com AES em hardware. Guarde bem a chave de recuperação. [A]
2. Para descartar disco criptografado, basta destruir a chave. Sem criptografia, apagar arquivo não apaga os dados. [A] Em SSD, sobrescrever várias vezes não é confiável; use criptografia + apagamento seguro do fabricante. [C]
3. Nunca guarde senhas em arquivo de texto, nem "apagado depois": os bytes ficam no disco. [A]
4. Para servidor de armazenamento sério (muitos discos, dados importantes), use ZFS (OpenZFS); em FreeBSD não há o problema de licença que existe no Linux. [A]
5. ZFS é poderoso mas fácil de configurar errado; não use sem entender. [A]
6. Antes de mudança arriscada, tire snapshot (ZFS, btrfs, APFS, Volume Shadow Copy); custa segundos e quase nenhum espaço. [A]
7. Para trocar arquivos entre Windows, Mac, Linux e câmeras, use exFAT; não guarde nada importante só nele. [A]
8. Para compartilhar pastas na rede, NFS tende a "simplesmente funcionar"; entre máquinas Windows, use SMB. [A NFS · C SMB atual]
9. Compressão no sistema de arquivos: ele não recomenda se você não sabe que precisa; não ajuda em arquivos já comprimidos (JPEG, H.265). [A] (Ver leitura crítica.)
10. Cartão SD para vídeo 4K profissional: compre U3/V30 ou melhor; não economize. [A U3 · C V30]
11. Sistemas de arquivos modernos são acessados via VFS: aplicações comuns não precisam saber qual é o sistema por baixo. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| ZFS é o melhor; nenhum outro chega perto para dados sérios | Checksum por bloco, COW, pools, snapshots | 2021 | Sim |
| btrfs é o futuro do Linux; ext4 chegou ao limite | Mesmas ideias do ZFS sem problema de licença | 2021 | Sim; btrfs é padrão no Fedora e openSUSE; ext4 segue padrão no Debian/Ubuntu [C] |
| Usa btrfs no Manjaro | Funciona bem e transparente | 2021 | Pessoal |
| APFS provavelmente supera o NTFS | COW, snapshots, clones, criptografia | 2021 | Opinião razoável |
| Compressão "não compensa o trabalho nem o risco" | Pouco ganho em mídia comprimida | 2021 | Discordo em parte (ver crítica) |
| Criptografia: todo mundo deveria ligar | Notebook roubado expõe dados | 2021 | Sim |
| exFAT é "neandertal", mas é o único universal | Simples e rápido | 2021 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ext2/ext3/ext4 | Sistema de arquivos padrão do Linux | Desktop/servidor simples Linux | Quando precisa de snapshots/checksums de dados | Linux | ext4 atual |
| XFS / JFS | Journaling de alto desempenho | XFS: servidores com arquivos grandes (padrão no RHEL) [C] | — | Linux | XFS atual; JFS nicho |
| ReiserFS | Primeiro journaling no Linux | Nunca | Sempre | Linux | Removido do kernel em 2024-2025 [C] |
| NTFS | Sistema do Windows (journal, ACL, ADS, compressão) | Windows | Pendrive para Mac/Linux | Windows | Atual (ReFS para servidores) [C] |
| HFS+ / APFS | Sistemas do Mac | APFS no Mac | APFS em disco para Windows | macOS/iOS | APFS atual |
| ZFS / OpenZFS | FS + gerenciador de volumes com checksum, COW, snapshots | Servidores de armazenamento, NAS | Quem não vai estudar a configuração | FreeBSD, Linux (módulo externo), TrueNAS [C] | Atual |
| btrfs | FS COW com snapshots no Linux | Desktop Linux, snapshots | RAID 5/6 do btrfs (ainda não recomendado) [C] | Linux | Atual |
| exFAT | Troca entre sistemas, câmeras | Pendrives, SD | Dados permanentes | Todos | Atual |
| NFS / SMB | Compartilhar pastas pela rede | NFS entre Unix; SMB3 com Windows [C] | SMB1/CIFS (inseguro) [C] | Todos | Atuais |
| BitLocker / FileVault / LUKS | Criptografia de disco | Sempre | — | Windows / macOS / Linux | Atuais |
| `fsck`, `stat`, Scandisk | Checagem e metadados | Diagnóstico | — | Linux / Windows antigo | `fsck`/`stat` atuais |

## Receitas e comandos
- Ver metadados de um arquivo: `stat arquivo` (Linux). [A]
- Snapshot ZFS: `zfs snapshot pool/dados@antes-update` · voltar: `zfs rollback pool/dados@antes-update`. [C]
- Snapshot btrfs: `btrfs subvolume snapshot / /.snapshots/antes-update`. [C]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um servidor de arquivos para guardar documentos da empresa, ele iria de ZFS (provavelmente FreeBSD/TrueNAS), com RAID-Z e snapshots. [A/D]
- Se o PM perguntar se precisa criptografar o notebook, a resposta é sim, sempre. [A]
- Se o PM for doar/vender um computador antigo, ele lembraria que apagar não basta; com disco criptografado, basta descartar a chave. [A]
- Se precisar passar arquivos de Mac para Windows num pendrive, exFAT. [A]
- Se houver atualização de sistema arriscada, ele tiraria snapshot antes. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** criptografia sempre; ZFS para armazenamento sério; snapshots; exFAT como formato de troca.
- **Discordo em parte:** compressão. Em ZFS e btrfs, compressão transparente com LZ4 ou Zstd é barata, quase nunca prejudica e muitas vezes acelera (menos bytes lidos do disco); é recomendação padrão do OpenZFS. Em arquivos já comprimidos o ganho é zero, mas o custo também é mínimo. [C]
- **Corrijo:** NTFS **não** tem checksum de dados (só o ReFS tem). E o recomendado em 2026 para redes Windows é SMB3; "CIFS" é o dialeto antigo do SMB1, que deve ser desligado. [C]
- **Alternativa para o PM:** em empresa pequena sem administrador de sistemas, um NAS pronto (Synology com btrfs, TrueNAS com ZFS) ou armazenamento em nuvem com versionamento dá os benefícios sem montar servidor do zero. [C]

## Correções
| No original | Correto |
|---|---|
| ZFS = "Zetta File System" | Originalmente "Zettabyte File System"; hoje só ZFS |
| NTFS "implementa checksums" | NTFS não tem checksum de dados; ReFS tem |
| CIFS é sucessor do Samba; SMB é o Samba bugado | SMB é o protocolo (versões 1, 2, 3); CIFS é um dialeto do SMB1; Samba é a implementação aberta para Linux. Use SMB3 |
| HFS+ passou a ter journal no System 8.1 | HFS+ saiu no Mac OS 8.1 (1998); journaling chegou no Mac OS X 10.2.2 (2002) |
| Mac OS X lançado em 2000 | Beta público em 2000; versão 10.0 em 2001 |
| exFAT aberto em 2006 | Criado em 2006 como proprietário; a Microsoft publicou a especificação e liberou para o Linux em 2019 |
| ext4 só tem checksum no journal | ext4 tem checksum de metadados (não de dados) |
| "UHS-II é para U3" | Barramento (UHS-I/II) e classe de velocidade (U1/U3, V30...) são independentes |
| Sobrescrever várias vezes garante apagar | Vale para HD magnético antigo; em SSD não é confiável [C] |
| "dedup" listado como algoritmo de checksum | Deduplicação é outra função; checksums do ZFS são fletcher4, SHA-256 etc. |

## Termos explicados para o PM
- **Journaling:** "diário" onde o sistema anota o que vai fazer antes de fazer; se cair a luz, ele termina ou desfaz.
- **Checksum:** número de conferência que detecta dados corrompidos (como dígito verificador).
- **Copy-on-write (COW):** em vez de apagar e reescrever, grava a versão nova ao lado e só troca o ponteiro no fim.
- **Snapshot:** "foto" instantânea do disco para voltar depois, sem copiar tudo.
- **Pool / gerenciador de volumes:** juntar vários discos e enxergá-los como um só.
- **Deduplicação:** guardar uma vez só blocos idênticos.
- **inode / dentry / VFS:** fichas internas do Linux que descrevem arquivos e pastas; o VFS é a camada que permite vários tipos de sistema de arquivos.
- **NFS / SMB:** jeitos de acessar pastas de outra máquina pela rede.

## Ligações
- Akitando #102 (FAT): https://akitaonrails.com/2021/07/20/akitando-102-entendendo-sistemas-de-arquivos-fat/
- Akitando #101 (RAID, NAS): https://akitaonrails.com/2021/07/06/akitando-101-tudo-que-voce-queria-saber-sobre-dispositivos-de-armazenamento/
- Akitando #70 (Git, a comparação com snapshots COW): https://akitaonrails.com/2020/02/05/akitando-70-entendendo-git-nao-e-um-tutorial/
- Akitando #95 (B+Trees): https://akitaonrails.com/2021/04/06/akitando-95-arvores-o-comeco-de-tudo/
- Akitando #74 (licenças GPL x outras; contexto do problema CDDL): https://akitaonrails.com/2020/03/18/akitando-74-emacs-vs-java-oracle-vs-google/
