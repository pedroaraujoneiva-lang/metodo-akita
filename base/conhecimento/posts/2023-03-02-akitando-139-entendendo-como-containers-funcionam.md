# [Akitando #139] Entendendo Como Containers Funcionam

- **Fonte:** https://akitaonrails.com/2023/03/02/akitando-139-entendendo-como-containers-funcionam/
- **Data:** 02/03/2023 · **Tipo:** transcrição Akitando #139
- **Situação em 2026:** Atemporal · cgroups, namespaces, capabilities, imagens em camadas, Docker × Podman, Compose × Kubernetes/Terraform e Flatpak continuam exatamente assim; alguns detalhes de arquitetura (containerd × runc, Snap × OSTree) estão imprecisos (ver Correções).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Container não é máquina virtual: é um processo comum do mesmo kernel, limitado por cgroups (recursos), enganado por namespaces (o que enxerga) e restrito por capabilities; VM roda outro kernel. Use Docker Compose para o ambiente de dev, Kubernetes/Terraform para infraestrutura de produção grande, e Flatpak para apps de desktop.

## Quando a LLM deve consultar este cartão
- Explicar ao PM a diferença entre VM e container, e por que Docker é mais pesado no Mac/Windows.
- Escrever Dockerfile e docker-compose.yml de um projeto.
- Decidir entre Docker e Podman, Compose e Kubernetes, ou usar Terraform.
- Revisar segurança de containers (volumes montados, root, capabilities).
- Limitar CPU/memória de um processo no Linux.
- Instalar app gráfico "isolado" (Flatpak × Docker).

## Regras práticas
1. VM = outro kernel (até outra arquitetura) sobre um hypervisor; container = mesmo kernel, mesma arquitetura, só um processo isolado. No Windows/macOS, containers Linux rodam dentro de uma VM Linux escondida, então sempre gastam mais RAM e CPU que no Linux nativo. [A]
2. Use cgroups (via systemd slices: `CPUQuota`, limites de memória) para impedir que um processo guloso derrube a máquina (ex.: Matlab, builds). [A]
3. Nunca monte diretórios amplos do host no container (`-v /:/mnt`): com o daemon rodando como root, isso dá controle total da máquina. Monte só o necessário. [A]
4. Prefira Podman (sem daemon, modo rootless) quando segurança importa; os comandos e o Dockerfile são os mesmos (use nomes completos de imagem, ex.: `docker.io/debian`). [A]
5. No Dockerfile, junte comandos relacionados num único `RUN` (`apt update && apt install ... && rm -rf ...`): cada instrução gera uma camada e arquivos apagados numa camada posterior continuam ocupando espaço. [A]
6. Ordene o Dockerfile do que muda menos para o que muda mais (copie `package*.json` e rode `npm install` antes de copiar o código), para aproveitar o cache de camadas. [A + D]
7. Use `.dockerignore` (ex.: `node_modules`, logs) para não copiar lixo do ambiente local. [A]
8. Em produção use versões estáveis e fixas (`node:lts`, `postgres:16`), não `latest`; dev e produção com as mesmas versões. [A]
9. Todo projeto deve ter `docker-compose.yml` versionado e atualizado, para que um novo dev rode `git clone` + `docker compose up` e tenha app, banco e Redis no ar. [A]
10. Compose é para máquina de desenvolvimento e, no máximo, servidores pequenos; não escala (instâncias declaradas à mão). Para infraestrutura elástica em nuvem: Terraform para criar a infra (rede, VMs, banco gerenciado) e Kubernetes para gerir os containers. [A]
11. Nunca configure infra de nuvem clicando na interface web; declare em código (Terraform: `init`, `plan`, `apply`). [A]
12. Para atualizar frotas de servidores, prefira imagens atômicas (OSTree) a `apt upgrade` e rezar. [A]
13. Não use Docker para instalar app de desktop (GIMP, LibreOffice); use Flatpak, feito para apps gráficos com acesso controlado a arquivos, USB e D-Bus. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Muitos de nós preferimos Podman a Docker" | Sem daemon root, rootless | 2023 | Sim; Docker também tem modo rootless hoje [C] |
| O valor do Docker hoje é o ecossistema de imagens (Docker Hub) | Executar containers é do kernel/runc | 2023 | Sim |
| Docker em Windows/Mac é sempre pior | VM obrigatória | 2023 | Sim |
| Kubernetes + Terraform para AWS; Compose para dev | Propósitos diferentes | 2023 | Sim, mas para projeto pequeno K8s é exagero [C] |
| Docker Machine ninguém usa mais | — | 2023 | Sim (descontinuado) |
| Flatpak é o jeito certo de apps de desktop isolados | OSTree + bubblewrap + seccomp | 2023 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| cgroups v2 / systemd slices (`systemd-run --slice`) | Limitar CPU/memória | Processos gulosos | — | Linux | Atual |
| namespaces (`unshare`, `nsenter`) | Isolar PIDs, rede, mounts, hostname, usuários | Entender/depurar containers | — | Linux | Atual |
| capabilities (`capsh`, `setcap`, `man capabilities`) | Permissões granulares do root | Reduzir privilégios | — | Linux | Atual |
| runc / OCI | Runtime padrão de containers | Base de todos | — | Linux | Atual (crun é alternativa) [C] |
| Docker (+ containerd) | Construir/rodar imagens, Docker Hub | Padrão de mercado | `-v /` e containers privilegiados | Linux nativo; Mac/Win via VM | Atual |
| Podman / podman-compose | Docker sem daemon, rootless | Segurança, servidores | — | Linux (Mac/Win via VM) | Atual |
| Docker Compose | Orquestrar serviços de dev | Todo projeto | Produção elástica | Todos | Atual (chave `version:` é obsoleta [C]) |
| NGINX como load balancer | Proxy reverso entre instâncias | Demonstração e produção | — | Container | Atual |
| Kubernetes | Orquestração em escala | Muitas instâncias, nuvem | Projeto pequeno [C] | Nuvem | Atual |
| Terraform | Infra como código | Criar recursos na nuvem | Clicar no console | Todos | Atual (licença BSL desde 2023; fork aberto OpenTofu [C]) |
| AWS (EC2, RDS, ElastiCache, ELB, VPC) | Infra | — | — | Nuvem | Atual |
| OSTree | "Git" de sistema de arquivos, imagens atômicas | Frotas, desktops imutáveis | — | Linux | Atual (Fedora Silverblue/CoreOS) [C] |
| seccomp, AppArmor, SELinux, bubblewrap | Restrições de segurança | Endurecer apps/containers | — | Linux | Atual |
| Flatpak / Snap | Apps de desktop em containers | Spotify, Discord, Zoom | — | Linux | Atual |

