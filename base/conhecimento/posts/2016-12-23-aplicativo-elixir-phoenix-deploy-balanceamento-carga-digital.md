# Aplicativo Elixir Phoenix em Deploy num Setup com Balanceamento de Carga no DigitalOcean

- **Fonte:** https://akitaonrails.com/2016/12/23/aplicativo-elixir-phoenix-deploy-balanceamento-carga-digitalocean/
- **Data:** 23/12/2016 · **Tipo:** tutorial (infraestrutura)
- **Situação em 2026:** Datado · a arquitetura (2 nodes Phoenix em cluster + HAProxy + PostgreSQL) ainda faz sentido, mas as ferramentas mudaram (exrm/distillery/edeliver → `mix release`; Brunch/npm → esbuild; Ubuntu 16.04 fora de suporte) e a configuração de rede do post é perigosamente insegura.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para aproveitar o cluster nativo do Erlang com WebSockets (broadcast entre nodes transparente), o Akita sai do Heroku e monta em IaaS: 2 droplets Phoenix (NYC e Londres) formando cluster, 1 HAProxy e 1 PostgreSQL, com release via distillery e deploy via edeliver; funciona, mas o deploy é lento e ele admite vários atalhos inseguros.

## Quando a LLM deve consultar este cartão
- Fazer deploy de Phoenix com mais de uma instância conversando entre si.
- Escolher entre PaaS (Heroku) e IaaS (VPS/droplets).
- Configurar servidor Ubuntu básico (usuário, SSH, swap, atualizações automáticas, firewall).
- Configurar balanceador para WebSockets.

