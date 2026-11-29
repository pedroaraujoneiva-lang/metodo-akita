# [Akitando] #126 - Criando uma Rede Segura | Introdução a Redes Parte 6 - VPN e NAS

- **Fonte:** https://akitaonrails.com/2022/08/29/akitando-126-criando-uma-rede-segura-introducao-a-redes-parte-6-vpn-e-nas/
- **Data:** 29/08/2022 · **Tipo:** transcrição Akitando #126 (com tutorial)
- **Situação em 2026:** Atual · conceitos de VPN (TUN/TAP, tabela de rotas), Docker bridge e Pi-hole valem; produtos citados mudaram (Drobo acabou, Tailscale virou o padrão de mercado, regras do Plex mudaram).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Um NAS é só um PC com Linux dedicado a arquivos; para acessá-lo de fora sem expor a rede de casa, use uma VPN, que nada mais é que uma placa de rede virtual (TUN) mais rotas novas na tabela de roteamento, apontando para um túnel criptografado.

## Quando a LLM deve consultar este cartão
- Escolher ou montar NAS / servidor de arquivos (caseiro ou pequeno escritório).
- Dar acesso remoto seguro a um servidor interno (funcionário em casa, acessar NAS fora de casa).
- Escolher entre ZeroTier, Tailscale, WireGuard, OpenVPN.
- Rodar vários serviços em Docker na mesma máquina (portas, rede bridge vs host).
- Montar DNS caseiro com bloqueio de anúncios e DoH.
- Usar Wi-Fi público com segurança.