## Receitas e comandos
```bash
# Limitar CPU de um processo a 30%
sudo tee /etc/systemd/system/akita.slice <<'EOF'
[Slice]
CPUQuota=30%
EOF
systemd-run --slice=akita.slice --uid=$USER --shell
# Namespaces na mão
sudo unshare --fork --pid --mount-proc /bin/bash      # ps aux só vê o próprio bash
sudo unshare -p -f --mount-proc=/tmp/rootfs/proc chroot /tmp/rootfs /bin/bash
# Imagem = tarball de camadas
docker run hello-world && docker container ls --all
docker export <container> > rootfs.tar
```
```dockerfile
FROM docker.io/node:lts
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
EXPOSE 3000
CMD ["npm", "start"]
```
```yaml
services:
  app:
    build: .
    ports: ["3000:3000"]
    environment: [DATABASE_HOST=db, REDIS_HOST=redis]
    depends_on: [db, redis]
  db:
    image: docker.io/postgres:16      # fixe a versão
  redis:
    image: docker.io/redis:7
```

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "VM ou container?", ele diria: container para isolar apps Linux no mesmo kernel; VM para outro SO/kernel ou isolamento forte. [A]
- Se o PM for montar o ambiente do projeto, ele exigiria Dockerfile + docker-compose.yml versionados. [A]
- Se o PM falar em Kubernetes para um app pequeno, ele diria que Compose/servidor simples basta e Kubernetes é para infra elástica. [D]
- Se vir `-v /:/...` ou container rodando como root sem necessidade, ele barraria. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a explicação é das melhores para leigos; as regras de Dockerfile e Compose são padrão de mercado.
- **Concordo em parte:** "Kubernetes + Terraform para configurar uma AWS". Para startup pequena, PaaS ou VPS com deploy por containers (ver cartão do Heroku) costuma ser mais barato e simples. [C]
- **Discordo / alternativa:** a oposição "Docker usa containerd; Podman/Kubernetes usam runc" está errada (ver Correções). A diferença real é daemon root × sem daemon.

## Correções
| No original | Correto |
|---|---|
| "Docker na verdade usa containerd em vez de runc" | O Docker usa containerd, que por sua vez chama o runc para criar os containers; Kubernetes normalmente usa containerd ou CRI-O (que usam runc/crun); o Podman usa crun ou runc. A diferença com o Podman é o daemon [C] |
| "runC pode rodar rootless; containerd precisa de daemon root" | Ambos podem rodar rootless hoje; o ponto de segurança é o daemon `dockerd` como root por padrão [C] |
| Snap usa imagens OSTree | Flatpak usa OSTree; Snap usa imagens squashfs [C] |
| 05:12 — htop mostraria 400% | Errata dele: no htop cada barra vai até 100% por CPU; 400% aparece em ferramentas que somam (ex.: `top`) |
| `cat /proc/PID/group` | `/proc/PID/cgroup` |
| `docker-compose.yml` com `version: "3"` | A chave `version` é ignorada/obsoleta no Compose v2 [C] |
| "Namespace UTS faz cada serviço ter hostname" (para DNS entre serviços) | O nome `db` resolve por causa do DNS interno da rede do Compose; o UTS só isola o hostname do container [C] |
| "Leste dos EUA, tipo Nova Iorque" (us-east-1) | us-east-1 fica na Virgínia do Norte [C] |

## Termos explicados para o PM
- **Container:** programa rodando no mesmo Linux, mas "de olhos vendados", achando que está sozinho numa máquina.
- **Máquina virtual:** um computador inteiro simulado, com seu próprio sistema operacional.
- **cgroup:** limite de quanto CPU/memória um grupo de programas pode usar.
- **Namespace:** o "faz de conta" que esconde o resto do sistema do programa.
- **Imagem:** pacote em camadas com tudo que o programa precisa; parecido com commits do Git.
- **Docker Compose:** arquivo que sobe vários containers juntos (app + banco + cache).
- **Kubernetes / Terraform:** gerenciar muitos containers em produção / criar a infraestrutura na nuvem por código.
- **Flatpak:** "loja" de apps de desktop que roda cada um num container.

## Ligações
- [Akitando #112] Subindo Aplicações Web em Produção | Heroku (2022)
- [Akitando #129] Apanhando do Gentoo (chroot) (2022)
- Meu "Netflix Pessoal" com Docker Compose (2024)
- NVIDIA e Wayland - PCI Passthrough em VMs (2025)
