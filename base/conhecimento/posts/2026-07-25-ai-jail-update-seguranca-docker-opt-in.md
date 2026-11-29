# AI-Jail: update de segurança, Docker vira opt-in

- **Fonte:** https://akitaonrails.com/2026/07/25/ai-jail-update-seguranca-docker-opt-in/
- **Data:** 25/07/2026 · **Tipo:** post (segurança)
- **Situação em 2026:** Atemporal · "acesso ao docker.sock = root no host" é um clássico que não muda; o detalhe da versão do ai-jail é de jul/2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Montar o socket do Docker numa sandbox dá root no host a qualquer agente e anula todas as outras camadas; por isso o ai-jail 1.16 desligou o passthrough por padrão. Regra: se você não daria sudo cego ao agente, não dê acesso ao Docker.

## Quando a LLM deve consultar este cartão
- Configurar Docker/containers num projeto com agentes, CI ou ferramentas de terceiros.
- Agente precisa de `docker compose` (banco de teste) dentro de uma sandbox.
- Revisar docker-compose, manifests de CI ou configs que montam `/var/run/docker.sock`.
- Escolher entre Docker e Podman.

## Regras práticas
1. Trate o grupo `docker` como sudo sem senha; antes de pôr alguém ou algo nele, pergunte se daria sudo irrestrito. [A]
2. Nunca monte `/var/run/docker.sock` em ambiente não confiável (agente de IA, CI que roda PR de estranho, container de terceiro). Faça `grep -r docker.sock` nos compose, CI e configs. [A]
3. Se precisar expor para algo semiconfiável, use socket proxy com allowlist (wollomatic/socket-proxy, Tecnativa docker-socket-proxy), read-only por padrão. [A]
4. Prefira rootless: Podman rootless no Linux; depois o rootless mode do Docker; sem isso, ligue `userns-remap`. [A]
5. Em CI, construa imagens sem daemon privilegiado (Kaniko, Buildah). [A]
6. No ai-jail, deixe Docker desligado e ligue (`--docker` ou `no_docker = false`) só onde confia no workload como num sudo. [A]
7. Camada de segurança que você não audita vira decoração: uma porta dos fundos por conveniência anula bwrap, Landlock, seccomp e rlimits. [A]
8. Default inseguro já é vulnerabilidade, mesmo documentado como "perigoso". Inverta para seguro e avise na largada quando o usuário liga. [A]
9. Ao receber um bom report de vulnerabilidade, corrija rápido, publique notas e agradeça; mudança de comportamento por segurança é aceitável se configs antigas continuam funcionando. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| docker.sock = root | dockerd roda como root e monta qualquer diretório (`docker run -v /:/host`) | conhecido há mais de uma década | Sim |
| Isso é arquitetura, não bug | authz plugins, userns-remap e rootless existem mas vêm desligados | — | Sim |
| Podman tem a arquitetura certa | sem daemon, rootless; Quadlets são o jeito mais limpo de container como serviço | ele usa e recomenda | Sim |
| Mas Podman tropeça | socket compatível não é 100% (Testcontainers), compose de 2ª classe, rede rootless limitada, Podman Desktop atrás do Docker Desktop | — | Sim, conferir evolução |
| O mundo fica no Docker por inércia | todo tutorial assume o daemon root | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ai-jail 1.16 | Sandbox de agentes | Sempre com YOLO | — | Linux (bwrap, Landlock, seccomp), macOS | Atual |
| Docker | Containers | Padrão de mercado | Socket em ambiente não confiável | Linux/macOS/Windows | Atual |
| Podman (+ Quadlets) | Containers sem daemon, rootless | Linux, serviços systemd | Compose complexo, ferramentas exigentes | Linux | Atual |
| socket-proxy (wollomatic, Tecnativa) | Filtrar a API do Docker | Expor a semiconfiáveis | — | — | Atual |
| Kaniko, Buildah | Build de imagem sem daemon | CI | — | — | Atual |
| userns-remap, Docker rootless | Reduzir privilégio | Quando não dá Podman | — | Linux | Atual |

## Receitas e comandos
```bash
yay -Syu ai-jail-bin                       # Arch
brew update && brew upgrade ai-jail        # Homebrew
cargo install ai-jail --force
```
```toml
# .ai-jail do projeto, só se confiar no workload
no_docker = false
```
Demonstração da falha (não rode em máquina de terceiros): `docker run --rm -v /:/host alpine sh -c 'head -3 /host/etc/shadow'`. [A]

## Como o Akita decidiria (heurísticas)
- Se o agente precisar subir um banco de testes com Docker, ele só ligaria o Docker na jaula em projeto confiável; alternativa, Podman rootless. [A/D]
- Se um compose/CI montar o docker.sock, ele trata como dar root e remove ou põe proxy. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** totalmente.
- **Concordo em parte:** para o PM iniciante no Windows/macOS com Docker Desktop, o daemon roda numa VM; o risco é para a VM e o que estiver montado nela, não o host inteiro do mesmo jeito; ainda assim, a regra vale. [C]
- **Discordo / alternativa:** nada.

## Termos explicados para o PM
- **Socket do Docker:** "porta" local por onde se dão ordens ao Docker, que tem poder total.
- **Root:** administrador com poder total na máquina.
- **Rootless:** rodar sem precisar de administrador.
- **Daemon:** programa que roda em segundo plano atendendo pedidos.
- **Opt-in:** desligado até você ligar.
- **Namespaces/cgroups:** recursos do Linux que isolam e limitam processos (base dos containers).

## Ligações
- Akitando #139 Entendendo como containers funcionam: https://akitaonrails.com/2023/03/02/akitando-139-entendendo-como-containers-funcionam/
- AI Agents: garantindo a proteção do seu sistema: https://akitaonrails.com/2026/01/10/ai-agents-garantindo-a-protecao-do-seu-sistema/
- Cartão 2026-07-11 (precauções contra agentes).
