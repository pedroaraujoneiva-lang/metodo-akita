# Configurando meu NAS Synology com NFS no Linux

- **Fonte:** https://akitaonrails.com/2025/04/17/configurando-meu-nas-synology-com-nfs-no-linux/
- **Data:** 17/04/2025 · **Tipo:** tutorial
- **Situação em 2026:** Atual · receita recente e válida para DSM 7 e Linux com autofs; mexer em `/etc/passwd` e `/etc/exports` do Synology pode ser desfeito por atualizações.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para usar pastas de rede no Linux com Git e permissões de verdade, troque SMB por NFS e alinhe os números de UID/GID entre o cliente e o NAS; e só faça mudanças em massa quando houver snapshots e backup 3-2-1 para voltar atrás.

## Quando a LLM deve consultar este cartão
- Montar pasta de rede (NAS) no Linux, especialmente para guardar código com Git.
- Erros "dubious ownership" do Git ou permissões/`+x` que se perdem em pasta compartilhada.
- Escolher entre SMB e NFS.
- Planejar backup pessoal ou de pequena empresa (3-2-1, nuvem + local).
- Usar snapshots (Btrfs, Timeshift) para proteger contra update quebrado ou `rm` errado.
- Rodar comandos longos por SSH sem perder quando desconecta.