## Regras práticas
1. PaaS com contêineres isolados (dynos do Heroku) não deixa nodes Erlang se encontrarem; para cluster, use IaaS com rede entre máquinas. [A] (Hoje Fly.io e Gigalixir suportam cluster Elixir. [C])
2. Faça só o necessário de alta disponibilidade e declare os pontos únicos de falha (banco e balanceador, no post). [A]
3. Servidor novo: locale UTF-8, usuário com sudo (não use root), login por chave SSH, desativar senha, fail2ban, swap em máquinas pequenas, `unattended-upgrades`. [A]
4. Crie uma imagem/snapshot da máquina base e replique. [A]
5. Banco não deve ficar aberto na internet: use rede privada ou túnel SSH. [A] O post abre a porta 5432 "para teste" e avisa que é muito inseguro. [A]
6. Termine TLS no balanceador (HAProxy + Let's Encrypt), não nos nodes. [A]
7. Para WebSockets no HAProxy, configure `option http-server-close` (ou equivalente) e timeouts de túnel. [A + C timeouts]
8. Em Elixir, faça deploy de releases compiladas (como `.war` do Java), não de código-fonte; compile no mesmo SO de produção por causa dos NIFs. [A]
9. Segredos (`prod.secret.exs`) ficam fora do git, criados no servidor. [A]
10. Para depurar produção, rode localmente com `MIX_ENV=prod` e log em debug, usando a mesma configuração. [A]
11. Para site "normal", fique em Rails/Django/Express; use Phoenix quando o requisito é tempo real. [A]
12. "Não instale banco de dados dentro de contêiner Docker" [A] — ver leitura crítica. [C]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Erlang usa um processo por máquina com um scheduler por núcleo; Ruby precisa de vários processos | Modelo de concorrência | 2016 | Sim (Ruby usa processos + threads, ex.: Puma) [C] |
| Broadcast entre nodes Phoenix é transparente | PubSub distribuído | 2016 | Sim |
| Sinto falta do Heroku; edeliver leva "tempo obsceno" | Busca deps e roda npm toda vez | 2016 | Superado: `mix release` + Docker multi-stage + esbuild [C] |
| Não rode banco em Docker | Link de 2016 | 2016 | Controverso: em 2026 bancos em contêiner com volume persistente/operadores são comuns; para produção pequena, banco gerenciado é o mais seguro [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| DigitalOcean droplets | VPS | Controle de infraestrutura barato | Sem tempo para operar | Ubuntu | Atual (Ubuntu 24.04 LTS) [C] |
| HAProxy | Balanceador HTTP/WebSocket | Vários nodes | — | Linux | Atual |
| PostgreSQL 9.5 | Banco | — | Versão antiga | Linux | Atual (versões 16/17) [C] |
| distillery + edeliver | Release + deploy por SSH | — | Hoje | Elixir | Substituídos por `mix release` (Elixir 1.9+) [C] |
| exrm | Releases | — | Hoje | Elixir | Morto |
| Brunch + Node 6 | Assets | — | Hoje | Phoenix 1.2 | Phoenix usa esbuild/tailwind sem Node [C] |
| UFW, fail2ban, unattended-upgrades | Firewall, anti-força bruta, patches | Todo servidor | — | Ubuntu | Atuais |
| Coherence, ExAdmin | Autenticação, admin | — | Hoje | Phoenix | Abandonados; `phx.gen.auth` é o padrão [C] |
| Let's Encrypt | TLS grátis | Sempre | — | — | Atual |

## Receitas e comandos
Base do servidor (Ubuntu):
```bash
adduser pusher && usermod -aG sudo pusher
ssh-copy-id -i ~/.ssh/id_ed25519.pub pusher@IP
sudo fallocate -l 2G /swapfile && sudo chmod 600 /swapfile && sudo mkswap /swapfile && sudo swapon /swapfile
sudo apt install unattended-upgrades
```
Deploy (2016):
```bash
mix edeliver build release production --skip-mix-clean --verbose
mix edeliver deploy release to production
mix edeliver start production
```
Equivalente moderno [C]: `MIX_ENV=prod mix release`, contêiner multi-stage, `libcluster` (ou `dns_cluster`) para descoberta de nodes, e `RELEASE_COOKIE`/`RELEASE_NODE` por variável de ambiente.

## Como o Akita decidiria (heurísticas)
- Se o PM quiser tempo real com várias instâncias, ele montaria cluster Erlang em IaaS e balanceador na frente. [A]
- Se o PM quiser só um site comum, ele manteria Heroku/PaaS e Rails pela simplicidade. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** releases compiladas; segredos fora do git; TLS no balanceador; checklist de servidor.
- **Concordo em parte:** IaaS dá controle, mas o custo de operação (patches, backups, monitoramento) é do time; para um PM sem equipe de infraestrutura, plataforma gerenciada (Fly.io, Render, Gigalixir) + banco gerenciado costuma compensar. [C]
- **Discordo / alternativa:** a configuração de rede do post não deve ser copiada (ver Correções). Use rede privada (VPC) entre droplets e não exponha EPMD nem portas de distribuição. [C]

## Correções
| No original | Correto |
|---|---|
| `pg_hba.conf` com `trust` para IPs públicos `/24` | `trust` dispensa senha; com /24 qualquer vizinho da faixa entra no banco sem senha. Use `scram-sha-256`, /32 e rede privada [C] |
| `ufw allow 4369` e `allow ... port 9100:9155` de qualquer origem | Expõe a distribuição Erlang na internet; quem descobrir o cookie executa código remoto. Restrinja aos IPs dos nodes ou use rede privada/TLS [C] |
| Cookie de exemplo `@bCd&fG` | Fraco; gere aleatório longo [C] |
| "Ruby fica limitado a uma conexão por processo" | Servidores Ruby atendem várias conexões por processo com threads (Puma) ou fibras; a limitação é paralelismo de CPU (GVL) [C] |
| `if params["x"]` "travava em produção" | Em Elixir, `map["chave"]` ausente devolve `nil` sem erro; a causa real provavelmente era outra (precisa conferir) [C] |
| Login intermitente atribuído ao HAProxy | Causa não identificada no post; suspeitas comuns: `secret_key_base` diferente entre nodes ou sessão/CSRF por node. Ele contornou com sticky sessions [C] |

## Termos explicados para o PM
- **PaaS × IaaS:** plataforma pronta onde você só envia o código (Heroku) × máquinas virtuais que você mesmo configura (DigitalOcean, AWS EC2).
- **Balanceador de carga:** porteiro que distribui os acessos entre vários servidores.
- **Release (Elixir):** pacote compilado da aplicação, pronto para rodar sem o código-fonte.
- **Ponto único de falha:** peça que, se cair, derruba tudo.
- **Sticky session:** o balanceador manda o mesmo usuário sempre para o mesmo servidor.
- **Swap:** espaço no disco usado como memória extra quando a RAM acaba.

## Ligações
- Exercício ExMessenger: Entendendo Nodes em Elixir: https://akitaonrails.com/2015/11/25/exercicio-exmessenger-entendendo-nodes-em-elixir/
- Ex Pusher Lite - Parte 2: https://akitaonrails.com/2015/12/14/ex-pusher-lite-parte-2-o-primeiro-core-funcional/
- Ex Pusher Lite - Parte 3: https://akitaonrails.com/2016/12/30/ex-pusher-lite-parte-3-uma-solucao-completa/
