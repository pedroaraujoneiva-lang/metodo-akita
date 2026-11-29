# Omarchy no Thinkpad T14 Gen 6: Mini-Review e Setup Completo

- **Fonte:** https://akitaonrails.com/2026/04/18/omarchy-no-thinkpad-t14-gen-6/
- **Data:** 18/04/2026 · **Tipo:** tutorial + review de hardware
- **Situação em 2026:** Atual · receitas de notebook Linux (Tailscale, hardening de Wi-Fi, TLP, dotfiles em Git) válidas; detalhes de hardware são do modelo de 2025/2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Um notebook barato e resistente com Omarchy vira "companion" do desktop (SSH via Tailscale, Claude Code remoto, NAS); configuração versionada em Git torna o hardware commodity, e o hardening de Wi-Fi público vira ritual de setup.

## Quando a LLM deve consultar este cartão
- Escolher notebook para Linux ou para desenvolvimento.
- Acessar máquina de casa/escritório remotamente com segurança.
- Endurecer (harden) um notebook para redes públicas.
- Decidir entre Mac e Linux para desenvolvimento.

## Regras práticas
1. Para acessar sua máquina de fora, use VPN mesh (Tailscale, baseado em WireGuard) em vez de abrir a porta 22 na internet; Cloudflare Tunnel/Zero Trust quando precisar expor serviços a terceiros. [A]
2. Hardening de Wi-Fi público: MAC aleatório na varredura e estável por rede, IPv6 com privacidade, desligar LLMNR/mDNS/avahi, firewall negando entrada (UFW), nenhum serviço escutando. [A]
3. Mantenha a configuração (dotfiles, scripts) num repositório Git; reinstalar vira uma sequência curta de passos. "Notebook é commodity, config é minha." [A]
4. Segredos em arquivo separado, ignorado pelo Git e com permissão 600. [A]
5. Antes de comprar notebook para Linux, consulte a ArchWiki do modelo; não compre modelo recém-lançado, espere 6–12 meses. [A]
6. Não compre hardware caro (Mac Studio) para rodar LLM local "no lugar do Claude": para programação complexa, os modelos que cabem não chegam lá; teste antes. [A]
7. Use uma distribuição com bons padrões (Omarchy) em vez de montar tudo do zero; customize por cima. [A]
8. Para configurar a máquina nova, use o agente como na migração do servidor e documente conforme faz. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Linux nativo é melhor que macOS para dev | Ferramentas de primeira, AUR | Opinião, abr/2026 | Opinião pessoal |
| Hardware local caro para LLM é hobby, não produção | Benchmarks dele | abr/2026 | Sim, para código complexo |
| Tailscale grátis basta para uso pessoal | Peer-to-peer, 100 dispositivos | abr/2026 | Sim |
| Omarchy tem documentação excelente | Manual oficial | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Omarchy (Arch + Hyprland) | Desktop Linux pronto | Quem quer Arch com bons padrões | Quem quer estabilidade conservadora | Linux | Atual |
| Tailscale (`tailscale up --ssh`) | VPN mesh / SSH remoto | Acesso pessoal | Expor serviço público | Todos | Atual |
| Cloudflare Tunnel, headscale, WireGuard | Alternativas de acesso | Casos específicos | — | — | Atual |
| UFW, NetworkManager, systemd-resolved | Hardening | Notebook em rede pública | — | Linux | Atual |
| TLP, fwupd, libfprint, fcitx5 | Energia, firmware, digital, teclado | Notebook | — | Linux | Atual |
| Atuin self-hosted | Histórico de shell sincronizado e cifrado | — | — | — | Atual |
| Snapper/Btrfs | Snapshots | — | — | Linux | Atual |

## Receitas e comandos
- `sudo pacman -S tailscale; sudo systemctl enable --now tailscaled; sudo tailscale up --ssh`. [A]
- `/etc/NetworkManager/conf.d/00-macrandomize.conf`: `wifi.scan-rand-mac-address=yes`, `wifi.cloned-mac-address=stable`, `ipv6.ip6-privacy=2`, `ipv6.addr-gen-mode=stable-privacy`. [A]
- `/etc/systemd/resolved.conf.d/hardening.conf`: `LLMNR=no`, `MulticastDNS=no`; `systemctl disable --now avahi-daemon.service avahi-daemon.socket`. [A]
- `ufw default deny incoming; ufw default allow outgoing; ufw --force enable`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM precisar acessar um computador do escritório de casa, Tailscale, nunca porta aberta. [A]
- Se o PM perguntar qual notebook comprar para desenvolver, ele perguntaria o uso (companion, jogo, criação) e checaria suporte Linux antes. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** VPN mesh, hardening, config em Git.
- **Concordo em parte:** "Linux > Mac" depende do trabalho; quem faz iOS ou depende de apps da Apple precisa de Mac. [C]
- **Discordo / alternativa:** Arch rolling num notebook de trabalho crítico exige disciplina de snapshots; Fedora pode ser mais tranquilo para quem não quer manutenção. [C]

## Termos explicados para o PM
- **VPN mesh:** rede privada entre seus aparelhos, como se todos estivessem no mesmo escritório.
- **Hardening:** fechar portas e reduzir o que o computador "anuncia" na rede.
- **Dotfiles:** arquivos de configuração pessoais.
- **mDNS/LLMNR:** recursos que anunciam o nome do computador na rede local.

## Ligações
- Migrando meu Home Server com Claude Code: https://akitaonrails.com/2026/03/31/migrando-meu-home-server-com-claude-code/
- NW-Omarchy (X11): https://akitaonrails.com/2026/05/01/omarchy-no-xlibre/
