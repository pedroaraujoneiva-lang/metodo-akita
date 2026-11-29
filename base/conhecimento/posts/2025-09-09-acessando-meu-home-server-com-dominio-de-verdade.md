# Acessando meu Home Server com Domínio de Verdade

- **Fonte:** https://akitaonrails.com/2025/09/09/acessando-meu-home-server-com-dominio-de-verdade/
- **Data:** 09/09/2025 · **Tipo:** tutorial
- **Situação em 2026:** Atual · Cloudflare Tunnel continua sendo o jeito mais simples de expor serviços caseiros com HTTPS sem abrir portas; conferir limites de uso para streaming de vídeo.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para acessar de qualquer lugar os containers do servidor de casa, com HTTPS de verdade e sem abrir portas no roteador, registre um domínio barato e use Cloudflare Tunnel (`cloudflared`), mantendo senhas fortes, containers atualizados e firewall ativo.

## Quando a LLM deve consultar este cartão
- Expor um app interno, homelab ou protótipo para acesso externo (celular no 5G, cliente, outro escritório).
- Dar HTTPS a serviços da rede local sem gerenciar certificados.
- Escolher entre túnel (Cloudflare), VPN em malha (Tailscale/ZeroTier/WireGuard) e abrir portas.
- Separar funções: NAS só para arquivos, mini-PC para containers.
- Problemas de rede com Docker macvlan (host não alcança o container).

## Regras práticas
1. Separe papéis: NAS só como NAS; serviços Docker num mini-PC à parte (ex.: Intel NUC com Ubuntu Server LTS headless, acessado por SSH). [A]
2. Registre um domínio próprio (≈ US$ 12/ano), curto e fácil, para ter certificados HTTPS automáticos. [A]
3. Use Cloudflare Tunnel para expor serviços sem abrir portas no roteador: o `cloudflared` de dentro conecta para fora e a Cloudflare faz a ponte. [A]
4. Trate o JSON de credenciais do túnel como uma chave privada SSH: `chmod 600`, nunca em pendrive ou nuvem. [A]
5. Mapeie cada subdomínio para IP:porta no `config.yml` e termine o `ingress` com uma regra-padrão `http_status:404`. [A]
6. Automatize tarefas repetitivas (criar rota DNS por hostname) com um script, mas confira a configuração antes de rodar, porque o script deve rodar só uma vez. [A]
7. Instale o túnel como serviço systemd para subir no boot. [A]
8. Cada serviço exposto precisa de senha forte, única e aleatória (gerenciador como Bitwarden ou 1Password). [A]
9. Mantenha containers atualizados (ex.: Watchtower) e firewall ativo mesmo dentro da LAN. [A]
10. Desative cache da CDN para subdomínios de streaming (Plex) para evitar custo e problemas. [A]
11. Coloque visitas numa VLAN/rede de convidados isolada no roteador. [A]
12. Se não lembra por que algo foi configurado de um jeito e o conserto pontual funciona, documente o contorno em vez de desmontar tudo (pragmatismo dele). [A / D]
13. Prefira ter suas coisas sob seu controle a pagar assinatura para tudo: custa mais e dá mais trabalho, mas evita dependência. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Cloudflare Tunnel resolve hostnames, HTTPS e acesso externo de uma vez | Sem abrir portas, rede intacta | 2025 | Sim |
| Alternativas: WireGuard, Tailscale | — | 2025 | Sim; ver leitura crítica para quando preferir VPN |
| Plex, não Jellyfin | Escolha pessoal | 2025 | Opinião (mesma de 2022) |
| "Odeio depender dos outros" | Controle e propriedade | 2025 | Filosofia pessoal; note que o túnel depende da Cloudflare [C] |
| Roteador TP-Link Wi-Fi 7 BE1900 é caro e excessivo para a maioria | — | 2025 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Cloudflare Tunnel (`cloudflared`) | Expor serviços sem abrir portas, com HTTPS | Homelab, protótipos, apps internos | Quando não aceita que a Cloudflare veja o tráfego | Linux (apt), Docker | Atual |
| Domínio próprio (.dev etc.) | Hostnames e certificados | Sempre | — | — | Atual |
| `/etc/hosts` | Nomes locais manuais | Teste rápido numa máquina | Vários aparelhos | Todos | Atual |
| Ubuntu Server LTS (headless) | SO do servidor | Home server | — | Linux | Atual (22.04 no exemplo; 24.04 é a LTS corrente) [C] |
| Docker, Portainer | Containers e painel | — | — | Linux | Atual |
| Plex, Immich, Overseerr, Sonarr, Radarr, Bazarr, Prowlarr, qBittorrent, Syncthing, Grafana | Serviços do homelab | — | — | Docker | Atual (Immich = Google Photos próprio) |
| Watchtower | Atualizar containers automaticamente | Homelab | Produção crítica (atualiza sem teste) [C] | Docker | Precisa conferir se segue mantido [C] |
| Docker macvlan + `ip link` / systemd-networkd | Container com IP próprio na LAN; ponte para o host | Casos específicos | Quando `network_mode: host` resolve | Linux | Atual |
| Bitwarden, 1Password | Senhas fortes | Sempre | — | Todos | Atual |
| Omarchy | Distro/desktop dele (Arch + Hyprland) | — | — | Linux | Atual |

