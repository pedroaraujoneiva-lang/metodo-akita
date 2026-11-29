# [Akitando #99] Quebrei 3 HDs: Entendendo Armazenamento

- **Fonte:** https://akitaonrails.com/2021/06/09/akitando-99-quebrei-3-hds-entendendo-armazenamento/
- **Data:** 09/06/2021 · **Tipo:** transcrição Akitando #99
- **Situação em 2026:** Atemporal · RAID, blocos, cache de escrita, clonagem bloco a bloco e "nunca confie só na nuvem" continuam valendo; CHS e fdisk por cilindros são históricos; tem vários erros técnicos (ver Correções). Continuação natural: "Desastre no meu NAS" (2026) e "Sempre escolham BTRFS" (2026).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Todo disco vai falhar: tenha redundância (RAID) e várias cópias, entenda que arquivos viram blocos (RAID-0 perde tudo se um disco morre) e que caches entre o programa e o disco trocam segurança por velocidade.

## Quando a LLM deve consultar este cartão
- Planejar backup pessoal ou de pequena empresa; escolher NAS.
- Decidir RAID-0, RAID-1, RAID-5 etc. para um servidor ou estação.
- Explicar por que copiar muitos arquivos pequenos é muito mais lento que um arquivo grande.
- Clonar ou recuperar disco com falha.
- Explicar perda de dados por queda de energia (cache de escrita) e por que data centers têm tanta redundância.

