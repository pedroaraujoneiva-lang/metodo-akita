# Meu "Netflix Pessoal" com Docker Compose

- **Fonte:** https://akitaonrails.com/2024/04/03/meu-netflix-pessoal-com-docker-compose/ · repositório: https://github.com/akitaonrails/plex_home_server_docker
- **Data:** 03/04/2024 (texto atualizado depois: cita Seerr, NextDNS, túnel Cloudflare, ajustes de 2025) · **Tipo:** tutorial / relato de homelab
- **Situação em 2026:** Atual · o post foi revisado com lições recentes; a arquitetura (NAS + mini-PC com Docker Compose, serviços com interface web, aceleração de vídeo por hardware, camadas de proteção contra malware) segue válida. Ressalva: boa parte do fluxo (torrent, indexadores) serve para pirataria, que é ilegal; o próprio Akita diz isso.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Um servidor caseiro de mídia é uma composição de serviços pequenos em Docker Compose (pedir → buscar → baixar com proteção → organizar no NAS → legendas → assistir no Plex), e a regra de fundo é "o que não está sob meu controle físico não é meu".

## Quando a LLM deve consultar este cartão
- O PM quer montar um home server / homelab, NAS, servidor de mídia ou de arquivos.
- Escrever um docker-compose com vários serviços que conversam entre si e acessam GPU/hardware.
- Expor serviços de casa com segurança (VPN/túnel) ou bloquear anúncios na rede (DNS).
- Problemas de vídeo travando (transcoding, codecs, legendas PGS).
- Proteger downloads automáticos contra malware.

