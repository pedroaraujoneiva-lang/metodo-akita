# Guia de Sobrevivência para uma Internet Censurada

- **Fonte:** https://akitaonrails.com/2026/08/19/guia-de-sobrevivencia-para-uma-internet-censurada/
- **Data:** 19/08/2026 · **Tipo:** tutorial + ensaio
- **Situação em 2026:** Atual · guia de agosto de 2026; a parte técnica (VPN comercial, WireGuard próprio, ofuscação, Tor com pontes) é sólida, mas a receita do wg-easy depende da versão; fatos políticos de 2026 citados (ECA Digital, majorante de pena por VPN, ordem sobre o Discord) são posteriores ao que eu sei e valem como relato dele.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Censura é questão de custo: suba uma escada de defesas (VPN comercial → VPN própria num VPS fora do país → protocolo ofuscado → Tor com pontes/satélite) antes de precisar, sabendo que nada torna um cidadão invisível a um Estado determinado, só caro demais de perseguir em massa.

## Quando a LLM deve consultar este cartão
- Montar VPN própria (WireGuard) num VPS, para o PM, família ou equipe remota.
- Escolher VPN comercial e entender o que ela protege e o que não protege.
- Testar vazamentos (IP, IPv6, DNS, WebRTC) e configurar kill switch.
- Pedir a um agente de IA para configurar um servidor: como escrever os requisitos.
- Automatizar servidor de forma reproduzível (Ansible, repositório privado).
- Planejar continuidade de comunicação da empresa sob bloqueios de serviço.

## Regras práticas
1. Entenda o modelo de ameaça: VPN protege contra bloqueio em massa e contra o provedor de internet, não dá anonimato; quem paga com cartão tem o nome no cadastro. [A]
2. Fase 1: tenha uma VPN comercial séria (ProtonVPN ou Mullvad), sabendo que ela depende do app ficar na loja, dos IPs não serem bloqueados e do provedor ser honesto. [A]
3. Fase 2: VPN própria em VPS barato (US$ 3-5/mês, 1 GB) fora do Brasil e fora das grandes nuvens (Hetzner, OVH, Scaleway, Contabo, Vultr, DigitalOcean, menores). Não use provedor nem empresa brasileira. [A]
4. Use WireGuard (moderno, rápido, auditável); para facilitar, wg-easy em Docker com QR code. [A]
5. Nunca deixe painel de administração exposto na internet; acesse por túnel SSH (`ssh -L`). [A]
6. SSH só com chave (`PasswordAuthentication no`), fail2ban, firewall negando tudo exceto SSH e a porta UDP do WireGuard, `unattended-upgrades`, e nada mais instalado na máquina. [A]
7. No cliente: `AllowedIPs = 0.0.0.0/0` (tudo pelo túnel), `PersistentKeepalive = 25` (atrás de NAT), kill switch ligado. [A]
8. Sempre teste vazamentos depois de configurar: `curl -4 ifconfig.me`, `curl -6 ifconfig.me`, ipleak.net, dnsleaktest.com. [A]
9. Túnel só IPv4 em rede com IPv6 nativo vaza metade do tráfego: faça o túnel dual-stack. [A]
10. Em Linux com systemd-resolved, remova a linha `DNS =` do `.conf` se ela quebrar o `wg-quick`. [A]
11. Para não perder acesso à impressora/NAS com túnel total, adicione regra de rota para a LAN (`PostUp = ip rule add to 192.168.0.0/16 lookup main priority 1000` + `PostDown`). [A]
12. Não encadeie `wg-quick down && up`; rode o `up` sozinho. [A]
13. Não distribua o acesso para muita gente; cada pessoa a mais aumenta a chance de o IP entrar numa lista. [A]
14. Guarde backup criptografado da configuração e mantenha o servidor reproduzível (Ansible, repositório **privado**): destruiu, sobe outro com um comando. [A]
15. Ao pedir a uma IA para configurar, entregue requisitos concretos (idempotência, dual-stack, firewall, sshd sem senha, peers como dados, verificação, README), não "me instala uma VPN". [A]
16. Se o censor passar a reconhecer protocolos (DPI), use ofuscação: AmneziaWG, udp2raw, Shadowsocks; depois VLESS+Reality, Trojan, Outline; Tor com obfs4/Snowflake; redundância de VPS; satélite. [A]
17. Usar sua VPN é legal; usá-la para crime agrava a pena (majorante de 2026, segundo ele). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| O Brasil caminha para censura "por acumulado" | Bloqueios de WhatsApp (2015-16), Telegram (2022-23), X (2024, com multa para uso de VPN), majorante de VPN (2026) | 2026 | Opinião política dele, apoiada em fatos até 2024 que conheço; fatos de 2026 não consigo confirmar [C] |
| O modelo chinês é o destino que alguns no governo invejam | — | 2026 | Opinião |
| ProtonVPN e Mullvad acima de NordVPN e similares | Postura de privacidade vs marketing | 2026 | Sim (mudança: em 2022 ele usava NordVPN; ver tema) |
| Evitar AWS/Azure/GCP para VPN pessoal | Faixas de IP grandes e mapeadas, fáceis de bloquear | 2026 | Sim |
| Em 2026, deixe a IA configurar | Ele entregou SSH ao agente e versionou em Ansible | 2026 | Sim, com cuidados (ver leitura crítica) |
| VPN ligada só quando necessário | Uso 24/7 vira assinatura comportamental | 2026 | Em tensão com o kill switch sempre ligado; depende do modelo de ameaça [C] |
| Nenhuma solução é permanente; o objetivo é encarecer o bloqueio | Dano colateral e custo político | 2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ProtonVPN, Mullvad | VPN comercial com boa postura de privacidade | Fase 1 | Quando os IPs forem bloqueados | Todos | Atual |
| NordVPN e similares | VPN comercial | Funciona | Se privacidade é prioridade | Todos | Atual |
| Hetzner, OVH, Scaleway, Contabo, Vultr, DigitalOcean, BuyVM, HostHatch, LiteServer | VPS para VPN própria | Fase 2 | Provedor brasileiro; grandes nuvens | Linux | Atual |
| Ubuntu 24.04 | SO do VPS | — | — | Linux | Atual |
| WireGuard / wg-quick | VPN | Padrão | Contra DPI (assinatura reconhecível) | Todos | Atual |
| wg-easy | WireGuard com painel e QR code | Facilitar | Painel exposto | Docker | Atual; a v15 mudou variáveis e senha, conferir a documentação [C] |
| Ansible, Gitea | Servidor reproduzível, repositório privado | Sempre que possível | Repositório público com configs | — | Atual |
| ufw, fail2ban, unattended-upgrades | Endurecer servidor | Sempre | — | Ubuntu | Atual |
| qrencode | QR code dos clientes | — | — | Linux | Atual |
| AmneziaWG, udp2raw, Shadowsocks | Ofuscação | Quando houver DPI | — | Todos | Atual |
| Xray-core (VLESS + Reality), Trojan-Go, Outline | Disfarçar como HTTPS | DPI pesado | — | — | Atual |
| Tor (obfs4, Snowflake) | Anonimato, fuga de censura | Último recurso, ativismo | Streaming | Todos | Atual |
| Starlink | Link fora da infraestrutura terrestre | Último recurso físico | — | — | Atual (sujeito a regulação) |
| ipleak.net, dnsleaktest.com, ifconfig.me | Testar vazamentos | Sempre após configurar | — | Navegador/terminal | Atual |