## Receitas e comandos
Instalar e criar o túnel (Ubuntu 22.04 "jammy"; troque pelo codinome da sua versão):
```bash
sudo mkdir -p --mode=0755 /usr/share/keyrings
curl -fsSL https://pkg.cloudflare.com/cloudflare-main.gpg | sudo tee /usr/share/keyrings/cloudflare-main.gpg >/dev/null
echo 'deb [signed-by=/usr/share/keyrings/cloudflare-main.gpg] https://pkg.cloudflare.com/cloudflared jammy main' | sudo tee /etc/apt/sources.list.d/cloudflared.list
sudo apt-get update && sudo apt-get install cloudflared
sudo cloudflared tunnel login
sudo cloudflared tunnel create homelab
sudo mkdir -p /etc/cloudflared
sudo mv /root/.cloudflared/*.json /etc/cloudflared && sudo chmod 600 /etc/cloudflared/*.json
```
`/etc/cloudflared/config.yml` (trecho):
```yaml
tunnel: homelab
credentials-file: /etc/cloudflared/<ID>.json
ingress:
  - hostname: immich.exemplo.dev
    service: http://192.168.0.200:2283
    originRequest:
      httpHostHeader: immich.exemplo.dev
  - service: http_status:404   # sempre a última
```
```bash
sudo cloudflared tunnel route dns homelab immich.exemplo.dev   # um por hostname (ou o script add.sh dele)
sudo cloudflared --config /etc/cloudflared/config.yml service install
sudo systemctl enable --now cloudflared
```
Ponte para alcançar um container em macvlan a partir do host:
```bash
sudo ip link add macvlan0 link enp3s0 type macvlan mode bridge
sudo ip addr add 192.168.0.X/24 dev macvlan0   # IP livre na LAN
sudo ip link set macvlan0 up
```
Permanente via `/etc/systemd/network/80-macvlan0.netdev` e `.network`, depois `sudo systemctl restart systemd-networkd`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM quiser acessar o sistema interno da empresa pelo celular, ele usaria domínio próprio + Cloudflare Tunnel, sem abrir porta. [A/D]
- Se o PM quiser rodar apps no mesmo equipamento que guarda os arquivos, ele separaria em outro aparelho, se der. [A]
- Se o PM perguntar por senhas, gerador e gerenciador, uma senha diferente por serviço. [A]
- Se o PM perguntar qual roteador comprar, ele não recomendaria modelos que não testou. [A]
- Se a escolha for entre assinar um serviço pronto ou hospedar em casa, ele tenderia a hospedar, aceitando mais custo e trabalho em troca de controle. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** túnel em vez de abrir portas; HTTPS automático; senhas únicas; separar NAS de serviços.
- **Concordo em parte:** com o túnel, cada subdomínio fica público na internet, protegido só pela senha do próprio app (vários desses apps já tiveram falhas de autenticação). Ponha Cloudflare Access (Zero Trust) na frente, exigindo login (e-mail/OTP/SSO) antes de chegar ao app. É grátis para poucos usuários.
- **Concordo em parte:** a Cloudflare termina o TLS e enxerga o tráfego em claro; para fotos e documentos privados, uma VPN em malha (Tailscale/WireGuard) mantém criptografia ponta a ponta. Ganha privacidade; perde acesso sem app (navegador de qualquer lugar).
- **Concordo em parte:** os termos da Cloudflare historicamente restringiam servir muito vídeo pela CDN gratuita; ele mesmo diz que não verificou. Para Plex, o acesso remoto próprio do Plex ou VPN costuma ser mais seguro contratualmente; precisa conferir os termos atuais.

## Correções
| No original | Correto |
|---|---|
| Plex "usa uma VLAN diferente" | É uma rede Docker **macvlan** (IP próprio na mesma LAN), não uma VLAN; o problema conhecido é que o host não fala com containers macvlan sem a ponte |
| O IP sugerido para `macvlan0` (192.168.0.200) é o mesmo usado pelos outros serviços no `config.yml` | Os IPs são fictícios, mas a ponte precisa de um IP livre, diferente do IP do host |
| `syncthing` com `httpHostHeader: qbittorrent...` | Provável erro de copiar e colar; o host header deve ser o do próprio subdomínio |

## Termos explicados para o PM
- **Domínio:** o nome do site (ex.: exemplo.dev), alugado por ano.
- **Cloudflare Tunnel:** um cano criptografado que sai do seu servidor até a Cloudflare; quem acessa o domínio entra por esse cano, sem portas abertas em casa.
- **Ingress:** a lista de "qual nome vai para qual serviço".
- **Headless:** servidor sem tela nem interface gráfica, usado só por terminal.
- **Container:** um app empacotado e isolado, que roda igual em qualquer máquina.
- **VLAN:** rede separada logicamente dentro do mesmo equipamento (ex.: Wi-Fi de visitas).
- **macvlan:** faz um container aparecer na rede como se fosse outro computador, com IP próprio.
- **Zero Trust/Access:** porteiro que exige login antes de deixar chegar ao app.

## Ligações
- [Akitando] #126 - Criando uma Rede Segura (VPN, ZeroTier, Docker bridge): https://akitaonrails.com/2022/08/29/akitando-126-criando-uma-rede-segura-introducao-a-redes-parte-6-vpn-e-nas/
- [Akitando] #125 - Burlando Proxies e Firewalls (túneis SSH): https://akitaonrails.com/2022/08/17/akitando-125-burlando-proxies-e-firewalls-introducao-a-redes-parte-5-ssh/
- Configurando meu NAS Synology com NFS no Linux (2025): https://akitaonrails.com/2025/04/17/configurando-meu-nas-synology-com-nfs-no-linux/
- Meu Netflix Pessoal com Docker Compose (2024, citado): https://akitaonrails.com/2024/04/03/meu-netflix-pessoal-com-docker-compose/
- Omarchy 2.0 - Entendendo SSH e Yubikeys (2025, citado): https://akitaonrails.com/2025/09/09/omarchy-2-0-entendendo-ssh-e-yubikeys/