## Regras práticas
1. Prefira solução com suporte comercial e software maduro (ex.: Synology) a montar sozinho (ex.: TrueNAS) se você não tem experiência em recuperar desastre; o teste real é a recuperação, não a instalação. [A]
2. Avalie custo total, não só preço inicial: barato que perde dados sai caro. [A]
3. Para NAS, use discos próprios para NAS (ex.: IronWolf), um hot spare e RAM ECC se puder. [A]
4. Velocidade da rede precisa casar em todas as peças: placa, cabo (Cat 6a para 10 Gbps) e switch. Desconfie de switch que anuncia "5 Gbps" no total, com portas de 1 Gbps. [A]
5. HDs mecânicos em RAID somam velocidade sequencial e chegam a centenas de MB/s; RAID de SSD raramente compensa o custo para armazenamento em massa (perde em IOPS, não em vazão). [A]
6. NAS de trabalho compartilhado não deve rodar outros apps; num NAS caseiro de uso individual, rodar containers é aceitável. [A]
7. Rode serviços extras em Docker para isolar e facilitar instalação. Use rede bridge para vários serviços que querem a mesma porta interna e mapeie portas externas diferentes (8080, 8081). [A]
8. Configure o Pi-hole (com cloudflared para DoH) como DNS no DHCP do roteador, e todos os aparelhos da casa passam a usá-lo. [A]
9. Para acessar um serviço interno de fora, use VPN em malha (ZeroTier/Tailscale) em vez de abrir portas no roteador. [A / D "em vez de abrir portas"]
10. Em Wi-Fi público, nunca digite senha sem VPN. [A] (Com HTTPS em quase tudo, o risco caiu, mas a VPN ainda protege DNS e apps mal feitos. [C])
11. Não use PPTP: obsoleto e inseguro. Prefira WireGuard. [A]
12. VPN custa latência e banda; para jogos, escolha servidor próximo ou não use. [A]
13. Guarde sempre os arquivos originais; profissional não joga fora originais. [A]
14. Como exercício, monte uma VPN na mão (WireGuard ou SSH) para aprender de verdade. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Synology > TrueNAS para quem não quer ser sysadmin | Suporte, software maduro, Linux RAID por baixo | 2022 | Sim, como heurística; a Synology passou a restringir discos de terceiros nos modelos 2025, depois recuou em parte; precisa conferir antes de comprar [C] |
| Drobo parou no tempo | Software limitado | 2022 | Sim; a empresa faliu em 2023 [C, precisa conferir] |
| ZeroTier pela simplicidade | Configurou tudo em 15 min | 2022 | Sim; Tailscale (WireGuard) é hoje a escolha mais comum [C] |
| WireGuard é o futuro das VPNs no Linux | Código menor, no kernel | 2022 | Sim |
| Plex tem a melhor interface; Jellyfin é a alternativa aberta | Apps de TV e celular | 2022 | Em parte: Plex passou a cobrar acesso remoto em 2025; Jellyfin ganhou espaço [C, precisa conferir detalhes] |
| Pirataria: "quem quer piratear vai piratear" | Avisos nunca funcionaram | 2022 | Opinião pessoal; a LLM não deve ajudar a automatizar pirataria [C] |
| Investimento de 30 mil reais foi mais do que precisava | Uso solo | 2022 | — |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Synology DS420j / DS1821+ (DSM) | NAS | Casa (j) / profissional (+) | — | Linux (mdadm, ext4/btrfs) | Atual (conferir modelos) |
| SHR (Synology Hybrid RAID) | RAID com discos de tamanhos diferentes | Synology | — | Synology | Atual |
| TrueNAS (ZFS) | NAS montado por você | Quem sabe administrar | Amadores | FreeBSD/Linux | Atual |
| Drobo | NAS antigo | — | — | — | Obsoleto |
| Seagate IronWolf | HD para NAS | NAS 24/7 | — | — | Atual |
| NVMe como cache | Acelerar arquivos frequentes | NAS com baias M.2 | — | — | Atual |
| Rede 10 GbE, Cat 6a, switch TP-Link 10G | Editar vídeo direto do NAS | Arquivos enormes | Uso comum (1 GbE basta) | — | Atual (2,5 GbE virou padrão em placas) [C] |
| Docker (bridge/host) | Isolar serviços | Sempre | — | Linux, Synology | Atual |
| Pi-hole + cloudflared | DNS com bloqueio e DoH | Rede doméstica | — | Docker | Atual |
| Plex / Jellyfin / Emby / Kodi | Media server | Acervo próprio | — | Docker | Atual |
| Radarr, Sonarr, Prowlarr | Automação de downloads | — | Conteúdo pirata | Docker | Atual |
| ZeroTier | VPN em malha | Acesso remoto simples | — | Todos | Atual |
| Tailscale / WireGuard | VPN moderna | Padrão recomendado | — | Todos; WireGuard no kernel Linux | Atual |
| OpenVPN | VPN clássica | Legado | Projetos novos | Todos | Atual, mas pesado |
| PPTP | VPN antiga | Nunca | Sempre | — | Obsoleto |
| NordVPN, ExpressVPN, Samsung Secure Wi-Fi | VPN comercial de saída | Wi-Fi público, trocar região | — | Todos | Atual |
| Hamachi (LogMeIn) | VPN para jogos | — | — | — | Histórico/nicho |
| VMware, VirtualBox | Máquinas virtuais | — | — | Todos | Atual |
| DaVinci Resolve | Edição de vídeo | — | — | Win/Mac/Linux | Atual |

