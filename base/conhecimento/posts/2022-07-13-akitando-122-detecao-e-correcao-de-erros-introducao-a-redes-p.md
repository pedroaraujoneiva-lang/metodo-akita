# [Akitando] #122 - Detecção e Correção de Erros | Introdução a Redes Parte 2

- **Fonte:** https://akitaonrails.com/2022/07/13/akitando-122-detecao-e-correcao-de-erros-introducao-a-redes-parte-2/
- **Data:** 13/07/2022 · **Tipo:** transcrição Akitando #122
- **Situação em 2026:** Atemporal · Hamming, Reed-Solomon, checksums, RAID e scrubbing são fundamentos estáveis; só o SHA-1 como verificação deve ser trocado por SHA-256.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Corrupção de dados é inevitável (bit rot, bit flip, raios cósmicos); a computação resolve com redundância: em rede é mais barato detectar e pedir de novo, em armazenamento é preciso corrigir, porque não há a quem pedir outra cópia.

## Quando a LLM deve consultar este cartão
- Escolher nível de RAID ou montar NAS/servidor de arquivos.
- Planejar backup e retenção de longo prazo (mídias, nuvem, verificação periódica).
- Verificar integridade de download, upload ou arquivo transferido (hashes).
- Decidir se o sistema deve corrigir erro ou simplesmente repetir a operação (retry).
- Lidar com Base64 (e-mail, JSON com binário) e o custo de tamanho.
- Explicar ao PM por que uma falha "fantasma", sem causa, pode acontecer.

## Regras práticas
1. Nunca use RAID-0 para dados importantes: se um disco morrer, perde-se tudo dos dois. Só para dados que dá para baixar de novo (ex.: jogos). [A]
2. Com só dois discos e dados que importam, use RAID-1 (espelho): perde metade do espaço e um pouco de desempenho, ganha continuidade se um disco morrer. [A]
3. RAID não protege contra bit rot silencioso por si só; use sistema de arquivos com checksum (ZFS, Btrfs) e agende *data scrubbing* periódico (ex.: a cada 3 meses). [A]
4. Em comunicação com quem tem o original (rede, API), prefira detectar erro e repetir (checksum + retry); corrigir custa processamento. Correção é para quando não há outra cópia. [A]
5. Ao distribuir ou baixar arquivo importante (ISO, binário, backup), publique e confira o hash. [A] Use SHA-256, não MD5/SHA-1, que estão quebrados para segurança. [C]
6. Base64 não é criptografia; é só para passar binário por canal de texto, e aumenta o tamanho em cerca de 33%. Considere esse custo antes de mandar arquivos grandes em JSON ou e-mail. [A conceito · C número corrigido]
7. Para backup frio de muitos anos, mídia com camada inorgânica (M-Disc) dura muito mais que CD/DVD/Blu-ray comum, e é mais barata que fita no mesmo nível de durabilidade (para o volume dele). [A]
8. Não gere redundância manual (par2) para mídias que já têm correção embutida (Blu-ray, HD, SSD). [A]
9. Treine o olho para potências de 2: um erro de exatamente 4096 (2^12) cheira a bit flip, não a fraude ou lógica de negócio. [A]
10. Software crítico (ex.: votação) sem auditoria independente certamente tem bugs graves. [A]
11. Quando um problema exige "procurar em metades", pense em busca binária; ela explica por que a redundância fica proporcionalmente menor em blocos maiores. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| RAID-0 nunca para dados importantes | Blocos do arquivo ficam espalhados; um disco morto quebra tudo | Sempre | Sim |
| Programador deve cuidar mais de dados que o usuário comum | Lida com dados dos outros | 2022 | Sim |
| Em rede, retransmitir é melhor que corrigir | Switches em escala de internet não podem gastar CPU corrigindo | 2022 | Sim (Wi-Fi e 4G/5G usam FEC na camada física, mas TCP repete) [C] |
| M-Disc é o melhor para backup frio dele | Camada inorgânica; fita é cara por GB | 2022 | Em parte: precisa conferir disponibilidade de M-Disc em 2026; para quem tem pouco volume, nuvem fria + disco externo costuma ser mais prático [C] |
| RAM sem ECC em casa é aceitável | Reboots frequentes "renovam" a RAM; risco baixo | 2022 | Sim para PC doméstico; servidor/NAS com ZFS idealmente usa ECC [C] |
| Data scrubbing periódico é obrigatório | Erros acumulados viram irrecuperáveis | 2022 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| RAID-0 | Desempenho somando discos | Dados descartáveis | Qualquer dado importante | Qualquer | Atual |
| RAID-1 | Espelhamento | Dois discos com dados importantes | Quando precisa de todo o espaço | Qualquer | Atual |
| RAID-6 | Redundância com muitos discos | NAS | — | NAS | Atual |
| Hamming Code / memória ECC | Detectar e corrigir 1 bit | Servidores, workstations | — | Hardware | Atual |
| Reed-Solomon | Correção em CDs, Blu-ray, HDs, Voyager, par2 | Mídias | — | — | Atual |
| LDPC | Correção mais rápida (O(n)) em discos/SSDs | — | — | Hardware | Atual |
| Checksum Internet 16 bits, CRC, Fletcher | Detectar erro em pacotes | Rede | — | — | Atual |
| MD5 / SHA-1 | Hash de integridade | Só para detectar corrupção acidental | Segurança/assinatura (quebrados) [C] | Qualquer | Datado: use SHA-256 [C] |
| Base64 / uuencode | Binário em canal de texto | E-mail, JSON | Arquivos grandes | Qualquer | Atual (uuencode histórico) |
| Usenet/NNTP, RAR multipartes, par2 | Distribuir arquivos antes do BitTorrent | — | — | — | Histórico |
| M-Disc | Backup óptico de longa duração | Arquivo frio | — | Gravador compatível | Precisa conferir [C] |
| ZFS, Btrfs, Linux RAID (mdadm) | Checksum + scrub | NAS, servidores | — | Linux/BSD | Atual |
| AWS EBS | Disco virtual de blocos | EC2 | — | AWS | Atual |

