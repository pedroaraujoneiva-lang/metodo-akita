# Tema 08 (b): Linux, hardware, web e infraestrutura

Lote de 39 posts (2020–2026): teclados e ergonomia, arquitetura de computadores e emulação, armazenamento/NAS/backup, deploy web e containers, distros Linux e ambiente de desenvolvimento (WSL → Omarchy), GPUs, e dois ensaios de opinião. Cartões em `../posts/`. Marcação: [A] o Akita diz · [D] deduzido · [C] complemento.

## 1. Mapa do tema

| Subtema | Posts (cartões) |
|---|---|
| Teclados e ergonomia | Akitando #78, #79 (2020) · #115 (2022) · Meus Teclados Modernos Favoritos (2024) |
| Arquitetura de computadores, CPU/GPU, emulação | #81 Super Mario (2020) · #89 Videogames e Emuladores (2020) · #98 CPUs e GPUs (2021) · A Volta da Intel: ARM64 vs x86-64 (2026) |
| Retrogaming | #89 · Tudo sobre Retro-Gaming (2025) · Consertei jogos de corrida com IA (2026) · #134 (Batocera) |
| Armazenamento, NAS, backup | #99 Quebrei 3 HDs (2021) · Netflix Pessoal (2024) · Backup de Gmail pra Maildir (2026) · Desastre no meu NAS (2026) · Sempre BTRFS (2026) · Kindle DRM (2026, preservação) |
| Deploy web, PaaS, containers, monitoramento | #112 Heroku (2022) · #139 Containers (2023) · Netflix Pessoal (2024) · Grafana no Home Server (2025) · Meu Novo Blog (2025) · Contribuir no blog com Docker (2025) |
| Distros e conceitos de Linux | #114 Arch + WSL2 (2022) · #128 Slackware/pacotes (2022) · #129 Gentoo (2022) · #134 Top 3 Distros (2022) · Omarchy Indicado pra Iniciantes? (2025) |
| Ambiente de desenvolvimento (editor, shell, versões) | #114 · Omakub pra Manjaro (2024) · Omarchy 2.0: Instalação, ISO, LazyVim/LazyExtras, Básico de LazyVim, Mise, ZSH, TUIs (2025) · No Sleep on Copy (2025) |
| GPUs no Linux (NVIDIA, Wayland, passthrough) | #98 · NVIDIA e Wayland - Passthrough (2025) · Omarchy 3 Dual GPUs (2026) |
| Ensaio de opinião / comunidade | Códigos de Conduta (2026) · trechos de #112 (Estado × privado) |
| Fonte com problema | #105 Setup de Gravação/Codecs (transcrição trocada no blog) |

## 2. Princípios recorrentes