## Receitas e comandos
Carregar o módulo TUN no Synology (como root, via SSH):
```sh
echo -e '#!/bin/sh -e \ninsmod /lib/modules/tun.ko' > /usr/local/etc/rc.d/tun.sh
chmod a+x /usr/local/etc/rc.d/tun.sh
/usr/local/etc/rc.d/tun.sh
ls /dev/net/tun
```
Subir o ZeroTier em Docker e entrar na rede:
```sh
docker run -d --name zt --restart=always --device=/dev/net/tun --net=host \
  --cap-add=NET_ADMIN --cap-add=SYS_ADMIN \
  -v /var/lib/zerotier-one:/var/lib/zerotier-one zerotier/zerotier-synology:latest
docker exec -it zt zerotier-cli join <ID_DA_REDE>
```
- Depois: instalar o app ZeroTier no PC e celular, entrar na mesma rede e autorizar cada aparelho no site. [A]
- Ver rotas no Windows: `route print -4`; ver interfaces: `ipconfig /all`. No Linux: `ip route`, `ip addr`. [A Windows · C Linux]
- Listar hardware PCI no Linux: `lspci`. [A]
- Em 2026, conferir se o Synology DSM atual mantém o caminho `/usr/local/etc/rc.d` e o pacote oficial do ZeroTier/Tailscale (há pacote Tailscale no Package Center). [C]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir NAS para a empresa e ninguém for sysadmin, ele escolheria Synology com discos de NAS, hot spare e ECC. [A]
- Se o PM pedir acesso remoto a um sistema interno, VPN em malha (ZeroTier/Tailscale), não abrir porta nem pagar plano de acesso remoto. [A/D]
- Se o PM quiser rodar vários apps web na mesma máquina, Docker em bridge com portas externas diferentes. [A]
- Se o PM pedir privacidade e menos anúncios na rede, Pi-hole + DoH. [A]
- Se o PM quiser VPN "do zero" para aprender, WireGuard. [A]
- Se alguém sugerir RAID só de SSD para acervo grande, ele diria que o custo não compensa. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o modelo mental de VPN (TUN + rotas + métrica), Docker bridge, priorizar recuperabilidade sobre preço.
- **Concordo em parte:** ZeroTier. Funciona, mas em 2026 Tailscale (ou Headscale, se quiser servidor próprio) é a escolha padrão: WireGuard por baixo, ACLs, app em tudo, pacote no Synology.
- **Concordo em parte:** "nunca digite senha em Wi-Fi público". Com HTTPS e HSTS quase universais, o risco é bem menor; a VPN continua útil, mas não é mais indispensável para tudo.
- **Discordo / alternativa:** rodar Pi-hole e media server no mesmo NAS do backup. Para empresa, separe: NAS só para arquivos e um mini-PC para serviços. Ganha isolamento; perde um aparelho a mais. (Ele mesmo diz isso para NAS de trabalho.)
- **Lembrete [C]:** NAS com RAID não é backup; mantenha cópia fora (ele faz backup no Glacier, cartão #121).

## Correções
| No original | Correto |
|---|---|
| 500 MB/s "é mais de 4000 gigabits" e benchmark "6000 ou 7000 gigabits" | Megabits (≈ 4 a 7 Gbps) |
| "Ryzen 9 5850" de 16 núcleos | O Ryzen de 16 núcleos dessa geração é o 5950X; modelo provavelmente trocado |
| Container em bridge fala com placa virtual "TAP" | O Docker usa pares veth ligados a uma bridge Linux; o conceito de ponte está certo [C] |
| Limite de 30 min das câmeras "por lei da Europa" | Era regra de tarifa de importação da UE para "filmadoras", não proibição; abolida em 2019 [C] |
| Diz que esconde o ID da rede ZeroTier, mas o comando mostra um ID completo | Trate IDs de rede como dado sensível e use placeholder [C] |

## Termos explicados para o PM
- **NAS:** um computador só para guardar arquivos na rede.
- **Hot spare:** disco reserva ligado que entra sozinho quando outro falha.
- **Cache NVMe:** SSD rápido que guarda os arquivos mais usados.
- **IOPS:** quantas operações pequenas por segundo o disco faz (onde SSD ganha).
- **Driver:** programa que ensina o sistema a falar com um hardware; pode até "mentir" que o hardware existe.
- **TUN / TAP:** placas de rede de mentira, criadas por software (camada 3 / camada 2).
- **Tabela de rotas:** lista que diz por qual "porta de saída" cada pacote vai; a métrica decide a prioridade.
- **VPN:** túnel criptografado que faz aparelhos distantes parecerem na mesma rede.
- **Client-to-site vs site-to-site:** um aparelho entrando numa rede / duas redes ligadas entre si.
- **Docker bridge vs host:** rede própria do container (com portas remapeadas) / usa a rede da máquina direto.
- **Pi-hole:** DNS caseiro que bloqueia domínios de anúncios e malware.

## Ligações
- [Akitando] #125 - Burlando Proxies e Firewalls: https://akitaonrails.com/2022/08/17/akitando-125-burlando-proxies-e-firewalls-introducao-a-redes-parte-5-ssh/
- [Akitando] #122 - Detecção e Correção de Erros: https://akitaonrails.com/2022/07/13/akitando-122-detecao-e-correcao-de-erros-introducao-a-redes-parte-2/
- Configurando meu NAS Synology com NFS no Linux (2025): https://akitaonrails.com/2025/04/17/configurando-meu-nas-synology-com-nfs-no-linux/
- Acessando meu Home Server com Domínio de Verdade (2025): https://akitaonrails.com/2025/09/09/acessando-meu-home-server-com-dominio-de-verdade/