## Regras práticas
1. Nunca confie em um único serviço de nuvem, principalmente gratuito: contas são suspensas por erro ou por senha fraca/sem 2FA. Mantenha cópias locais (PC, notebook, NAS) além de Dropbox/Drive/OneDrive. [A]
2. Ative autenticação em dois passos e use senhas fortes nas contas que guardam seus dados. [A]
3. Baixe e-mails para uma cópia local (ele usa Thunderbird para o Gmail). [A] (ver o cartão de 2026 "Backup de Gmail pra Maildir")
4. Use discos feitos para NAS (WD Red, Seagate IronWolf) em armazenamento ligado 24h; disco doméstico quebra mais fácil. [A]
5. RAID-0 (stripe) só onde perder os dados não importa (ex.: cache que pode ser reconstruído): os blocos de cada arquivo ficam espalhados, então um disco morto destrói tudo. [A]
6. Disco com sinais de falha (SMART) não é para reaproveitar em NAS; HDs transportados soltos na mala costumam chegar danificados. [A]
7. Para salvar um disco que está falhando, clone bloco a bloco (modo raw), sem depender do sistema de arquivos; o disco destino deve ser do mesmo tamanho ou maior. [A]
8. NAS de entrada (ex.: Synology DS420j) serve para backup; para trabalhar direto nele com arquivos grandes, precisa de RAM expansível, cache NVMe e rede de 10 Gbit. [A]
9. Muitos arquivos pequenos custam muito mais operações que um arquivo grande do mesmo tamanho total; para transferir/arquivar, junte em um pacote (zip/tar). [A + D]
10. O tamanho no disco é sempre maior que a soma dos arquivos, porque o último bloco de cada arquivo sobra parcialmente. É normal. [A]
11. Quando o sistema diz "salvo", o dado pode estar só em cache (RAM do SO ou do disco). Em servidores críticos, isso exige redundância (nobreak, RAID, réplicas). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Você sempre recebe exatamente o que paga" em nuvem gratuita | Contas suspensas, sem suporte | 2021 | Sim |
| Drobo foi excelente em 2008, hoje é ultrapassado | — | 2021 | A Drobo faliu em 2023 [C] |
| Synology DS420j é razoável para backup | Faz o que promete | 2021 | Linha atualizada; Synology passou a restringir discos de terceiros em 2025 [C, conferir] |
| WD Red e IronWolf são recomendáveis | Robustez | 2021 | Sim (atenção: WD Red "normal" passou a usar SMR; prefira Red Plus/Pro para RAID) [C] |
| RAID salvou ele várias vezes | Experiência | 2021 | Sim, mas RAID não é backup (ele mesmo descobre em 2026) [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| NAS (Drobo 5N, Synology DS420j/DS920+) | Armazenamento em rede com RAID | Backup e arquivos da casa/escritório | Edição de vídeo direta em modelo de entrada | Rede local | Drobo extinta; Synology atual; ele migra para NAS próprio [C] |
| RAID-0 | Velocidade | Cache descartável | Dados que importam | Qualquer | Atual |
| RAID-5 | Redundância com paridade | NAS com 3+ discos | Discos muito grandes sem backup (reconstrução longa) [C] | Qualquer | Atual; RAID-6/ZFS/btrfs são alternativas [C] |
| SMART | Disco avisa que está falhando | Monitorar sempre | — | `smartctl` no Linux [C] | Atual |
| Duplicador de HD (Mymax) | Clonar disco bloco a bloco sem PC | Disco falhando | — | Hardware | Atual; no Linux, `ddrescue` faz o mesmo [C] |
| `fdisk` | Particionar | Hoje com setores/LBA | Por cilindros (obsoleto) | Linux | Atual (com GPT) |
| GParted, Disk Druid | Particionar com interface | Iniciantes | — | Linux | GParted atual |
| `fsutil fsinfo ntfsinfo c:` | Ver tamanho de setor/cluster no NTFS | Windows | — | Windows | Atual |
| Thunderbird | Cópia local do Gmail | Backup de e-mail | — | Todos | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar onde guardar arquivos da empresa, ele diria: nuvem + cópia local + NAS com redundância, nunca só um lugar. [A]
- Se o PM quiser RAID-0 para "ficar rápido", ele perguntaria se os dados podem ser perdidos; se não, recusaria. [A]
- Se um disco começar a falhar, ele mandaria clonar bloco a bloco antes de tentar qualquer outra coisa. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** múltiplas cópias, RAID-0 é perigoso, caches trocam segurança por velocidade, clonagem raw.
- **Concordo em parte:** "fui salvo pelo RAID". RAID protege contra falha de disco, não contra apagar sem querer, ransomware, bug de firmware ou falha do controlador. Regra 3-2-1 (3 cópias, 2 mídias, 1 fora de casa) [C]. Em 2026 o próprio Akita quase perde 90 TB num NAS ("Desastre no meu NAS").
- **Discordo / alternativa:** a explicação de RAID-5 está errada (ver Correções); não use este cartão como referência técnica de RAID sem as correções.

## Correções
| No original | Correto |
|---|---|
| RAID-5 "espera ter 5 HDs, 4 ligados e 1 cold spare" | RAID-5 exige no mínimo 3 discos; a paridade é distribuída entre todos; o disco reserva (hot/cold spare) é opcional e não faz parte da definição. O nome "5" é só o nível [C] |
| "Cada HD mantém uma parte da cópia do outro drive" | Não há cópia; há paridade (XOR) que permite reconstruir um disco perdido [C] |
| Drobo com 5×4 TB usando "RAID-5" | Drobo usa o BeyondRAID próprio; com 5×4 TB e 1 disco de paridade sobram ~16 TB brutos (~14,5 TiB) [C] |
| "Arquivo de 1 MB ocupa pelo menos 2 blocos de 512 bytes" | 1 MB = 2048 blocos de 512 bytes (ou 256 blocos de 4 KB) |
| "21 mil e trezentos bytes, ou 21,8 megabytes" | 21.300 bytes ≈ 21 KB |
| CHS = "cylinder-sector-head" | Cylinder-Head-Sector |
| HD Barracuda 5400 rpm "6 gigabits por segundo... uns 300 MB/s em média" | 6 Gbit/s é o limite da interface SATA, não do disco; um HD de 5400 rpm faz ~150–200 MB/s sequencial [C] |
| LBA de 48 bits = máximo de 256 TB | 2^48 setores × 512 bytes = 128 PiB [C] |
| "2 elevado a 48 dá 256 terabytes" | 2^48 = 256 T (tera) setores, não bytes [C] |
| "Mau eles sabem" | Mal eles sabem |

## Termos explicados para o PM
- **NAS:** um computador na rede só para guardar arquivos, com vários discos.
- **RAID:** jeito de juntar vários discos para ganhar velocidade (RAID-0) ou segurança (RAID-1, 5, 6).
- **Paridade:** um "dígito verificador" que permite recalcular o disco que morreu.
- **SMART:** sistema do próprio disco que avisa quando ele está perto de falhar.
- **Bloco/setor:** a menor "caixinha" do disco; todo arquivo ocupa um número inteiro delas.
- **Clonagem bloco a bloco (raw):** copiar o disco inteiro, caixinha por caixinha, sem olhar o que são os arquivos.
- **Cache de escrita:** o sistema responde "salvei" antes de gravar de verdade, para ser rápido.

## Ligações
- Desastre no meu NAS! Como quase perdi 90 TB de dados (2026)
- Usuários Linux: sempre escolham BTRFS, não EXT4 (2026)
- Backup de Gmail pra Maildir em Linux (2026)