## Receitas e comandos
Servidor (como ele mostra, wg-easy v14):
```bash
ssh root@SEU_IP
apt update && apt upgrade -y
curl -fsSL https://get.docker.com | sh
docker run --rm -it ghcr.io/wg-easy/wg-easy wgpw 'SuaSenhaForteAqui'   # gera PASSWORD_HASH
docker run -d --name=wg-easy \
  -e WG_HOST=SEU_IP -e PASSWORD_HASH='<hash>' \
  -v ~/.wg-easy:/etc/wireguard \
  -p 51820:51820/udp -p 127.0.0.1:51821:51821/tcp \
  --cap-add=NET_ADMIN \
  --sysctl="net.ipv4.conf.all.src_valid_mark=1" --sysctl="net.ipv4.ip_forward=1" \
  --restart unless-stopped ghcr.io/wg-easy/wg-easy
ssh -L 51821:localhost:51821 root@SEU_IP     # painel só via túnel
```
(Mudanças em relação ao original: hash sem duplicar `$` no `docker run` e painel preso a 127.0.0.1. Ver Correções. [C])

Cliente Linux:
```bash
sudo cp cliente.conf /etc/wireguard/wg0.conf
sudo wg-quick up wg0
sudo systemctl enable wg-quick@wg0
curl -4 ifconfig.me ; curl -6 ifconfig.me    # os dois devem mostrar o VPS
```
`.conf` de referência:
```ini
[Interface]
PrivateKey = <chave privada deste dispositivo>
Address = 10.10.0.2/32
DNS = 1.1.1.1
[Peer]
PublicKey = <chave pública do servidor>
Endpoint = IP_DO_SERVIDOR:51820
AllowedIPs = 0.0.0.0/0
PersistentKeepalive = 25
```
- O prompt de requisitos que ele usa para a IA (resumo): playbook Ansible idempotente; `wg-quick@wg0`; chave gerada no servidor (0600); sem painel web; dual-stack com ULA fd00::/64 e NAT66; ufw fechado exceto SSH e UDP do WG; sshd só chave; fail2ban; unattended-upgrades sem reboot automático; peers declarados como dados; `.conf` com keepalive e full-tunnel + QR; comandos de verificação; README de operação. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM quiser "uma VPN para a empresa/família", ele começaria com comercial séria e, se houver risco de bloqueio, um WireGuard próprio em VPS europeu barato. [A]
- Se o PM pedir para a IA configurar um servidor, ele escreveria requisitos explícitos e exigiria reprodutibilidade e repositório privado. [A]
- Se alguém achar que está anônimo por usar VPN própria, ele corrigiria: protege de bloqueio em massa, não de investigação com seu nome. [A]
- Se o serviço tiver painel de administração, nunca exposto; acesso por túnel SSH. [A]
- Se o PM perguntar "e se bloquearem o protocolo?", ofuscação (AmneziaWG) e, depois, VLESS+Reality ou Tor com pontes. [A]
- Se aparecer escolha entre conveniência e controle, ele fica com controle (padrão recorrente em 2025-2026). [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a escada de defesas, o modelo de ameaça honesto (VPN não é anonimato), o endurecimento do servidor, os testes de vazamento e o prompt de requisitos para IA, que é um ótimo modelo de "como pedir infraestrutura a um agente".
- **Concordo em parte:** "entreguei o SSH ao agente de IA". Funciona, mas dê acesso a um usuário com sudo limitado ou a uma VPS descartável, revise o playbook antes de aplicar e troque as chaves depois. O próprio requisito de reprodutibilidade dele ajuda nisso.
- **Concordo em parte:** "VPN só quando necessário" choca com "kill switch sempre ligado". Para quem quer só fugir de bloqueio, ligar sob demanda basta; para quem tem risco real, túnel sempre ligado com kill switch.
- **Separação necessária:** as partes sobre política brasileira (STF, ANPD, Anatel, BTG, Marco Civil) são opinião e relato dele; a LLM não deve tratá-las como fato verificado nem tomar partido ao orientar o PM.

## Correções
| No original | Correto |
|---|---|
| "No comando abaixo, duplique cada cifrão: $ vira $$" para `docker run -e PASSWORD_HASH='...'` | Duplicar `$` é regra do **docker compose** (YAML). Num `docker run` com aspas simples, use o hash como saiu; com `$$` a senha não vai bater [C] |
| Receita com `WG_HOST`, `PASSWORD_HASH` e comando `wgpw` | Vale para o wg-easy v14; a v15 (2025) mudou para configuração inicial pelo painel e outras variáveis. Confira a versão da imagem [C] |
| `-p 51821:51821/tcp` e depois "não deixe o painel exposto" | Publique só em localhost: `-p 127.0.0.1:51821:51821/tcp`, e acesse por `ssh -L` [C] |

## Termos explicados para o PM
- **VPN:** túnel criptografado do seu aparelho até um servidor; quem está no meio só vê o túnel.
- **VPS:** servidor virtual alugado, barato, que é só seu.
- **WireGuard:** protocolo de VPN moderno e simples.
- **Kill switch:** se a VPN cai, a internet para, para não vazar seu IP real.
- **Vazamento de DNS/IPv6/WebRTC:** partes do tráfego que escapam por fora do túnel e revelam o que você acessa ou onde está.
- **DPI:** inspeção profunda de pacotes; o censor reconhece o "formato" da VPN mesmo sem ler o conteúdo.
- **Ofuscação:** disfarçar o túnel como outro tipo de tráfego.
- **Tor / pontes:** rede que passa sua conexão por vários voluntários; pontes são entradas escondidas.
- **Ansible / idempotente:** receita de servidor que pode ser rodada várias vezes e sempre chega ao mesmo resultado.
- **Dual-stack:** funcionar em IPv4 e IPv6 ao mesmo tempo.

## Ligações
- [Akitando] #126 - Criando uma Rede Segura (teoria de VPN): https://akitaonrails.com/2022/08/29/akitando-126-criando-uma-rede-segura-introducao-a-redes-parte-6-vpn-e-nas/
- [Akitando] #125 - Burlando Proxies e Firewalls (túneis SSH): https://akitaonrails.com/2022/08/17/akitando-125-burlando-proxies-e-firewalls-introducao-a-redes-parte-5-ssh/
- [Akitando] #123 - Como sua Internet Funciona (NAT, DNS, IPv6): https://akitaonrails.com/2022/07/23/akitando-123-como-sua-internet-funciona-introducao-a-redes-parte-3/
- Entendendo a censura ao Discord e a ECA Digital (ago/2026, citado): https://akitaonrails.com/2026/08/13/entendendo-a-censura-ao-discord-e-a-eca-digital/