## Receitas e comandos
- ZFS: `zpool scrub <pool>` para verificar e corrigir dados; agende periodicamente. [A cita `scrub` · C sintaxe]
- Conferir download: `sha256sum arquivo.iso` e comparar com o hash publicado. [C; ele cita md5/sha1]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "servidor de arquivos da empresa com 2 discos", ele faria RAID-1, nunca RAID-0. [A]
- Se o PM pedir mais desempenho e os dados forem recuperáveis de outra fonte, aceitaria RAID-0. [A]
- Se o PM pedir "backup para durar décadas", ele pensaria em mídia durável fora do NAS e verificação periódica. [A/D]
- Se uma integração de rede falha às vezes, ele faria retry com detecção, não tentativa de "consertar" o dado. [D]
- Se aparecer um número estranho que é potência de 2, ele suspeitaria de bit flip ou overflow antes de culpar a lógica. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** RAID-0 vs RAID-1, scrubbing, detectar-e-repetir em rede, Base64 não é criptografia.
- **Concordo em parte:** "em rede não se corrige erro". Na camada física (Wi-Fi, 4G/5G, fibra, Ethernet 10G) há correção direta (FEC); acima dela, TCP detecta e repete. A conclusão prática dele vale para o programador.
- **Discordo / alternativa:** recomendar MD5/SHA-1 para checar integridade. Para corrupção acidental funcionam, mas para detectar manipulação use SHA-256 ou assinatura (GPG/minisign). Custa quase nada a mais.
- **Lembrete [C]:** RAID não é backup. Apagar um arquivo apaga nos dois discos. Mantenha cópia fora (regra 3-2-1).

## Correções
| No original | Correto |
|---|---|
| Base64 fica "133% maior" que o original | Fica 133% **do** original, ou seja, ~33% maior (100 MB viram ~133 MB, como ele mesmo calcula) |
| "Um bloco de rede costuma ter pelo menos 1500 bits" | O pacote Ethernet típico (MTU) tem até 1500 **bytes** |
| "Tudo é gravado magneticamente" | HDs e fitas são magnéticos; SSD e RAM guardam carga elétrica |
| Bloco de 256 bits precisa de 8 bits de redundância | 8 bits localizam o erro; com o bit de paridade geral são 9 (~3,5%) [C] |

## Termos explicados para o PM
- **Bit rot / bit flip:** um bit que muda sozinho com o tempo ou por interferência.
- **Paridade:** marcar se a quantidade de bits 1 é par ou ímpar, para detectar erro.
- **Hamming Code:** esquema de paridade que acha e corrige um bit errado.
- **Reed-Solomon:** correção mais forte, usada em CDs e Blu-rays (por isso disco riscado ainda lê).
- **Checksum / hash:** "impressão digital" do dado; se um bit muda, a impressão muda.
- **RAID:** juntar vários discos para ganhar velocidade (0), segurança (1) ou ambos (5, 6, 10).
- **Data scrubbing:** varredura periódica que relê tudo e conserta o que estragou usando a cópia redundante.
- **ECC:** memória RAM que corrige erro de bit; padrão em servidores.
- **Base64:** jeito de escrever binário só com letras e números; não esconde nada.
- **Dispositivo de bloco:** disco que trabalha com pedaços fixos (blocos), não com arquivos.

## Ligações
- [Akitando] #121 - Como Dados viram Ondas (parte 1): https://akitaonrails.com/2022/07/01/akitando-121-entendendo-transferencia-de-sinais-digitais-introducao-a-redes-parte-1/
- [Akitando] #126 - Criando uma Rede Segura, VPN e NAS: https://akitaonrails.com/2022/08/29/akitando-126-criando-uma-rede-segura-introducao-a-redes-parte-6-vpn-e-nas/
- Configurando meu NAS Synology com NFS no Linux (2025): https://akitaonrails.com/2025/04/17/configurando-meu-nas-synology-com-nfs-no-linux/