## Regras práticas
1. Para clientes Linux acessando servidor Linux, use NFS; SMB não guarda dono nem permissões (chmod/+x) e bagunça o Git. SMB fica para clientes Windows. [A]
2. No NFS, o que vale é o número (UID/GID), não o nome do usuário; alinhe os números no cliente e no servidor (ex.: 1000:1000). [A]
3. Siga o backup 3-2-1: 3 cópias, 2 mídias, 1 fora de casa; backup na nuvem sempre criptografado. [A]
4. Não confie em nenhum serviço de nuvem como única cópia; sincronize o que está na nuvem para o NAS local. [A]
5. Use sistema de arquivos com snapshots (Btrfs) no NAS e no PC; no desktop Linux, Timeshift; no Arch/Manjaro, snapshot automático antes do `pacman`. Se um update quebrar, escolha o snapshot no GRUB. [A]
6. Tenha redundância também em segurança: antivírus/Defender + Malwarebytes, mesmo sendo usuário experiente. [A]
7. Deixe SSH do NAS desligado quando não precisa; ao ligar, troque a porta padrão (costume dele). [A]
8. Comandos que levam horas por SSH: rode com `nohup ... &` e redirecione a saída para log. [A]
9. Ao corrigir permissões em massa, trate diretórios e arquivos separadamente (diretórios precisam de `x`), não deixe arquivos comuns executáveis e pule pastas de controle como `#snapshot`. [A]
10. Arquivos de sistema editados à mão no NAS podem ser revertidos por updates ou pela interface; documente e confira depois de atualizar. [A]
11. Faça mudanças arriscadas só quando houver como reverter (RAID, snapshot, backup): é isso que dá "paz de espírito". [A]
12. Use autofs para montar compartilhamentos sob demanda. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Synology (Btrfs) em vez de TrueNAS/Unraid | Linux competente, Btrfs mais fácil que ZFS | 2025 | Sim, para quem não quer administrar (ver cartão #126) |
| Plex em vez de Jellyfin/Emby | Apps de TV/celular e player melhores | 2025 | Opinião dele; mantém a de 2022 |
| Não usar só nuvem | Lenta (1 Gbps), sem garantias, pode bloquear/apagar; "o que é meu fica comigo" | 2025 | Sim, como filosofia; custa mais |
| Windows no PC de games/media, Ubuntu LTS headless no servidor, Manjaro no desktop | Comodidade em cada papel | 2025 | — |
| Ninguém em sã consciência monta NAS com Windows Server | — | 2025 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Synology DS1821+ / DSM | NAS | Casa, pequeno escritório | — | Linux (Btrfs) | Atual |
| Btrfs + snapshots | Proteção contra erro e update | NAS e desktop | — | Linux | Atual |
| Timeshift | Snapshots no desktop | Linux com Btrfs | — | Linux | Atual |
| NFS v4 | Compartilhar pastas entre Linux | Clientes Linux/macOS | Clientes Windows | Linux | Atual |
| SMB/CIFS | Compartilhar pastas | Clientes Windows | Código com Git em Linux | Todos | Atual |
| autofs | Montagem automática sob demanda | Desktop Linux | — | Linux | Atual |
| Cloud Sync, Glacier Backup (apps Synology) | Copiar nuvem → NAS; NAS → Glacier | Backup | — | DSM | Atual |
| Amazon S3 Glacier | Backup frio barato | Cópia off-site | Acesso frequente | AWS | Atual |
| M-Disc | Mídia óptica durável | Cópia frio | — | — | Precisa conferir disponibilidade [C] |
| Windows Defender, Malwarebytes, antivírus do Synology | Proteção | Sempre | — | Windows/DSM | Atual |
| Plex, Docker | Media server | — | — | Ubuntu LTS | Atual |
| Git (`safe.directory`) | Controle de versão | — | — | — | Atual |

## Receitas e comandos
```sh
id akitaonrails                       # ver UID/GID local (normalmente 1000)
# No Synology (via SSH): editar /etc/passwd e /etc/group do usuário NFS para 1000:1000
nohup chown -R 1000:1000 /volume1/GIGACHAD > /tmp/chown.log 2>&1 &
# Ajustar /etc/exports: anonuid/anongid para 1000
```
`/etc/autofs/auto.nfs`:
```
gigachad  -fstype=nfs4,rw,nosuid,noatime 192.168.0.xx:/volume1/GIGACHAD
```
`/etc/autofs/auto.master`:
```
/mnt  /etc/autofs/auto.nfs --timeout=60 --ghost --browse
```
```sh
sudo systemctl daemon-reexec
sudo systemctl restart autofs
```
Forma segura de corrigir permissões (seguindo o aviso dele, em vez de `chmod -R 0755` em tudo) [C]:
```sh
find /volume1/GIGACHAD -path '*#snapshot*' -prune -o -type d -exec chmod 755 {} +
find /volume1/GIGACHAD -path '*#snapshot*' -prune -o -type f -exec chmod 644 {} +
```

## Como o Akita decidiria (heurísticas)
- Se o PM quiser guardar repositórios de código num NAS acessado por Linux, NFS com UID/GID alinhados. [A]
- Se o PM perguntar se "a nuvem já é backup", ele diria que não: 3-2-1, com cópia local e off-site criptografada. [A]
- Se o PM for atualizar o sistema ou fazer mudança em massa, antes garantir snapshot. [A]
- Se uma tarefa por SSH vai levar horas, `nohup` com log. [A]
- Se aparecer um problema de ferramenta comum (ex.: como usar SSH), ele mandaria consultar a documentação ou um assistente de IA, sem gastar texto explicando. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** NFS para Linux, alinhar UIDs, 3-2-1, snapshots antes de mudanças.
- **Concordo em parte:** o export usa `no_root_squash` e `insecure_locks` para toda a sub-rede /24. Em casa é aceitável; em empresa, prefira `root_squash` e restrinja aos IPs dos clientes, ou NFS com Kerberos (`sec=krb5`).
- **Discordo / alternativa:** editar `/etc/passwd` do Synology à mão. Alternativa menos frágil: mudar o UID do usuário no cliente Linux (a outra opção que ele cita) ou usar mapeamento por `idmapd`/`all_squash` com `anonuid=1000`. Perde-se a uniformidade de "1000 em todo lugar", ganha-se resistência a updates.
- **Complemento:** Btrfs snapshot não é backup se o disco/NAS inteiro falhar; por isso ele mantém Glacier e M-Disc.

## Correções
| No original | Correto |
|---|---|
| Usa `chmod -R 0755` em tudo, logo antes de avisar para separar diretórios e arquivos | Isso torna todos os arquivos executáveis; use `find` separando `-type d` (755) e `-type f` (644), como no exemplo acima |
| Diz que o Synology criou o usuário com UID 1026, mas o `/etc/exports` mostra `anonuid=1025` | Números diferentes no texto; confira o UID real com `id` no NAS |
| "rodar com nohub" | `nohup` (digitação) |
| "Synology DSM tem versão open source" | O DSM é proprietário; a Synology publica só o código GPL que usa. Precisa conferir a que ele se refere [C] |

## Termos explicados para o PM
- **NFS / SMB:** dois "idiomas" para compartilhar pastas na rede; NFS é o nativo do Linux, SMB o do Windows.
- **UID/GID:** número do usuário e do grupo; o Linux decide permissões por esses números.
- **chown / chmod:** mudar o dono / mudar as permissões (ler, escrever, executar).
- **Snapshot:** "foto" do disco num instante, que quase não ocupa espaço e permite voltar atrás.
- **3-2-1:** três cópias, em dois tipos de mídia, uma fora de casa.
- **autofs:** monta a pasta de rede só quando você entra nela.
- **nohup:** deixa um comando rodando mesmo depois de fechar o terminal.

## Ligações
- [Akitando] #126 - Criando uma Rede Segura (VPN e NAS): https://akitaonrails.com/2022/08/29/akitando-126-criando-uma-rede-segura-introducao-a-redes-parte-6-vpn-e-nas/
- [Akitando] #122 - Detecção e Correção de Erros (RAID, scrubbing, M-Disc): https://akitaonrails.com/2022/07/13/akitando-122-detecao-e-correcao-de-erros-introducao-a-redes-parte-2/
- Meu Netflix Pessoal com Docker Compose (2024, citado no post): https://www.akitaonrails.com/2024/04/03/meu-netflix-pessoal-com-docker-compose
- Acessando meu Home Server com Domínio de Verdade (2025): https://akitaonrails.com/2025/09/09/acessando-meu-home-server-com-dominio-de-verdade/
