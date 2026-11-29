# Instalando Grafana no meu Home Server

- **Fonte:** https://akitaonrails.com/2025/09/10/instalando-grafana-no-meu-home-server/
- **Data:** 10/09/2025 · **Tipo:** tutorial curto
- **Situação em 2026:** Atual · stack padrão de monitoramento (node-exporter + cAdvisor + Prometheus + Grafana) em Docker Compose.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para monitorar um servidor sem ficar entrando por SSH, suba em Docker Compose o node-exporter (métricas da máquina), cAdvisor (por container), Prometheus (coleta) e Grafana (dashboards), importe dashboards prontos pelo ID e troque a senha padrão.

## Quando a LLM deve consultar este cartão
- O PM quer ver CPU/memória/disco de um servidor ou de containers num painel.
- Montar observabilidade básica de um projeto pequeno.
- Revisar segurança de portas expostas em Docker.

## Regras práticas
1. Monitoramento básico = node-exporter + cAdvisor + Prometheus + Grafana numa rede Docker própria; fácil e leve. [A]
2. Não monte dashboards do zero: importe por ID do grafana.com (1860 Node Exporter Full; 13484 Docker/cAdvisor; 3662 Prometheus 2.0 overview). [A]
3. Troque a senha de admin no primeiro acesso e desligue cadastro aberto (`GF_USERS_ALLOW_SIGN_UP=false`). [A]
4. Serviços internos (cAdvisor, Prometheus) não precisam estar expostos: faça bind em `127.0.0.1` ou não publique a porta; só o Grafana precisa ser acessível. [A]
5. Containers de coleta em modo somente leitura (`read_only: true`, volumes `:ro`, `no-new-privileges`). [A]
6. Se a porta já estiver em uso, remapeie (Grafana em 3001) e ajuste as referências. [A]
7. Para acesso remoto com domínio, use um túnel (Cloudflare) em vez de abrir portas. [A]
8. Defina retenção de dados no Prometheus (`--storage.tsdb.retention.time=30d`). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Foi mais fácil do que esperava; "deveria ter feito antes" | — | 2025 | Sim |
| Na LAN caseira sem túnel, expor portas "tanto faz" | Rede de casa | 2025 | Aceitável em casa; não em servidor público [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Prometheus | Coleta e armazena métricas | Sempre nessa stack | — | Container | Atual |
| node-exporter | Métricas do host | Servidor Linux | — | Container (pid host, / ro) | Atual |
| cAdvisor | Métricas por container | Docker | — | Container | Atual |
| Grafana | Dashboards | Visualizar | Senha padrão | Container | Atual |
| Cloudflare Tunnel | Domínio/acesso remoto | Home server | — | — | Atual |

## Receitas e comandos
```yaml
# trechos do monitor-docker-compose.yml
services:
  node-exporter:
    image: quay.io/prometheus/node-exporter:latest
    command: [--path.rootfs=/host]
    pid: host
    volumes: ["/:/host:ro,rslave"]
    read_only: true
  prometheus:
    image: prom/prometheus:latest
    command: [--config.file=/etc/prometheus/prometheus.yml, --storage.tsdb.retention.time=30d]
    ports: ["127.0.0.1:9090:9090"]
  grafana:
    image: grafana/grafana:latest
    ports: ["3001:3000"]
    environment: {GF_SECURITY_ADMIN_PASSWORD: troque-isto, GF_USERS_ALLOW_SIGN_UP: "false"}
# prometheus.yml: scrape_interval 15s; jobs prometheus:9090, node-exporter:9100, cadvisor:8080
```
```bash
docker compose -f monitor-docker-compose.yml up -d
```

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "um painel para ver se o servidor está bem", ele subiria essa stack em Compose e importaria dashboards prontos. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** stack padrão e simples.
- **Concordo em parte:** senha no YAML; melhor via arquivo `.env` fora do Git. E faltam alertas (Alertmanager/Grafana alerts) para não depender de olhar o painel. [C]
- **Discordo / alternativa:** para projeto em PaaS, o painel do próprio provedor ou um SaaS pode bastar. [C]

## Correções
Nenhuma relevante ("copiar e colocar" = colar).

## Termos explicados para o PM
- **Métrica:** número medido ao longo do tempo (uso de CPU, memória).
- **Scraping (Prometheus):** o coletor visita cada serviço de tempos em tempos para ler as métricas.
- **Dashboard:** painel com gráficos.

## Ligações
- Meu "Netflix Pessoal" com Docker Compose (2024)
- [Akitando #139] Containers (2023)
