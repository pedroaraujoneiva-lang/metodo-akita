# Desastre no meu NAS! Como quase perdi 90 TB de dados

- **Fonte:** https://akitaonrails.com/2026/10/06/desastre-no-meu-nas-como-quase-perdi-90-tb-de-dados/
- **Data:** 06/10/2026 (atualizado em 11/10/2026) · **Tipo:** post-mortem
- **Situação em 2026:** Atual · o melhor relato do acervo sobre RAID, reconstrução, migração de dados em massa e verificação de backup; complementa e corrige na prática o Akitando #99 (2021). Preços e cotações são de out/2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Num NAS com paridade simples (SHR ≈ RAID-5), um disco que dava erro havia um mês sem notificação falhou durante a reconstrução de um upgrade; ele salvou 90 TB copiando tudo para um NAS novo em RAID-6/ZFS, e as lições são: paridade dupla para discos grandes, troque primeiro o disco doente, deixe folga, tenha para onde copiar, verifique backups contra um inventário independente e meça antes de paralelizar.

## Quando a LLM deve consultar este cartão
- Escolher nível de RAID/ZFS para armazenamento sério; planejar trocas de disco.
- Migrar ou evacuar grandes volumes de dados (rsync, paralelismo, verificação).
- Projetar backup e testar se ele realmente cobre tudo.
- Servidor travado por NFS de NAS fora do ar; regressão de kernel.
- Dimensionar NAS (CPU/RAM para ZFS), thin × thick provisioning, snapshots.
- Avaliar nuvem × local para dezenas de TB.

## Regras práticas
1. Todo disco falha (Backblaze: ~1,4–1,7% ao ano; 8 discos ≈ 11% de chance de algum falhar por ano, >40% em 5 anos). MicroSD é mídia de transporte, nunca única cópia. [A]
2. Com discos grandes (20 TB+), use paridade dupla (RAID-6, SHR-2, RAIDZ2): a reconstrução leva dias e lê 100+ TB, exatamente quando o segundo disco aparece. [A]
3. Antes de qualquer troca, olhe SMART e logs de cada disco; não confie só na notificação do fabricante (a dele falhou). Troque primeiro o disco doente, depois o de upgrade. [A]
4. Mantenha folga e alerta (85%): trocar disco às pressas porque o volume encheu foi o gatilho. [A]
5. Tenha um plano B para onde copiar (um segundo NAS, mesmo modesto); sem ele, a emergência custou R$ 185 mil. Mantenha discos reserva. [A]
6. RAID não é backup; tenha off-site do crítico. Nuvem para tudo é inviável com dezenas de TB (90 TB a 1 Gbit/s = 8+ dias; S3 ≈ US$ 2 mil/mês). [A]
7. Em array degradado: não mexa em mais nada; copie para fora primeiro e só depois tente reparar. "O reparo perigoso vem por último." [A]
8. Pesquise o hardware antes de aceitar a proposta no susto: ZFS com RAID-6 precisa de CPU e RAM (mínimo 8 GB; 16+ para pools grandes); ARM com 4 GB seria downgrade. [A]
9. Na cópia, exclua o que não é dado real (pastas `#snapshot` vistas por SMB, repositórios restic com milhões de arquivos pequenos que serão refeitos). [A]
10. Desconfie de sucesso silencioso: a ferramenta (HBS 3) reportava "verde" pulando 901 GB sem permissão e 113 arquivos com nomes não suportados. Verifique contra um inventário independente da origem. [A]
11. Prefira rsync direto entre os NAS: `rsync -a --numeric-ids -W --partial --timeout=600`, com retry, e nunca `--delete` durante a migração (destino sempre superconjunto). [A]
12. Paralelismo se calibra medindo: trabalho limitado por banda (arquivos grandes) divide pouco; limitado por latência (milhões de arquivos pequenos) divide muito, e o shard se escolhe por contagem de arquivos. [A]
13. A verificação não pode herdar os excludes da cópia; refaça a prova sem filtros e de novo imediatamente antes de destruir a origem (verificação tem prazo de validade). [A]
14. SMART "PASSED" não mede lentidão: diagnostique array lento com utilização e latência por disco; disco consumidor sem ERC/TLER pode travar o array inteiro. [A]
15. Jumbo frames (MTU 9000) só funcionam se todos no caminho (placas e switch) estiverem iguais. [A]
16. Em migração em massa, desligue snapshots; ligue depois. Thick provisioning pode impedir snapshots (reserva + escrito > pool); converta para thin. [A]
17. NFS da QNAP: permissões são por cliente; teste escrita (`touch`, `ls -ln`) de cada máquina. Montagens NFS "hard" com NAS morto travam o servidor; não fique martelando o sshd (piora o banimento); use console físico. [A]
18. Sistema transacional com snapshots (openSUSE MicroOS) transforma regressão de kernel em um reboot de rollback. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Seu erro: trocou segurança (SHR-2) por 20 TB | Cinco anos achando bom negócio | 2026 | Lição |
| Erro da Synology: não notificou um mês de erros de mídia | Logs mostraram | 2026 | Relato dele |
| "Se o cavalo me derruba, eu sacrifico o cavalo": não comprou outra Synology | Também a política de discos certificados (2025) | 2026 | Opinião |
| QNAP com QuTS hero (ZFS) é tão fácil quanto DSM | Experiência | 2026 | Opinião |
| HD está caro no mundo todo por causa da IA | WD/Seagate esgotadas | 2026 | Contexto de mercado |
| Agentes de IA executaram a recuperação; ele decidiu | Dois agentes coordenados por mensagem | 2026 | Relato |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Synology DS1821+ (SHR/SHR-2, DSM) | NAS | Agora como réplica em SHR-2 | SHR-1 com discos grandes | — | Atual |
| QNAP TS-873A + QuTS hero (ZFS RAIDZ2) | NAS principal | Pool grande com integridade | ARM com pouca RAM | — | Atual |
| ZFS / OpenZFS | RAID + volume + FS com checksum e snapshots | Armazenamento sério | Hardware fraco; dedup sem RAM | Linux/FreeBSD/NAS | Atual |
| rsync / rsyncd | Migração e verificação (dry-run) | Sempre | `--delete` em migração | Unix | Atual |
| HBS 3 (QNAP) | Backup/sincronização | — | Sem verificação independente | QNAP | Ele abandonou |
| restic | Backup diário | Home/servidor | — | Todos | Atual |
| AWS Glacier | Off-site do crítico | Desastre | Acervo inteiro | Nuvem | Atual |
| openSUSE MicroOS | SO transacional do servidor | Homelab | — | Linux | Atual |
| SMART, iostat (utilização/latência) | Saúde e desempenho | Antes de trocas | Confiar só no SMART | Linux/NAS | Atual |
| Seagate IronWolf / IronWolf Pro, Toshiba MG11 | Discos NAS/enterprise | 24/7 | Disco consumidor sem TLER em RAID | — | Atual |

