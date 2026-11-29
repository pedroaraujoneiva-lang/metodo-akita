# Acessando seu NAS usando iSCSI em vez de SMB

- **Fonte:** https://akitaonrails.com/2025/04/24/acessando-seu-nas-usando-iscsi-em-vez-de-smb/
- **Data:** 24/04/2025 · **Tipo:** post (tutorial)
- **Situação em 2026:** Atual · a diferença entre protocolos de arquivo (SMB/NFS) e de bloco (iSCSI) é atemporal; os comandos valem para Linux com open-iscsi e Synology DSM.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Protocolos de arquivo pela rede (SMB, NFS) são ótimos para compartilhar pastas, mas péssimos para cargas com muitas operações pequenas (build de Docker, repositórios Git); para isso use um disco de bloco pela rede (iSCSI), que se comporta como um drive local, ao custo de não poder ser compartilhado.

## Quando a LLM deve consultar este cartão
- Escolher onde guardar dados de Docker, código ou VMs num NAS.
- Builds ou comandos de Git muito lentos em pasta de rede.
- Git mostrando arquivos "modificados" só por permissão numa pasta SMB.
- Explicar ao PM a diferença entre armazenamento de arquivo e de bloco (ex.: EFS × EBS na AWS).

## Regras práticas
1. Nunca trabalhe com repositórios Git em pasta SMB: o SMB não preserva dono e permissões Unix, e o Git acusa mudanças falsas. [A]
2. Linux com NAS Linux: para pastas compartilhadas, use NFS em vez de SMB. [A]
3. Não ponha o diretório do Docker (`/var/lib/docker`) em NFS/SMB: cada operação de arquivo vira uma chamada remota (RPC) e builds ficam ordens de grandeza mais lentos. [A]
4. Para cargas de muitas escritas pequenas, use iSCSI (bloco): um LUN no NAS aparece como disco `/dev/sdX`, formatado em ext4 com permissões normais. No caso dele, comandos de build caíram de centenas de segundos para menos de 1 s. [A]
5. Um disco iSCSI pertence a uma máquina só; para outra máquina, crie outro LUN. Para compartilhar, use NFS/SMB. [A]
6. Meça antes de concluir: `nfsiostat` mostrou ~106 ms por operação e fila de ~102 ms. [A]
7. Não guarde dados importantes em volumes do Docker; monte diretórios reais de fora. Imagens se recriam a partir dos Dockerfiles. [A]
8. Em rede doméstica controlada, CHAP é opcional; em empresa, ative autenticação. [A]
9. Para montar no boot, use `/dev/disk/by-path/...` no fstab com `_netdev,nofail,x-systemd.automount` e `node.startup = automatic`. [A]
10. Para formatar mais rápido um disco grande pela rede, use inicialização "lazy" do ext4. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| SMB é "velho e cansado" para Linux | Não entende chown/chmod/execução | 2025 | Em parte: SMB3 com extensões POSIX melhorou, mas NFS segue mais natural no Linux [C] |
| SCSI sempre foi superior ao IDE/ATA | Fila assíncrona, reordenação, até 16 dispositivos, recursos "enterprise" | história | Sim (hoje NVMe supera ambos em discos locais [C]) |
| iSCSI é como o EBS da AWS | Ambos são armazenamento de bloco | 2025 | Sim, como analogia |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| SMB/Samba | Pastas compartilhadas | Windows, arquivos comuns | Git, Docker, código no Linux | Todos | Atual |
| NFS | Pastas compartilhadas Unix | Vídeos, downloads entre Linux | Docker/data-root, builds | Linux/macOS | Atual |
| iSCSI (open-iscsi, iscsiadm) | Disco de bloco pela rede | Docker, VMs, bancos de uma máquina | Compartilhar entre máquinas | Linux, Windows | Atual |
| Synology SAN Manager | Criar LUN iSCSI | NAS Synology | — | DSM | Atual |
| `nfsiostat` | Medir latência NFS | Diagnóstico | — | Linux | Atual |
| autofs, fstab, systemd automount | Montagens automáticas | — | — | Linux | Atual |

## Receitas e comandos
```sh
yay -S open-iscsi && sudo systemctl enable --now iscsi
sudo iscsiadm -m discovery -t sendtargets -p 192.168.0.xx
sudo iscsiadm -m node --login
sudo iscsiadm -m node -T <IQN> -o update -n node.startup -v automatic
sudo mkfs.ext4 -v -E lazy_itable_init=1,lazy_journal_init=1 /dev/sdX
# /etc/fstab
/dev/disk/by-path/ip-...-lun-1 /media/docker ext4 _netdev,nofail,x-systemd.automount,x-systemd.requires=iscsid.service,noatime,commit=60 0 2
# /etc/docker/daemon.json
{ "data-root": "/media/docker/docker" }
```

## Como o Akita decidiria (heurísticas)
- Se o PM quiser guardar o projeto numa pasta de rede, ele recusaria SMB para Git e sugeriria disco local ou NFS (com backup no NAS). [A/D]
- Se o build ficar lento num armazenamento remoto, ele mediria a latência por operação e trocaria para bloco. [A]
- Se dois computadores precisarem do mesmo dado, ele usaria NFS/SMB, nunca o mesmo LUN iSCSI. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** arquivo × bloco é uma distinção essencial; medir antes de mudar.
- **Concordo em parte:** para o PM, guardar Docker no NAS só faz sentido se o disco local for pequeno; trocar o SSD local costuma ser mais simples.
- **Discordo / alternativa:** nada de fundo. Em nuvem, a mesma lição: use EBS/disco de bloco para bancos e builds, e EFS/NFS só para compartilhamento.

## Correções
| No original | Correto |
|---|---|
| "apagar o `/usr/lib/docker`" | `/var/lib/docker` |
| Faz `mv` + link simbólico e também muda `data-root` | São duas formas alternativas; use só o `data-root` (o `mv` cria `/mnt/nfs/docker/docker`) |
| Bloco de comando vazio antes do `iscsiadm discovery` | Sobra de edição; ignorar |

## Termos explicados para o PM
- **NAS:** computador de armazenamento na rede de casa ou do escritório.
- **Protocolo de arquivo (SMB/NFS):** a rede entrega arquivos e pastas prontos; bom para compartilhar.
- **Protocolo de bloco (iSCSI):** a rede entrega um "disco cru"; o seu computador formata e usa como se fosse dele.
- **LUN:** cada disco virtual oferecido pelo servidor iSCSI.
- **RPC:** chamada remota; cada uma custa um tempo de ida e volta pela rede.
- **Latência:** tempo de espera de cada operação.

## Ligações
- [Akitando] #146 - Protegendo e Recuperando Dados Perdidos (NAS, snapshots, Docker): https://akitaonrails.com/2023/10/19/akitando-146-protegendo-e-recuperando-dados-perdidos-git-backup-btrfs/
- [Akitando] #137 - GPU Passthrough (VMs com disco no NAS): https://akitaonrails.com/2023/02/01/akitando-137-games-em-maquina-virtual-com-gpu-passthrough-entendendo-qemu-kvm-libvirt/
