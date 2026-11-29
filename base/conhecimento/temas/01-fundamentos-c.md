# Tema 01 · Fundamentos (lote C): redes, Linux por dentro, performance web, bancos de dados, homelab, quântica e censura

> Lote `01-fundamentos-c`: 15 posts, de jul/2022 a ago/2026. Núcleo: a minissérie "Introdução a Redes" do Akitando (#121 a #126), boot do Linux (#127), otimização de apps web (#133), bancos de dados (#143), três posts práticos de homelab (2025), dois de computação quântica (2026) e um guia de VPN contra censura (2026).
> Marcação: [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento do catalogador.
> Os cartões ficam em `../posts/`. Nomes abreviados abaixo (ex.: `#123` = `2022-07-23-akitando-123-...md`).

## 1. Mapa do tema

| Subtema | Posts |
|---|---|
| Camada física e sinais (bits vs bytes, modulação, Wi-Fi, 5G, cabos, comutação de pacotes) | #121 |
| Integridade de dados (bit flip, Hamming, Reed-Solomon, checksums, hashes, Base64, RAID, scrubbing) | #122; complementos em #143, NFS 2025 |
| Rede local e internet (OSI vs TCP/IP, IP, máscara, ARP, DHCP, DNS, NAT/CGNAT, IPv6) | #123; retomado em #126, #794 |
| Sockets, portas, cliente/servidor, HTTP, TLS, "Big Loop" | #124; base para #125, #133 |
| Segurança de rede e de código (injeção, sanitização, firewall, proxy, túneis SSH) | #125; ecos em #126, home server 2025, #794 |
| VPN, rede virtual, Docker networking, Pi-hole/DoH | #126, home server 2025, #794 |
| Armazenamento e NAS (RAID, Synology, SMB vs NFS, snapshots, backup 3-2-1) | #122, #126, NFS 2025, home server 2025 |
| Linux por dentro (boot UEFI→GRUB→kernel→initramfs→systemd, mount, /proc, /dev, dd) | #127; prática em NFS 2025 e home server 2025 |
| Arquitetura e performance de apps web (proxy reverso, processos, pool, cache, réplicas, filas, APM, CDN) | #133; aprofundado em #143 |
| Bancos de dados (dBase → SQLite → cliente-servidor → NoSQL, árvores B, ACID, CAP, sharding, custo de nuvem) | #143 |
| Exposição de serviços caseiros (Cloudflare Tunnel, domínio, macvlan) | home server 2025 |
| Computação quântica e criptografia pós-quântica | Majorana/Shor 2026, paper Google 2026 |
| Censura, VPN própria, ofuscação, servidor reproduzível com IA | #794 (guia 2026) |
| Curadoria de aprendizado (canais de YouTube) | YouTube 2025 |

## 2. Princípios recorrentes

1. **Entenda a camada de baixo antes de escolher ou depurar.** Redes para entender Docker e web (#121, #123, #124); árvores B e disco para entender banco (#143); boot para consertar Linux (#127); "tudo que você não sabe como funciona vira superstição" (#143). [A]
2. **Nada é infinito: calcule os limites.** Bits ÷ 8 e dias de upload (#121); req/s por processo, conexões = máquinas × processos × pool (#133); teto fixo de memória por relatório (#143); qubits lógicos necessários vs existentes (paper Google 2026). [A]
3. **Tudo é troca (trade-off).** RAID-0 vs RAID-1 (#122); índice acelera leitura e atrasa escrita (#143); ACID vs velocidade, CAP (#133, #143); NAS pronto caro vs TrueNAS barato e arriscado (#126); VPN custa latência (#126); controle vs conveniência (home server 2025, #794). [A]
4. **Não confie em ninguém; trate tudo como suspeito.** Hub vs switch, provedor vê tudo (#123); input do usuário é "material radioativo" (#125); firewall deny-by-default (#125, #794); nuvem não é garantia (NFS 2025); VPN não é anonimato (#794). [A]
5. **Redundância e reversibilidade antes de mexer.** RAID + scrubbing (#122); hot spare e ECC (#126); 3-2-1, snapshots Btrfs antes de `chown` em massa (NFS 2025); kernel anterior no GRUB (#127); backup criptografado da config da VPN e playbook reproduzível (#794). [A]
6. **Medir antes de otimizar; atacar os 20% que causam 80%.** APM em produção, média engana (#133, #143). [A]
7. **Ganhos de ordem de grandeza vêm de arquitetura, não de trocar linguagem.** Cache e filas dão 5-10x; trocar framework dá 5-10% (#133); um `UPDATE` no servidor em vez de loop no cliente dá centenas de vezes (#143). [A]
8. **Fundação vale mais que ferramenta.** As primitivas de socket são iguais em toda linguagem (#124); Tanenbaum para redes (#123); canais de fundamentos (YouTube 2025). [A]
9. **Separe papéis e reduza superfície.** Proxy reverso na frente do app (#133); NAS só para NAS, serviços em outra máquina (home server 2025); VPS da VPN só para VPN (#794). [A]
10. **Leia a fonte e calibre o hype.** Tutoriais simplificam (#143); influencer não conhece seu cenário (#143); press release ≠ paper (Majorana 2026); valor em risco ≠ perda esperada (paper Google 2026). [A]

## 3. Heurísticas de decisão ("Se o PM pedir X → o Akita tende a Y")

### Rede, internet e conectividade
- **Estimar quanto tempo leva subir/baixar dados (backup, migração)** → converter Mbps em MB/s (÷ 8), calcular pelo upload real e somar folga; 15 TB a 150 Mbps ≈ 10 dias. (#121)
- **"Precisamos de internet mais rápida?"** → perguntar o uso; streaming/navegação cabem em 100 Mbps; 1 Gbps na LAN sobra. (#121)
- **Qual cabo/rede para o escritório** → Cat 6, gigabit; 10 GbE só para arquivos enormes (vídeo); conferir que placa, cabo e switch sustentam a mesma velocidade. (#121, #126)
- **Modem/roteador do provedor** → para uso pesado, modem em modo bridge + roteador próprio. (#121, #123)
- **Deixar NAS/impressora sempre no mesmo endereço** → reserva de IP no DHCP pelo MAC. (#123)
- **Privacidade na navegação da empresa/casa** → trocar DNS do provedor por 1.1.1.1/8.8.8.8, DoH, Pi-hole local. (#123, #126)
- **Rede compartilhada com terceiros** → switch, nunca hub; rede de convidados isolada (VLAN). (#123, home server 2025)
- **App com chamada de voz/vídeo/jogo entre usuários** → contar com NAT dos dois lados: ICE/STUN/TURN (WebRTC) ou servidor intermediário. (#123)
- **Por que vários usuários aparecem com o mesmo IP?** → NAT/CGNAT/proxy; identificar por login/cookie, nunca por IP. (#123, #125)
- **Suportar IPv6?** → sim, em pilha dupla; e testar vazamento IPv6 em VPN. (#123, #794)

### Servidores, deploy e segurança
- **"Só roda na minha máquina, ninguém da rede acessa"** → o app está em `localhost`; em servidor usar `0.0.0.0`, atrás de proxy. (#124)
- **Colocar app no ar** → NGINX (ou similar) na frente com HTTPS, vários processos (núcleos − 1), nunca `sudo` na porta 80. (#133)
- **Funcionalidade que chama programa do sistema com texto do usuário** → sanitizar/validar na fronteira; preferir chamar sem shell, com argumentos separados [C]. (#125)
- **Transferir arquivos com servidor** → SSH/SFTP; nunca Telnet/FTP. (#124)
- **Mostrar protótipo local para alguém de fora** → túnel (SSH `-R` para VPS em 2022; Cloudflare Tunnel em 2025). (#125, home server 2025)
- **Acessar banco ou serviço interno por um servidor intermediário** → túnel SSH local forwarding (`-L`). (#125)
- **Firewall do servidor** → negar tudo, liberar só 80/443 (e SSH/porta da VPN); lembrar que saída aberta permite furar de dentro. (#125, #794)
- **Servidor Linux não sobe depois de update** → GRUB, kernel anterior, modo texto/multi-user, `systemctl status`, `dmesg`; snapshots Btrfs se houver. Reinstalar é último recurso. (#127, NFS 2025)
- **Programa que precisa subir com o servidor** → serviço systemd (`enable --now`). (#127, home server 2025)
- **Desligar/reiniciar** → sempre gracioso, nunca no botão. (#127)
- **Painel administrativo (VPN, Portainer etc.)** → nunca exposto; acesso por túnel SSH; senha forte única. (#794, home server 2025)
- **Comando longo por SSH** → `nohup ... &` com log. (NFS 2025)

### Acesso remoto e VPN
- **Funcionário/PM precisa acessar sistema interno de fora** → 2022: VPN em malha (ZeroTier; Tailscale/WireGuard citados); 2025: Cloudflare Tunnel com domínio próprio, sem abrir portas. (#126, home server 2025)
- **"Precisamos de VPN"** → definir a ameaça: comercial séria (Proton/Mullvad) para privacidade básica; WireGuard próprio em VPS europeu barato contra bloqueio por IP; ofuscação (AmneziaWG, VLESS+Reality) contra DPI. Lembrar que VPN não é anonimato. (#794)
- **Montar VPN para aprender** → fazer na mão com WireGuard (lição de casa de 2022); em 2026, pode delegar a um agente de IA, mas com requisitos explícitos e playbook reproduzível. (#126, #794)
- **Wi-Fi público** → VPN ligada para coisas sensíveis. (#126)

### Armazenamento, backup e NAS
- **Servidor de arquivos com 2 discos** → RAID-1; RAID-0 só para dados descartáveis. (#122)
- **NAS para empresa sem sysadmin** → Synology (Linux + Btrfs), discos de NAS, hot spare, ECC; não TrueNAS para amadores. (#126, NFS 2025)
- **Backup** → 3-2-1, cópia off-site criptografada (Glacier), mídia fria durável, scrubbing periódico; nuvem não é backup único. (#122, NFS 2025)
- **Pasta de rede para código com Git em Linux** → NFS com UID/GID alinhados, não SMB. (NFS 2025)
- **Rodar outros apps no NAS** → evitar em ambiente de trabalho; separar num mini-PC. (#126, home server 2025)
- **Verificar arquivo baixado/transferido** → hash publicado (SHA-256 [C]). (#122)

### Arquitetura web e performance
- **"O sistema está lento, vamos reescrever em outra linguagem"** → medir com APM, achar os ofensores, aplicar cache/fila/índice; reescrever dá pouco. (#133)
- **Página igual para todos (home, catálogo)** → cache compartilhado (Memcached/Redis) com expiração. (#133)
- **Integração com pagamento, ERP, nota fiscal, e-mail** → nunca dentro da requisição; fila + worker + aviso posterior ao usuário. (#133)
- **Black Friday / campanha** → calcular req/s, processos, conexões do banco, plano; fila de espera na frente; pgbouncer como paliativo. (#133)
- **Relatório gerencial pesado** → réplica de leitura + streaming com teto de memória. (#133, #143)
- **Imagens e assets** → CDN via helpers do framework, nunca URL fixa. (#133)
- **Qual plano de banco contratar** → olhar o limite de conexões, não só o espaço. (#133)

### Banco de dados
- **Qual banco usar?** → Postgres/MariaDB gerenciado + Redis + fila resolve 90%; Firebase para protótipo; SQLite para app local/dispositivo; NoSQL distribuído só com Big Data real ("você não é o Netflix"). (#143, #133)
- **"NoSQL porque relacional não escala"** → réplicas de leitura e cache resolvem para não-unicórnios. (#133, #143)
- **Atualizar milhares de registros** → um único comando SQL no servidor; loop no cliente é sinal de erro. (#143)
- **Validar dados** → constraints no banco + validação no modelo + no front, com testes. (#143)
- **ID na URL** → identificador aleatório + verificação de autorização. (#143)
- **Dados antigos pesando** → arquivar (mover, não apagar), reter backup por 5+ anos. (#143)
- **Banco gerenciado NoSQL (DynamoDB/Firebase/Atlas)** → calcular custo no cenário de sucesso e definir bem a chave de partição. (#143)

### Tecnologia emergente e leitura de notícias
- **"Devemos usar/nos preparar para computação quântica?"** → sem caso para software comum; quântico acelera só problemas com estrutura (Shor, simulação química). (Majorana 2026)
- **Risco quântico para a criptografia do sistema** → teorema de Mosca; migração em camadas e híbrida; nada de pânico nem desprezo. (paper Google 2026)
- **Manchete bombástica de tecnologia** → ler o paper, conferir revisão por pares e reprodução, usar várias LLMs para criticar e confirmar fora. (Majorana 2026, paper Google 2026)
- **Indicar material para o PM aprender fundamentos** → Ben Eater, 3Blue1Brown, javidx9, Tanenbaum. (YouTube 2025, #123)

## 4. Tecnologias: o que recomenda e o que evita (com datas)

| Área | Recomenda | Evita / desaconselha | Fonte e data |
|---|---|---|---|
| Rede doméstica | Cabo Cat 6; roteador próprio; switch; Pi-hole + DoH; 1.1.1.1 | Hub; DNS do provedor; roteador combo para uso pesado | #121, #123, #126 (2022) |
| Acesso remoto | SSH/SFTP; túneis SSH; ZeroTier (2022); Cloudflare Tunnel (2025); WireGuard/wg-easy (2026) | Telnet, FTP, PPTP; abrir portas no roteador | #124, #125, #126, home server, #794 |
| VPN comercial | "Qualquer uma serve", usava NordVPN (2022) → ProtonVPN e Mullvad (2026) | NordVPN e similares para privacidade (2026) | #126, #794 |
| VPS | DigitalOcean (2022); Hetzner, OVH, Scaleway, Contabo, Vultr (2026) | Grandes nuvens e provedores brasileiros para VPN pessoal (2026) | #125, #794 |
| NAS e discos | Synology + discos de NAS + ECC + hot spare; Btrfs com snapshots; M-Disc; Glacier | RAID-0 para dados importantes; SD card e SSD barato de marketplace; TrueNAS para amador | #122, #126, #143, NFS 2025 |
| Compartilhamento | NFS para Linux, SMB para Windows | SMB para código com Git em Linux | NFS 2025 |
| Linux | systemd; GRUB; Timeshift; Ubuntu LTS em servidor; Arch/Manjaro/Omarchy no desktop | Reset forçado; apagar partições EFI/recuperação | #127, NFS 2025, home server 2025 |
| Web em produção | NGINX/HAProxy; múltiplos processos; Memcached/Redis; RabbitMQ/SQS/Kafka; New Relic; CDN; Heroku para começar (2022) | Servidor do framework exposto; fila em tabela do banco; otimização no chute | #133 (2022) |
| Banco de dados | Postgres/MariaDB (RDS); SQLite local; Redis; Firebase só protótipo; Protobuf entre serviços | NoSQL por hype; loops no cliente; `SELECT *`; IDs sequenciais públicos; DBF/xBase em projeto novo | #143 (2023) |
| Media server | Plex (2022 e 2025), Jellyfin como alternativa | — | #126, NFS 2025, home server 2025 |
| Segurança pessoal | Bitwarden/1Password; Defender + Malwarebytes; senhas únicas | Reusar senha; endereço cripto reusado | home server 2025, NFS 2025, paper Google 2026 |

## 5. Evolução das opiniões (datas e fontes)

- **Fazer na mão → delegar à IA com requisitos.** 2022: "monte uma VPN com WireGuard ou SSH na mão; a documentação e a tentativa e erro valem mais que curso" (#126). Abr/2025: "não vou ensinar SSH, tem ChatGPT pra isso" (NFS 2025). Ago/2026: entregou o SSH do VPS a um agente de IA, que gerou playbook Ansible; ensina a escrever requisitos para a IA (#794). O valor de entender a fundação continua; muda quem digita os comandos.
- **VPN comercial:** 2022 usava NordVPN e dizia "qualquer um serve" (#126) → 2026 recomenda ProtonVPN e Mullvad e põe NordVPN abaixo, por privacidade (#794).
- **Acesso remoto ao homelab:** ZeroTier (2022, #126) → Cloudflare Tunnel com domínio próprio (2025) → WireGuard próprio para fugir de censura (2026). Cada um para um problema diferente.
- **Onde rodar serviços caseiros:** Raspberry Pi (antes de 2022) → containers no próprio NAS, "num NAS caseiro tudo bem" (2022, #126) → mini-PC separado, "prefiro não arriscar meus dados" (2025, home server).
- **Sistema de arquivos:** 2022 sugere tentar ZFS na instalação do Ubuntu (#127) → 2025 prefere Btrfs, "quase tão flexível e mais fácil que ZFS", em NAS e PC (NFS 2025).
- **Compartilhamento de rede:** SMB "plug and play" em tudo → NFS no Linux para preservar permissões (2025).
- **Rede doméstica:** TP-Link Archer C6 e cabo Cat 5e (2022, #123) → rede 10 GbE e Cat 6a (2022, #126) → roteador Wi-Fi 7 (2025).
- **Computação quântica:** cética e didática desde 2019 (#66, citado) e mantida em 2026: avanço de materiais real, qubit topológico não demonstrado; ameaça à criptografia real, data incerta (2026).

## 6. Contradições e tensões

- **Sanitizar só na fronteira vs validar três vezes.** #125 (2022): validar apenas onde entra dado do usuário; "programação defensiva em excesso é amadorismo". #143 (2023): repetir validações no banco, no modelo e no front-end, "lave as mãos de novo". Conciliação [D]: as três camadas são fronteiras diferentes (UI, API, armazenamento); o que ele condena é checar de novo em toda função interna.
- **NAS de trabalho não roda outros apps vs fazer isso em casa** (#126), resolvido depois separando num mini-PC (2025).
- **"Odeio depender dos outros" vs Cloudflare Tunnel e Glacier.** Home server 2025 e NFS 2025 pregam controle total, mas usam serviços de terceiros; ele compensa com redundância (várias cópias, várias nuvens). O túnel da Cloudflare, porém, é dependência única e a Cloudflare vê o tráfego [C].
- **Nunca usar banco como fila** (#133) vs a prática atual do Rails 8 (Solid Queue no banco) [C]. Não há post do lote revendo isso.
- **Potências de 2 "sempre"** (#121) vs padrão decimal oficial em taxas de rede e discos [C].
- **Wi-Fi público: "nunca digite senha sem VPN"** (#126, 2022) vs 2026: VPN não é anonimato e deve ser ligada "quando necessário" (#794). Dentro do próprio #794: VPN sob demanda vs kill switch sempre ligado.
- **Governos são os últimos a adotar coisas novas** (#123, sobre IPv6) vs Estado brasileiro rápido em montar infraestrutura de bloqueio (#794). Não é contradição lógica, mas mostra a mudança de foco: de inércia a ameaça.
- **JSON é ineficiente; use binário entre serviços** (#143) vs a prática comum de APIs JSON nos próprios exemplos (#124, #133). Vale como regra de performance, não como padrão para todo projeto [D].

## 7. O que está datado (e o substituto)

| Ideia / item | Por que envelheceu | Substituto em 2026 |
|---|---|---|
| MD5/SHA-1 para verificar downloads (#122) | Quebrados para segurança | SHA-256 ou assinatura (GPG/minisign) [C] |
| Heroku como ponto de partida e calculadora de dynos (#133) | Perdeu espaço e preço | Render, Fly.io, Railway, Kamal em VPS (mesma conta de processos × pool) [C] |
| ingress-nginx no Kubernetes (#133) | Projeto aposentado (precisa conferir) | Gateway API / outros controladores [C] |
| Drobo (#126) | Empresa faliu (precisa conferir) | Synology, TrueNAS, Unraid |
| ZeroTier como escolha principal (#126) | Mercado migrou | Tailscale/Headscale, WireGuard, Cloudflare Tunnel [C] |
| Telnet/FTP/Usenet/Gopher (#124) | Sem criptografia | SSH/SFTP, HTTPS |
| PPTP (#126) | Inseguro | WireGuard |
| Ubuntu 22.04 nos tutoriais (#127, home server 2025) | LTS anterior | Ubuntu 24.04 (e 26.04) [C] |
| Instalador Calamares no Ubuntu (#127) | Nunca foi o do Ubuntu | Instalador próprio do Ubuntu [C] |
| wg-easy com `WG_HOST`/`PASSWORD_HASH` (#794) | Mudou na v15 | Configuração pela documentação da versão atual [C] |
| "Não use SQLite como servidor" (#143) | SQLite em produção web cresceu | SQLite + WAL + backup contínuo para apps pequenos de um servidor [C] |
| "Tabela do banco nunca deve ser fila" (#133) | Rails 8 adotou Solid Queue | Fila no banco para volume pequeno/médio; serviço dedicado em escala [C] |
| Números de mercado (Wi-Fi 6, 4G/5G, planos de 300 Mbps) (#121) | Wi-Fi 7 e fibra de 1 Gbps comuns | Mesma lógica, números novos [C] |

## 8. Índice

| Data | Título | URL | Cartão | Situação |
|---|---|---|---|---|
| 01/07/2022 | [Akitando] #121 - Introdução a Redes: Como Dados viram Ondas? Parte 1 | https://akitaonrails.com/2022/07/01/akitando-121-entendendo-transferencia-de-sinais-digitais-introducao-a-redes-parte-1/ | Completo | Atemporal |
| 13/07/2022 | [Akitando] #122 - Detecção e Correção de Erros, Parte 2 | https://akitaonrails.com/2022/07/13/akitando-122-detecao-e-correcao-de-erros-introducao-a-redes-parte-2/ | Completo | Atemporal |
| 23/07/2022 | [Akitando] #123 - Como sua Internet Funciona, Parte 3 | https://akitaonrails.com/2022/07/23/akitando-123-como-sua-internet-funciona-introducao-a-redes-parte-3/ | Completo | Atemporal |
| 04/08/2022 | [Akitando] #124 - Como Funciona Sockets, Cliente, Servidor e a Web? Parte 4 | https://akitaonrails.com/2022/08/04/akitando-124-como-funciona-sockets-cliente-servidor-e-a-web-introducao-a-redes-parte-4/ | Completo | Atemporal |
| 17/08/2022 | [Akitando] #125 - Burlando Proxies e Firewalls, Parte 5 - SSH | https://akitaonrails.com/2022/08/17/akitando-125-burlando-proxies-e-firewalls-introducao-a-redes-parte-5-ssh/ | Completo | Atemporal |
| 29/08/2022 | [Akitando] #126 - Criando uma Rede Segura, Parte 6 - VPN e NAS | https://akitaonrails.com/2022/08/29/akitando-126-criando-uma-rede-segura-introducao-a-redes-parte-6-vpn-e-nas/ | Completo | Atual (catálogo: Atemporal) |
| 12/09/2022 | [Akitando] #127 - Como Funciona o Boot de um Linux? O que tem num LiveCD? | https://akitaonrails.com/2022/09/12/akitando-127-como-funciona-o-boot-de-um-linux-o-que-tem-num-livecd/ | Completo | Atemporal |
| 12/12/2022 | [Akitando] #133 - Tornando sua App Web Mais Rápida! 4 Técnicas de Otimização | https://akitaonrails.com/2022/12/12/akitando-133-tornando-sua-app-web-mais-rapida-4-tecnicas-de-otimizacao/ | Completo | Atemporal |
| 22/07/2023 | [Akitando] #143 - Discutindo sobre Banco de Dados - Dos primórdios a Big Data | https://akitaonrails.com/2023/07/22/akitando-143-discutindo-sobre-banco-de-dados-dos-primordios-a-big-data/ | Completo | Atemporal |
| 17/04/2025 | Configurando meu NAS Synology com NFS no Linux | https://akitaonrails.com/2025/04/17/configurando-meu-nas-synology-com-nfs-no-linux/ | Completo | Atual |
| 19/05/2025 | História da Computação e Retro Dev no YouTube | https://akitaonrails.com/2025/05/19/historia-da-computacao-e-retro-dev-no-youtube/ | Curto | Atual |
| 09/09/2025 | Acessando meu Home Server com Domínio de Verdade | https://akitaonrails.com/2025/09/09/acessando-meu-home-server-com-dominio-de-verdade/ | Completo | Atual |
| 12/07/2026 | Notícias Quânticas: Majorana 2 e entendendo Shor | https://akitaonrails.com/2026/07/12/noticias-quanticas-majorana-2-e-entendendo-shor/ | Completo | Atual |
| 16/08/2026 | O que significa o Paper do Google sobre Vulnerabilidade Quântica | https://akitaonrails.com/2026/08/16/o-que-significa-o-paper-do-google-sobre-vulnerabilidade-quantica/ | Completo | Atual |
| 19/08/2026 | Guia de Sobrevivência para uma Internet Censurada | https://akitaonrails.com/2026/08/19/guia-de-sobrevivencia-para-uma-internet-censurada/ | Completo | Atual |