## Receitas e comandos
```bash
rsync -a --numeric-ids -W --partial --timeout=600 origem/ rsync://nas-novo/modulo/   # sem --delete
rsync -a --numeric-ids -n -i origem/ destino/      # dry-run de verificação, SEM os excludes da cópia [C: -n -i lista diferenças]
ls /proc/*/cmdline                                 # em busybox, não confie no ps truncado
touch /mnt/nas/teste && ls -ln /mnt/nas/teste       # testar escrita NFS de cada cliente
```

## Como o Akita decidiria (heurísticas)
- Se o PM vai guardar muitos dados, RAID-6/RAIDZ2 + snapshots + backup off-site do crítico + segundo destino local. [A]
- Se o array degradar, ele pararia tudo, copiaria para fora e só depois repararia. [A]
- Se uma ferramenta de backup diz "sucesso", ele verificaria contra um inventário independente. [A]
- Se uma cópia está lenta, ele mediria (por disco, por tipo de arquivo) antes de mudar o paralelismo. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** todas as lições; são práticas de operação de armazenamento consolidadas.
- **Concordo em parte:** abandonar a marca pelo incidente é decisão emocional assumida; o mais importante (monitorar SMART por conta própria) vale para qualquer marca. [C]
- **Discordo / alternativa:** nada. Para um PM com poucos TB, o equivalente barato é: dois discos (ou NAS pequeno) + backup em nuvem de tudo, que nessa escala cabe. [C]

## Correções
| No original | Correto |
|---|---|
| "reinicie" (no relato do homelab) | reiniciei |
| Akitando #99 (2021) descrevia RAID-5 com "cold spare de 5 discos" | Este post mostra o funcionamento real (paridade distribuída; SHR fatiado) [D] |

## Termos explicados para o PM
- **Paridade simples/dupla:** quantos discos podem morrer sem perder dados (1 ou 2).
- **Reconstrução (rebuild):** recriar o disco novo lendo todos os outros.
- **ZFS RAIDZ2:** equivalente ao RAID-6 no ZFS, com checagem de integridade de cada bloco.
- **Thin/thick provisioning:** reservar espaço sob demanda / reservar tudo de uma vez.
- **Jumbo frame:** pacotes de rede maiores, menos trabalho de CPU; todos os equipamentos precisam concordar.
- **Off-site:** cópia guardada fora de casa.

## Ligações
- [Akitando #99] Quebrei 3 HDs: Entendendo Armazenamento (2021)
- Usuários Linux: sempre escolham BTRFS (2026)
- Backup de Gmail pra Maildir (2026)
- Meu "Netflix Pessoal" com Docker Compose (2024)