## Regras práticas
1. Separe armazenamento (NAS com RAID, cache NVMe, rede 10 Gbps) de processamento (um mini-PC/NUC com Linux simples rodando containers). [A]
2. Escolha hardware que você tem orçamento para comprar e se sente confortável em manter; não copie o setup de ninguém (um Raspberry Pi 5 pode bastar). [A]
3. Grandes volumes (50+ TB) e vídeo em alta qualidade ficam em rede local; nuvem para cópias parciais e backup frio (Amazon Glacier) contra incêndio. [A]
4. Cada serviço no seu container, todos na mesma rede do Compose: eles se acham pelo nome do serviço (`sonarr`, `flaresolverr`). Ajuste os caminhos de volume para a sua máquina; não copie e cole. [A]
5. Para codificar/transcodificar vídeo, passe a GPU ao container (`devices: /dev/dri`); sem isso tudo vai para a CPU e fica ordens de grandeza mais lento. NVENC (NVIDIA) = rápido e boa qualidade; Intel QSV = rápido, qualidade menor; CPU = melhor qualidade, lento. [A]
6. Entenda codec × container (formato de arquivo): H.265/AV1/AAC são codecs; MKV/MP4 são "envelopes". Remux = trocar de envelope sem recodificar. [A]
7. Vídeo engasgando no player: verifique transcoding (Direct Play só acontece se o aparelho suporta o codec e a resolução), aceleração por hardware ligada e legenda PGS (gráfica, força renderização pesada); troque por SRT. [A]
8. Bloqueie executáveis no momento do download (`*.exe, *.scr, *.bat, *.msi, *.lnk, ...` no cliente; `unwanted_extensions` no SABnzbd): o malware nunca chega ao disco. Filtro por nome não pega arquivo com nome "limpo". [A]
9. Coloque tamanho mínimo por qualidade (MB por minuto) para recusar "4K" de menos de 1 GB, que só pode ser golpe. Mantenha listas de termos proibidos e recuse áudio só dublado em outra língua (inclusive título em cirílico). [A]
10. Centralize a configuração num único lugar (Prowlarr gerencia todos os indexadores e sincroniza nos outros); configuração duplicada à mão vira fonte de problema. Menos fontes boas > muitas fontes ruins. [A]
11. Automatize a limpeza de tarefas presas (script diário via API que remove downloads parados há mais de 72 h e põe na blocklist), com cuidado para não apagar o que só está lento. [A]
12. Em ferramentas com perfis/padrões, confira se itens antigos receberam o perfil: o Bazarr ignora em silêncio tudo sem perfil de idioma (140 séries e 201 filmes no caso dele). Marcar como padrão só vale daqui para frente. [A]
13. Acesso de fora de casa: use VPN pronta (Tailscale, ZeroTier) ou túnel (Cloudflare) em vez de montar OpenVPN do zero; a maioria não mantém o que monta. [A]
14. DNS: um filtro na rede bloqueia anúncios/rastreadores/malware (Pi-hole local, ou NextDNS hospedado, sem manutenção e com DNS criptografado). [A]
15. Para ler credenciais de serviços externos, leia a documentação de cada provedor (ex.: OpenSubtitles pede nome de usuário, não e-mail, e bloqueia por 12 h). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "O que não tenho controle físico, não tenho" | Streaming apaga catálogo; nem tudo existe online | 2024–2025 | Princípio pessoal; coerente com outros posts (Gmail, Kindle) |
| Synology é das melhores marcas de NAS caseiro; TrueNAS/servidor próprio é demais para ele | Conforto de manutenção | 2024 | Em 2026 ele relata desastre no NAS (ver cartão) |
| Plex > Jellyfin para ele | Polimento, apps em todas as TVs, recursos "just works" | 2024 | Opinião; Jellyfin é a opção 100% aberta |
| NVENC é o melhor dos dois mundos para encoding | Qualidade + velocidade | 2024 | Sim |
| Tailscale/ZeroTier/Cloudflare Tunnel > OpenVPN feito à mão | Manutenção | 2024–2025 | Sim |
| NextDNS em vez de Pi-hole | Menos manutenção, DNS criptografado | 2025 | Opção válida (troca privacidade local por conveniência) [C] |
| Ripar seus próprios discos é o caminho legítimo | Propriedade da mídia | 2024 | Legalidade varia por país; quebrar DRM pode ser ilegal mesmo para uso pessoal [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Synology DS1821+ (NAS) | Armazenamento com RAID e cache | Casa/escritório com muito dado | Quem quer controle total (TrueNAS) | Rede local | Atual (ver cartão "Desastre no NAS") |
| Intel NUC + Ubuntu + Docker Compose | Host dos serviços | Homelab | — | Linux | Atual |
| Portainer | Painel visual do Docker | Olhar estado dos containers | Como fonte da verdade (use o YAML) [D] | Container | Atual |
| Watchtower | Atualizar imagens automaticamente | Homelab | Produção (atualização sem controle) [C] | Container | Projeto original pouco mantido [C, conferir] |
| MakeMKV + HandBrake | Ripar e recodificar discos | Discos próprios | — | Container (interface web) | Atual |
| qBittorrent, SABnzbd, Jackett, Prowlarr, FlareSolverr, Radarr, Sonarr, Lidarr, Bazarr, Seerr | Automação de mídia ("*arr") | — | Uso para pirataria é ilegal | Containers | Atuais |
| Plex / Jellyfin / Navidrome / Plexamp | Servir vídeo e música | Plex para polimento; Jellyfin para 100% aberto | — | Containers + apps | Atuais |
| Kaizoku + Kavita | Baixar/ler mangá | — | — | Containers | Kaizoku pouco maduro (ele mesmo diz) |
| Tailscale, ZeroTier, Cloudflare Tunnel | Acesso remoto | Sempre que expor serviços | Abrir portas no roteador | Todos | Atuais |
| Pi-hole / NextDNS | DNS com bloqueio | Rede da casa | — | Rede | Atuais |
| Amazon Glacier | Backup frio | Desastre (incêndio) | Acesso frequente (caro/lento para restaurar) [C] | Nuvem | Atual |

## Receitas e comandos
```yaml
# padrão de serviço com GPU e caminhos ajustáveis
  handbrake:
    image: jlesage/handbrake
    restart: unless-stopped
    ports: ["5801:5800"]
    volumes:
      - "/home/USUARIO/handbrake:/config:rw"
      - "/mnt/NAS/Videos/BluRay:/watch:rw"
      - "/mnt/NAS/Videos/BluRayOptimized:/output:rw"
    devices:
      - /dev/dri:/dev/dri          # aceleração de vídeo por hardware
```
```
# qBittorrent > Options > Downloads > Excluded file names
*.exe *.scr *.bat *.cmd *.msi *.lnk *.com *.vbs *.pif
# limpeza diária de fila presa (Sonarr/Radarr/Lidarr)
DELETE /api/v3/queue/{id}?removeFromClient=true&blocklist=true
```

## Como o Akita decidiria (heurísticas)
- Se o PM quiser guardar arquivos importantes, ele manteria cópia física sob controle próprio + nuvem como cópia extra. [A]
- Se o PM pedir um serviço caseiro, ele montaria em Docker Compose, um serviço por container, com volumes explícitos. [A]
- Se algo baixado automaticamente entrar no sistema, ele colocaria barreiras na entrada (extensões, tamanho mínimo), não só depois. [A]
- Se o PM quiser acessar de fora, ele usaria Tailscale/túnel, não porta aberta. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** arquitetura, defesa em camadas na entrada, centralizar configuração, VPN pronta, GPU no container.
- **Concordo em parte:** usar `:latest` + Watchtower em tudo. É prático em casa, mas atualizações automáticas podem quebrar serviços sem aviso; fixar versões e atualizar de propósito é mais previsível (o próprio Akita recomenda fixar versões em projetos, no #139). [C]
- **Discordo / alternativa:** a LLM não deve ajudar a montar a parte de pirataria. Para o PM, a parte útil e legal é: NAS, backup, Plex/Jellyfin com mídia própria, Docker Compose, VPN e DNS. [C]

## Correções
| No original | Correto |
|---|---|
| "AMD EPYC ThreadRipper" | EPYC (servidor) e Threadripper (workstation) são linhas diferentes da AMD [C] |
| "Flaresolvrr" | FlareSolverr |
| "mesma VLAN" do Docker Compose | É a mesma rede (bridge) do Compose, não uma VLAN [C] |
| "alta qualidae", "downloas", "hablitado" | qualidade, downloads, habilitado |

## Termos explicados para o PM
- **Homelab:** servidor caseiro para hospedar serviços próprios.
- **Transcoding:** converter o vídeo em tempo real para o formato que o aparelho consegue tocar.
- **Direct Play:** o aparelho toca o arquivo como está, sem conversão.
- **Remux:** trocar o "envelope" do vídeo sem recodificar (sem perda).
- **Indexador:** "Google" de onde se acham arquivos para baixar.
- **VPN/túnel:** caminho seguro para acessar a rede de casa de fora.
- **DNS filtrado:** "lista telefônica" da internet que se recusa a achar sites de anúncio e malware.

## Ligações
- [Akitando #139] Entendendo Como Containers Funcionam (2023)
- [Akitando #99] Quebrei 3 HDs (2021)
- Instalando Grafana no meu Home Server (2025)
- Desastre no meu NAS! Como quase perdi 90 TB de dados (2026)
- Removendo DRM de ebooks de Kindle em 2026 (2026)
