# Migrando meu Home Server com Claude Code | openSUSE MicroOS

- **Fonte:** https://akitaonrails.com/2026/03/31/migrando-meu-home-server-com-claude-code/
- **Data:** 31/03/2026 · **Tipo:** tutorial (infra caseira com agente)
- **Situação em 2026:** Atual · receita recente de MicroOS + Docker + SELinux + backups; flags de ROCm para gfx1151 podem mudar com versões novas do ROCm (conferir).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Ele migrou 49 containers de um Ubuntu remendado para openSUSE MicroOS (sistema imutável) com Claude Code, padronizou tudo em `/var/opt/docker/<stack>`, montou backups em duas camadas e documentou as armadilhas, avisando que o agente só funcionou porque ele revisou cada passo.

## Quando a LLM deve consultar este cartão
- Escolher sistema operacional para servidor de containers.
- Usar um agente para administrar servidor ou migrar infraestrutura.
- Docker com SELinux, NFS, named volumes, macvlan.
- Planejar backup de servidor pequeno.
- Rodar LLM local em GPU AMD (ROCm).

## Regras práticas
1. Usar agente em servidor só com revisão humana: leia inteiro cada compose gerado antes de aplicar, confirme manualmente todo comando destrutivo e tenha backup testado antes de começar. Em produção real, nunca sem revisão rigorosa. [A]
2. Na primeira mensagem ao agente, passe as restrições conhecidas do ambiente (SELinux enforcing, quais caminhos são NFS, GPU sem suporte oficial, serviços que não leem variáveis de ambiente). Isso teria evitado ~80% dos problemas. [A]
3. Diga ao agente para olhar o arquivo original antes de reescrever e mudar só IPs, caminhos e nomes, sem inventar layout "melhor"; programas como o Plex guardam caminhos absolutos no banco. [A]
4. Para servidor, prefira sistema imutável (MicroOS, Fedora CoreOS): atualização atômica e rollback instantâneo. Ubuntu `do-release-upgrade` é arriscado; Arch é para desktop. MicroOS se a operação é interativa via SSH; CoreOS se é provisionamento automático. [A]
5. Com SELinux + Docker: nunca `:Z` em volumes (quebra SQLite/WAL, é ignorado em NFS); use `security_opt: label:disable` por container. [A]
6. Named volumes do Docker não entram em backup de arquivos: faça backup explícito com um container `alpine` + `tar`. [A]
7. Backups em duas camadas: snapshots locais (snapper/btrfs, 7 diários + 1 semanal) e backup incremental fora da máquina (restic para o NAS, 7 diários + 4 semanais), com `pg_dump` antes. Não faça backup do que é rebaixável (imagens, modelos, blockchain). [A]
8. Padronize: um diretório por stack com seu `docker-compose.yml`; um post/README que sirva de documentação de reconstrução. [A]
9. Ajustes de desempenho: btrfs `compress=zstd:1`, zram swap, `chattr +C` (sem copy-on-write) em diretórios de banco, CPU em modo performance, Docker `KillMode=control-group` para não travar o desligamento. [A]
10. Acesso externo via Cloudflare Tunnel, sem abrir portas no roteador. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Sistema imutável é o certo para servidor | Atualização atômica, rollback | mar/2026 | Sim |
| SELinux enforcing é a configuração certa, mesmo causando 90% dos problemas | Segurança | — | Sim |
| Agente é bom para primeira versão e diagnóstico; arquitetura e segurança são suas | Ele inventa layouts e não conhece armadilhas | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| openSUSE MicroOS | SO imutável para containers | Home server, uso via SSH | Quem não quer lidar com SELinux | Linux | Atual |
| Fedora CoreOS | SO imutável provisionado (Ignition) | Frota automatizada | Uso interativo | Linux | Atual |
| transactional-update, snapper, btrfs | Mudanças atômicas e snapshots | MicroOS | — | Linux | Atual |
| Docker + docker-compose standalone | Containers | — | — | Linux | Atual |
| restic | Backup incremental deduplicado | Backup off-machine | — | Todos | Atual |
| Ollama (imagem rocm) | LLM local em AMD | GPU AMD | — | Linux | Atual |
| Cloudflare Tunnel | Acesso externo sem abrir portas | Home server | — | — | Atual |
| Gitea | Git + registry privado | Home server | — | — | Atual |
| Grafana/Prometheus/cAdvisor | Monitoramento | — | — | — | Atual |
| Plex, *arr, Immich, Vaultwarden, Syncthing | Serviços caseiros | — | — | — | Atual |

## Receitas e comandos
- NFS Synology: `192.168.0.21:/volume1/TERACHAD /var/mnt/terachad nfs4 nfsvers=4.1,rsize=262144,wsize=262144,hard,_netdev 0 0` (4.2 não funcionou; montar em `/var/mnt`, pois `/mnt` é imutável). [A]
- ROCm em gfx1151: UMA 96 GB na BIOS + `amdttm.pages_limit=25165824 amdttm.page_pool_size=25165824` em `/etc/kernel/cmdline` + `sdbootutil update-all-entries` fora do transactional shell + `HSA_OVERRIDE_GFX_VERSION=11.5.1` nos containers. [A]
- `daemon.json`: `log-driver local` com rotação, `selinux-enabled`, `live-restore`, `userland-proxy: false`. [A]
- Ollama: `OLLAMA_FLASH_ATTENTION=1`, `OLLAMA_KV_CACHE_TYPE=q8_0`. [A]
- Backup de named volume: `docker run --rm -v grafana_data:/data:ro -v /tmp:/backup alpine tar czf /backup/grafana_data.tar.gz -C /data .` [A]
- Rollback de stack: `docker compose -p media down; snapper -c var undochange 7..0 /var/opt/docker/media; docker compose -p media up -d`. [A]
- Plex em macvlan precisa também de `default: {}` nas networks. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para o agente "arrumar o servidor", ele exigiria backup antes, restrições do ambiente na primeira mensagem e revisão de cada arquivo. [A]
- Se o PM perguntar qual Linux para um servidor caseiro de containers, MicroOS. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a postura de revisão e o briefing inicial ao agente; backups em duas camadas.
- **Concordo em parte:** `label:disable` em todo container. É prático, mas desliga uma proteção; para serviços expostos à internet, vale aprender `:z` minúsculo ou políticas específicas. [C]
- **Discordo / alternativa:** `insecure-registries` em HTTP é aceitável só em rede caseira isolada. [C]

## Termos explicados para o PM
- **Sistema imutável:** o "núcleo" do sistema não muda enquanto roda; atualizações viram uma nova versão inteira, e dá para voltar à anterior.
- **SELinux:** camada de segurança que restringe o que cada programa pode acessar.
- **NFS:** pasta de outro computador (NAS) montada pela rede.
- **Named volume:** pasta gerenciada pelo Docker, escondida do sistema de arquivos normal.
- **Snapshot:** "foto" do disco num momento, para voltar depois.

## Ligações
- Review Minisforum MS-S1 Max: https://akitaonrails.com/2026/03/31/review-minisforum-ms-s1-max-amd-ai-max-395/
- Meu "Netflix Pessoal" com Docker Compose: https://akitaonrails.com/2024/04/03/meu-netflix-pessoal-com-docker-compose/
- Bitcoin no Home Server: https://akitaonrails.com/2026/04/01/bitcoin-no-home-server-soberania-e-privacidade-com-coldcard-sparrow-e-fulcrum/