1. **Entenda a camada de baixo antes de escolher a ferramenta.** Pacotes são "zipões" com metadados ([#128](../posts/2022-09-25-akitando-128-entendendo-pacotes-com-slackware-deb-apt-tarbal.md)); container é processo com namespaces/cgroups ([#139](../posts/2023-03-02-akitando-139-entendendo-como-containers-funcionam.md)); arquivos viram blocos ([#99](../posts/2021-06-09-akitando-99-quebrei-3-hds-entendendo-armazenamento.md)); emulação = estruturas de dados imitando chips ([#81](../posts/2020-06-18-akitando-81-aprendendo-sobre-computadores-com-super-mario-do.md)).
2. **Tudo é trade-off.** Memória × CPU (lookup table, cache) [#81]; velocidade × segurança (RAID-0, cache de escrita) [#99]; conveniência × controle (Heroku, Flatpak) [#112, Omakub, Omarchy]; capacidade × paridade (SHR-1 × SHR-2) [NAS 2026].
3. **"Se não está na sua máquina, não é seu."** Cópias locais + NAS + off-site; nada só na nuvem (2021 → 2026: [#99], [Netflix Pessoal](../posts/2024-04-03-meu-netflix-pessoal-com-docker-compose.md), [Gmail/Maildir](../posts/2026-05-28-backup-gmail-maildir-linux.md), [Kindle](../posts/2026-07-30-removendo-drm-de-ebooks-de-kindle-em-2026.md), [NAS](../posts/2026-10-06-desastre-no-meu-nas-como-quase-perdi-90-tb-de-dados.md)).
4. **Versões travadas e ambientes reproduzíveis.** Lockfile e env vars [#112]; `.tool-versions` (asdf → mise) [#114, [Mise](../posts/2025-09-07-omarchy-2-0-mise-pra-organizar-ambientes-de-desenvolvimento.md)]; bancos em Docker Compose na versão de produção [#139, Mise]; Compose no repositório [#139, blog].
5. **Segredos nunca no código nem em texto exposto.** `.env` no `.gitignore` [#112]; arquivo `secrets` 600 [[ZSH](../posts/2025-09-07-omarchy-2-0-zsh-configs.md)]; keyring/PassCmd [Gmail]; chaves criptografadas com SOPS/age [Kindle].
6. **Não terceirize decisões; leia a documentação.** "Leia a porra do texto" [#128, #129]; Arch Wiki [#114, #134]; [Indicado pra Iniciantes?](../posts/2025-09-12-omarchy-2-0-indicado-pra-iniciantes.md); "pergunte ao Russ, não a mim" [[Retro-Gaming](../posts/2025-09-14-tudo-que-precisa-saber-sobre-retro-gaming.md)].
7. **O mais simples que funciona, e remova complexidade que perdeu o motivo.** Site estático [[Blog](../posts/2025-09-10-meu-novo-blog-como-eu-fiz.md)]; tirar VM/passthrough/iSCSI [[Omarchy install](../posts/2025-08-29-new-omarchy-2-0-install.md)]; launcher em vez de recomp [[Jogos com IA](../posts/2026-11-02-consertei-varios-jogos-de-corrida-antigos-usando-ia.md)].
8. **Meça e verifique; desconfie de sucesso silencioso.** Benchmarks por cenário [[Intel](../posts/2026-08-11-a-volta-da-intel-arm64-vs-x86-64-nao-e-como-voce-imagina.md)]; backup verificado contra inventário independente e paralelismo calibrado medindo [NAS]; validação de saídas de IA [Jogos com IA].
9. **Equipamento só ajuda quem já é treinado.** Teclado caro não faz programar melhor [#78, #79, [Teclados 2024](../posts/2024-10-24-meus-teclados-modernos-favoritos.md)]; treino deliberado [#115].
10. **Software nunca está pronto; documente para o seu eu futuro.** [#112]; posts de Omarchy/NVIDIA como "anotação pra eu não esquecer" [2025–2026]; blog como backup do cérebro [Blog].

## 3. Heurísticas de decisão (Se o PM pedir X → o Akita tende a Y)

**Ambiente e sistema operacional**
- *"Qual sistema uso para programar?"* → Linux, exceto se o produto for app iOS (ou certas coisas de .NET) ([Omakub 2024](../posts/2024-10-30-omakub-pra-manjaro-e-archwsl.md)). Em 2025–2026 a escolha dele é Omarchy (Arch + Hyprland).
- *"Qual distro?"* → "Para quê?". Usuário comum: qualquer uma; jogos: Bazzite ou PC Windows separado; profissional de tecnologia: aprender Linux de verdade (Omarchy). Iniciante absoluto em 2022: Ubuntu/Pop!_OS. ([#134](../posts/2022-12-23-akitando-134-top-3-distros-linux-qual-recomendo.md), [Iniciantes?])
- *"Fico no Windows?"* → Se ficar, WSL2 com ≥16 GB, projetos dentro do disco Linux, nunca em `/mnt/c` ([#114](../posts/2022-02-15-akitando-114-o-melhor-setup-dev-com-arch-e-wsl2.md)). Máquina fraca → Linux leve nativo.
- *"Vale NixOS/Gentoo?"* → Não para uso pessoal; Gentoo só para aparelho fraco de propósito único; NixOS para frotas idênticas ([#129](../posts/2022-10-11-akitando-129-apanhando-do-gentoo-melhor-linux.md), [Omarchy install]).
- *"Esse notebook roda Linux?"* → Página do modelo no ArchWiki + testar no live USB (Ventoy) antes de instalar [Iniciantes?].
- *"Qual filesystem?"* → btrfs com snapshots e `compress=zstd:1`; ZFS só para NAS grande com RAM ([BTRFS 2026](../posts/2026-10-12-usuarios-linux-sempre-escolham-btrfs-nao-ext4.md)).
- *"Instalar Omarchy como?"* → ISO oficial (Limine + Snapper + LUKS) ([ISO](../posts/2025-09-12-omarchy-2-0-instale-com-a-iso-do-omarchy.md)); notebook sempre com disco criptografado.
- *"Testar outra distro rapidamente?"* → Distrobox [Iniciantes?].

**Ferramentas de desenvolvimento**
- *"Editor?"* → Neovim + LazyVim + `:LazyExtras` ([LazyVim](../posts/2025-09-07-omarchy-2-0-lazyvim-lazyextras.md)); VS Code aceitável; nunca configurar do zero no dia a dia.
- *"Instala Python/Node/Ruby?"* → Via mise, travado no projeto; nunca pelo gerenciador do sistema [Mise].
- *"Preciso de Postgres/Redis local"* → `docker-compose.yml` no projeto com a versão de produção [#139, Mise].
- *"Vou rodar algo longo por SSH"* → abrir tmux/Zellij antes [Omakub].
- *"App gráfico de terceiro"* → em 2024 Flatpak; em 2025 nativo via yay, Flatpak só quando o nativo dá problema (Blender) [Omakub, Omarchy install].
- *"Ferramenta interna simples"* → considerar TUI (Gum/BubbleTea) antes de app web ([TUIs](../posts/2025-09-09-omarchy-2-0-tuis.md)).
- *"Agente de IA vai mexer no meu disco"* → regras no AGENTS.md: nada de limpezas amplas sem inventário; apagar só o que criou [BTRFS 2026].

**Deploy e infraestrutura**
- *"Como coloco o app no ar?"* → Modelo Heroku: git push, imagem, várias instâncias atrás de load balancer, env vars, lockfile, logs centralizados, rollback; nunca FTP/servidor configurado à mão ([#112](../posts/2022-01-10-akitando-112-subindo-aplicacoes-web-em-producao-aprendendo-h.md)). Em 2026, a plataforma específica muda (Heroku sem plano grátis) [C].
- *"Escalar = mais servidores?"* → Só se o banco aguentar; fila virtual para picos extremos [#112].
- *"Kubernetes?"* → Para infra elástica em nuvem, com Terraform; Compose para dev e servidores pequenos [#139].
- *"Docker ou Podman?"* → Podman (rootless, sem daemon) quando segurança importa; nunca montar `/` do host [#139].
- *"Blog/site de conteúdo"* → site estático (Hugo + tema pronto) com deploy automático; "just write" [Blog].
- *"Painel de saúde do servidor"* → node-exporter + cAdvisor + Prometheus + Grafana, dashboards importados por ID ([Grafana](../posts/2025-09-10-instalando-grafana-no-meu-home-server.md)).
- *"Acessar serviços de casa por fora"* → Tailscale/ZeroTier/Cloudflare Tunnel, não porta aberta [Netflix Pessoal].

**Armazenamento e backup**
- *"Onde guardo arquivos da empresa?"* → Nuvem + cópia local + NAS com redundância; RAID não é backup [#99, NAS].
- *"Qual RAID?"* → Paridade dupla (RAID-6/SHR-2/RAIDZ2) para discos grandes; RAID-0 só para dado descartável [#99, NAS].
- *"Vou trocar disco do NAS"* → olhar SMART/logs de todos antes; trocar primeiro o doente; folga e alerta em 85% [NAS].
- *"Array degradou"* → parar, copiar tudo para fora (rsync sem `--delete`), verificar contra inventário sem excludes, só então reparar [NAS].
- *"Backup de e-mail/conteúdo de plataforma"* → espelho local em formato aberto (Maildir, EPUB), pull-only, timer do systemd, restic criptografado [Gmail, Kindle].
- *"Snapshot basta?"* → Não: snapshot mora no mesmo disco; restic para fora [BTRFS 2026].

**Hardware**
- *"Notebook para trabalho pesado"* → olhar térmica/TDP, não o nome do processador [#98](../posts/2021-05-26-akitando-98-a-longa-historia-de-cpus-e-gpus-jogos-de-windows.md); em 2026 comparar benchmarks por cenário, não ARM × x86 [Intel].
- *"Montar PC"* → RAM rápida em dual channel junto com a CPU ([#89](../posts/2020-12-22-akitando-89-introducao-a-videogames-e-emuladores.md)); SSD é o melhor upgrade de máquina velha [#114].
- *"PC Linux para IA"* → desktop na iGPU/AMD, NVIDIA só para computação ([Dual GPUs](../posts/2026-01-21-omarchy-3-setup-de-dual-gpus-com-amd-e-nvidia.md)).
- *"Precisa de app só de Windows no Linux"* → Wine/Proton primeiro; VM descartável (omarchy-windows-vm) ou passthrough se necessário ([NVIDIA/Wayland](../posts/2025-04-17-nvidia-e-wayland-problemas-pra-pci-passthrough-em-vms.md), Kindle).
- *"Teclado para programar / dor no punho"* → treinar digitação e postura, mudar de posição a cada hora; depois split colunar com QMK; avisar 40–100 h de adaptação ([#115](../posts/2022-03-07-akitando-115-caminho-pro-melhor-teclado-do-mundo.md), Teclados 2024).
- *"Portátil de emulação"* → definir o teto de sistemas; Linux barato até PS1, Android potente acima, PC portátil para modernos [Retro-Gaming].

**Comunidade/gestão**
- *"Coloco código de conduta no projeto?"* → Ele diria que não (opinião política forte; ver contraponto no cartão) ([CoC](../posts/2026-09-14-codigo-de-conduta-e-a-raiz-de-todo-o-mal.md)).
- *"Sistema legado quase funciona"* → embrulhar e corrigir as bordas antes de reescrever; cópia privada, hash, clean room [Jogos com IA].

## 4. Tecnologias: recomenda, evita (com datas)

| Tecnologia | Posição | Datas/fonte |
|---|---|---|
| Linux para dev | Recomenda (exceto iOS) | 2015+, explícito em 2024 |
| Manjaro GNOME | Recomendava; abandonou | 2022 (#114, #134) → 2025 (Omarchy) |
| Arch + Omarchy (Hyprland) | Recomenda; ISO oficial | 2025–2026 |
| Ubuntu | Padrão para iniciantes/quem pergunta; ele não gosta de apt/PPA | 2022–2025 |
| WSL2 + ArchWSL | Recomendava no Windows | 2022–2024; prefere Linux nativo depois |
| Gentoo, NixOS | Evita para uso pessoal | 2022, 2025 |
| btrfs | Recomenda sempre (Linux pessoal) | 2022 (Manjaro) → 2025 → 2026 forte |
| ext4 | "Na dúvida" em 2022; evita em 2026 | #128 → BTRFS 2026 |
| ZFS | NAS grande com RAM | 2026 |
| RAID-5/SHR-1 | Evita com discos grandes | NAS 2026 |
| asdf → mise | asdf (2022–2024); mise (2025+) | #114, Omakub, Mise |
| LunarVim → AstroNvim → LazyVim | LazyVim atual | 2022 → 2024 → 2025 |
| VS Code / VSCodium | Aceitável; VSCodium por privacidade | 2022 |
| Docker Compose | Sempre em projetos | 2022–2026 |
| Podman | Preferido por segurança | 2023 |
| Heroku | Padrão-ouro de fluxo (2022) | Plano grátis extinto em nov/2022 [C] |
| Hugo + Netlify | Para blog | 2025 |
| Flatpak | Preferia (2024); acha chato (2025) | Omakub → Omarchy install |
| NVIDIA no Linux | Driver proprietário obrigatório; evita para desktop Wayland | 2021 → 2025 → 2026 |
| AMD/iGPU para desktop | Recomenda | 2021, 2026 |
| Teclados: TKL (2020) → 40% ortolinear (2022) → split colunar Voyager (2024) | Ver evolução | — |
| restic | Melhor backup do Linux | 2026 |
| Tailscale/Cloudflare Tunnel | Acesso remoto | 2024–2025 |
| Plex (vs Jellyfin) | Prefere Plex | 2024 |
| Synology | Recomendava; não compra mais | 2021, 2024 → 2026 |
| RetroArch + front-end | Recomenda | 2020, 2025 |

## 5. Evolução das opiniões

- **ARM × x86:** em 2020 ([#89]) dizia que RISC era "mais flexível" e que x86 não melhorava porque a instrução "é impressa no chip"; em 2026 ([Intel]) defende que o ISA importa pouco e que x86 traduz para micro-ops desde 1995.
- **Filesystem:** 2022 "na dúvida, ext4" ([#128]) → 2025 "escolha btrfs" (Omarchy install) → 2026 "sempre btrfs" (BTRFS 2026).
- **RAID:** 2021 "fui salvo pelo RAID" com paridade simples ([#99]) → 2026 paridade dupla obrigatória e RAID não é backup, depois de quase perder 90 TB.
- **Gerenciador de versões:** 2024 achava o mise desnecessário ("povo de Rust reescrevendo tudo") (Omakub) → 2025 mise é "a forma correta" (Mise).
- **Distro/desktop:** Manjaro GNOME por 10 anos (2022, 2024) → Arch puro + Omarchy/Hyprland (2025); 2022 ficava no GNOME porque não programava mais o dia todo (#134) → 2025 tiling é o jeito certo.
- **Flatpak:** 2024 preferia para apps gráficos → 2025 acha chato (permissões/temas) e instala nativo.
- **Teclados:** 2020 dizia que 60%/40% eram "exibicionismo", que não remapeava teclas e que Dvorak era perda de tempo → 2022 adota 40% ortolinear e split colunar com camadas QMK (mas mantém QWERTY) → 2024 Voyager split colunar ~40%.
- **Instalação do Omarchy:** ago/2025 instalou à mão com GRUB+Timeshift por desconfiar do Limine → set/2025 recomenda a ISO oficial (Limine+Snapper+LUKS).
- **NVIDIA/Wayland:** 2021 "NVIDIA só funciona em X.org" → 2025 Wayland estável, problema só em passthrough → 2026 desktop na AMD por crashes no Hyprland.
- **Synology:** 2021 "razoável", 2024 "das melhores marcas" → 2026 não compra mais (falha de notificação + política de discos).
- **Windows no PC dele:** 2022–2023 VM com passthrough → 2025 abandona VM; jogos num mini-PC separado.

## 6. Contradições e tensões

- **Tempo de adaptação a teclado ortolinear:** #115 (2022) diz ~6 horas num fim de semana; Teclados 2024 diz mínimo de 40 h, 50–100 h para a maioria. Use o número de 2024.
- **Omarchy para iniciantes:** posts de instalação/Mise dizem "recomendo como primeiro Linux para todo iniciante"; "Indicado pra Iniciantes?" diz que usuário comum pode usar qualquer distro e que só quem quer ser profissional deve aprender Linux "de verdade".
- **Flatpak:** recomendado em 2024, criticado em 2025, mas ainda usado em 2025 para Blender/Bambu Studio.
- **Linguagem fora de container × "tudo em container":** #139 sugere Dockerfile da aplicação; Mise (2025) diz para containerizar só os bancos e rodar a linguagem via mise.
- **Watchtower/`latest` em casa** (Netflix Pessoal) × "fixe versões, nunca `latest` em produção" (#139).
- **Exposição de portas:** Grafana 2025 diz que em LAN "tanto faz", enquanto #139 alerta contra superfícies amplas.
- **Akitando #99 explica RAID-5 de forma errada** (5 discos com cold spare); o post do NAS (2026) descreve corretamente.

## 7. O que está datado (e o substituto)

| Datado | Substituto em 2026 |
|---|---|
| Heroku com plano `hobby-dev` gratuito (#112) | PaaS pagas (Render, Fly.io, Railway) ou VPS com deploy por containers (Kamal, Coolify, Dokku) [C] |
| Bumblebee/optirun/primusrun, optimus-manager (#98) | PRIME render offload (`prime-run`, variáveis `__NV_PRIME_*`), iGPU como principal (Dual GPUs 2026) |
| "NVIDIA só em X.org" (#98) | Wayland funciona com NVIDIA, com ressalvas no Hyprland |
| LunarVim (#114) | LazyVim |
| asdf (#114) | mise |
| exa (#114, Omakub) | eza |
| Manjaro / omakub-mj (2022–2024) | Arch + Omarchy |
| WSL sem systemd (#114) | WSL com systemd e GPU (desde 2022) [C] |
| `wmic` (#114) | `Get-Disk`/`Get-PhysicalDisk` no PowerShell [C] |
| Citra, Yuzu (#89) | Forks (Azahar etc.); Ryujinx também encerrado em 2024 [C] |
| xow (#98) | xone [C] |
| Drobo (#99) | Marca extinta (2023) |
| Ext4 "na dúvida" (#128) | btrfs |
| Fluxo Thunderbird manual para Gmail (#99) | mbsync + Maildir + restic |
| Download & Transfer via USB do Kindle | Removido pela Amazon (fev/2025) |
| Modelos de teclado de 2020 | Ver Teclados 2024 |
| Gentoo "sempre compila" (#129) | Gentoo tem binários oficiais desde 2023 [C] |

## 8. Índice

| Data | Título | URL | Cartão | Situação 2026 |
|---|---|---|---|---|
| 2020-05-05 | [Akitando #78] Entendendo Teclados Mecânicos – Parte 1 | https://akitaonrails.com/2020/05/05/akitando-78-entendendo-teclados-mecanicos-minha-colecao-parte-1/ | completo | Datado |
| 2020-05-12 | [Akitando #79] Teclados Mecânicos Exóticos – Parte 2 | https://akitaonrails.com/2020/05/12/akitando-79-teclados-mecanicos-exoticos-minha-colecao-parte-2/ | completo | Atemporal |
| 2020-06-18 | [Akitando #81] Computadores com Super Mario | https://akitaonrails.com/2020/06/18/akitando-81-aprendendo-sobre-computadores-com-super-mario-do-jeito-hardcore/ | completo | Atemporal |
| 2020-12-22 | [Akitando #89] Introdução a Videogames e Emuladores | https://akitaonrails.com/2020/12/22/akitando-89-introducao-a-videogames-e-emuladores/ | completo | Datado |
| 2021-05-26 | [Akitando #98] A Longa História de CPUs e GPUs | https://akitaonrails.com/2021/05/26/akitando-98-a-longa-historia-de-cpus-e-gpus-jogos-de-windows-em-linux/ | completo | Datado |
| 2021-06-09 | [Akitando #99] Quebrei 3 HDs: Entendendo Armazenamento | https://akitaonrails.com/2021/06/09/akitando-99-quebrei-3-hds-entendendo-armazenamento/ | completo | Atemporal (com correções) |
| 2021-10-01 | [Akitando #105] Setup de Gravação / CODECs | https://akitaonrails.com/2021/10/01/akitando-105-mostrando-meu-setup-de-gravacao-aprendendo-sobre-codecs/ | curto | Histórico (transcrição trocada) |
| 2022-01-10 | [Akitando #112] Subindo Aplicações Web em Produção (Heroku) | https://akitaonrails.com/2022/01/10/akitando-112-subindo-aplicacoes-web-em-producao-aprendendo-heroku/ | completo | Datado |
| 2022-02-15 | [Akitando #114] O Melhor Setup Dev com Arch e WSL2 | https://akitaonrails.com/2022/02/15/akitando-114-o-melhor-setup-dev-com-arch-e-wsl2/ | completo | Datado |
| 2022-03-07 | [Akitando #115] Caminho pro Melhor Teclado do Mundo | https://akitaonrails.com/2022/03/07/akitando-115-caminho-pro-melhor-teclado-do-mundo/ | completo | Atemporal |
| 2022-09-25 | [Akitando #128] Pacotes com Slackware | https://akitaonrails.com/2022/09/25/akitando-128-entendendo-pacotes-com-slackware-deb-apt-tarbals/ | completo | Atemporal |
| 2022-10-11 | [Akitando #129] Apanhando do Gentoo | https://akitaonrails.com/2022/10/11/akitando-129-apanhando-do-gentoo-melhor-linux/ | completo | Atemporal |
| 2022-12-23 | [Akitando #134] Top 3 Distros Linux | https://akitaonrails.com/2022/12/23/akitando-134-top-3-distros-linux-qual-recomendo/ | completo | Datado |
| 2023-03-02 | [Akitando #139] Como Containers Funcionam | https://akitaonrails.com/2023/03/02/akitando-139-entendendo-como-containers-funcionam/ | completo | Atemporal |
| 2024-04-03 | Meu "Netflix Pessoal" com Docker Compose | https://akitaonrails.com/2024/04/03/meu-netflix-pessoal-com-docker-compose/ | completo | Atual |
| 2024-10-24 | Meus Teclados Modernos Favoritos | https://akitaonrails.com/2024/10/24/meus-teclados-modernos-favoritos/ | completo | Atual |
| 2024-10-30 | Omakub pra Manjaro e ArchWSL | https://akitaonrails.com/2024/10/30/omakub-pra-manjaro-e-archwsl/ | completo | Datado |
| 2025-04-17 | NVIDIA e Wayland - PCI Passthrough em VMs | https://akitaonrails.com/2025/04/17/nvidia-e-wayland-problemas-pra-pci-passthrough-em-vms/ | completo | Atual |
| 2025-08-29 | Como Contribuir no Blog usando Docker | https://akitaonrails.com/2025/08/29/como-contribuir-no-blog-do-akitaonrails-usando-docker/ | curto | Atual |
| 2025-08-29 | Instalando Omarchy 2.0 do Zero | https://akitaonrails.com/2025/08/29/new-omarchy-2-0-install/ | completo | Atual |
| 2025-09-07 | Omarchy 2.0 - LazyVim - LazyExtras | https://akitaonrails.com/2025/09/07/omarchy-2-0-lazyvim-lazyextras/ | completo | Atual |
| 2025-09-07 | Omarchy 2.0 - Mise | https://akitaonrails.com/2025/09/07/omarchy-2-0-mise-pra-organizar-ambientes-de-desenvolvimento/ | completo | Atual |
| 2025-09-07 | Omarchy 2.0 - ZSH Configs | https://akitaonrails.com/2025/09/07/omarchy-2-0-zsh-configs/ | completo | Atual |
| 2025-09-09 | Omarchy 2.0 - TUIs | https://akitaonrails.com/2025/09/09/omarchy-2-0-tuis/ | completo | Atual |
| 2025-09-10 | Instalando Grafana no meu Home Server | https://akitaonrails.com/2025/09/10/instalando-grafana-no-meu-home-server/ | completo | Atual |
| 2025-09-10 | Meu Novo Blog - Como Eu Fiz | https://akitaonrails.com/2025/09/10/meu-novo-blog-como-eu-fiz/ | completo | Atual |
| 2025-09-12 | Omarchy 2.0 - Indicado pra Iniciantes? | https://akitaonrails.com/2025/09/12/omarchy-2-0-indicado-pra-iniciantes/ | completo | Atual |
| 2025-09-12 | Omarchy 2.0 - Instale com a ISO do Omarchy | https://akitaonrails.com/2025/09/12/omarchy-2-0-instale-com-a-iso-do-omarchy/ | completo | Atual |
| 2025-09-12 | Omarchy 2.0 - Básico de LazyVim | https://akitaonrails.com/2025/09/12/omarchy-2-0-basico-de-lazyvim/ | completo | Atual |
| 2025-09-14 | Tudo que Precisa Saber Sobre Retro-Gaming | https://akitaonrails.com/2025/09/14/tudo-que-precisa-saber-sobre-retro-gaming/ | completo | Atual |
| 2025-11-20 | Omarchy - Não entrar em Sleep enquanto Copia | https://akitaonrails.com/2025/11/20/omarchy-no-sleep-on-copy/ | completo | Atual |
| 2026-01-21 | Omarchy 3: Dual GPUs com AMD e NVIDIA | https://akitaonrails.com/2026/01/21/omarchy-3-setup-de-dual-gpus-com-amd-e-nvidia/ | completo | Atual |
| 2026-05-28 | Backup de Gmail pra Maildir em Linux | https://akitaonrails.com/2026/05/28/backup-gmail-maildir-linux/ | completo | Atual |
| 2026-07-30 | Removendo DRM de ebooks de Kindle em 2026 | https://akitaonrails.com/2026/07/30/removendo-drm-de-ebooks-de-kindle-em-2026/ | completo | Atual (atenção legal) |
| 2026-08-11 | A Volta da Intel: ARM64 vs X86-64 | https://akitaonrails.com/2026/08/11/a-volta-da-intel-arm64-vs-x86-64-nao-e-como-voce-imagina/ | completo | Atual |
| 2026-09-14 | Códigos de Conduta são a Raiz de Todo Mal | https://akitaonrails.com/2026/09/14/codigo-de-conduta-e-a-raiz-de-todo-o-mal/ | completo | Atual (opinião) |
| 2026-10-06 | Desastre no meu NAS! Quase perdi 90 TB | https://akitaonrails.com/2026/10/06/desastre-no-meu-nas-como-quase-perdi-90-tb-de-dados/ | completo | Atual |
| 2026-10-12 | Usuários Linux: sempre escolham BTRFS | https://akitaonrails.com/2026/10/12/usuarios-linux-sempre-escolham-btrfs-nao-ext4/ | completo | Atual |
| 2026-11-02 | Consertei jogos de corrida antigos usando IA | https://akitaonrails.com/2026/11/02/consertei-varios-jogos-de-corrida-antigos-usando-ia/ | completo | Atual |
