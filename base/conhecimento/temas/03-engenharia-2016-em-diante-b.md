# Tema 03 (b): Engenharia de software, infraestrutura e segurança (2022-2026)

Lote de 27 posts: transcrições Akitando #113 a #149 (2022-2023) e posts do blog de 2025-2026. Cartões em `../posts/`. Marcação: [A] o Akita diz · [D] deduzido · [C] complemento.

## 1. Mapa do tema

| Subtema | Posts (cartões) |
|---|---|
| Arquitetura web, deploy e DevOps | #113 12 Fatores; #149 Docker Compose/Postgres; 2026-05-30 Boas práticas open source com LLM |
| Testes, CI e qualidade | #113; #130 Testes e Estimativa; 2026-05-30; 2026-07-31 ColdCard (falta de teste ponta a ponta) |
| Gestão, estimativa e aprendizado | #119 Beira do Caos; #120 Gestão; #130; #144 Modelagem |
| Modelagem e domínio | #144 Modelagem; #120 (o código é a especificação) |
| Linguagens e desempenho | #136 Linguagens; #145 Rinha de Backend; #149 |
| Bancos de dados e carga | #145; #149; #113 (limite de conexões) |
| Segurança pessoal e de aplicação | #131 Senhas/2FA; #147 Criptografia; 2025-09-09 SSH/Yubikey; 2025-09-10 Vaultwarden; 2025-09-10 Zero Trust |
| Entropia e criptografia aplicada | #147; 2026-07-31 ColdCard; 2026-08-01 RNG Coinkite; 2026-08-07 Eleição digital |
| Dados, backup e armazenamento | #146 Git/Backup/btrfs; 2025-04-24 iSCSI × SMB/NFS; #131 (ransomware) |
| Hardware, Linux e virtualização | #137 GPU passthrough; 2025-04-17 BIOS; 2025-05-21 Windows capado; 2025-09-14 PCs para iniciantes |
| Privacidade, regulação e análise de apps | 2026-07-08 Fable 5/fingerprint; 2026-08-12 Honey/PayPal; 2026-08-13 ECA Digital/Discord; 2026-11-04 TikTok/LGPD |
| Uso de LLMs na engenharia | 2026-05-30 (revisão de PR por LLM); 2026-07-08 e 2026-11-04 (auditoria com agentes); 2026-08-01 (recusas de modelos) |

## 2. Princípios recorrentes

1. **Teste é seguro, não burocracia.** Todo bug ganha teste que o reproduz; PR sem teste é rejeitado; o caminho crítico precisa de teste ponta a ponta. (#113, #119, #130, 2026-05-30, 2026-07-31)
2. **Meça antes de otimizar; o mais simples primeiro.** Cache, filas e reescritas só com números. (#145, #149, #113 "não faça o que não precisa hoje", #119)
3. **Ciclos curtos e prazo fixo; escopo varia.** Estimar não é prever; provas de conceito de 2 dias a 2 semanas. (#119, #120, #130)
4. **Linguagem não é desculpa.** Gargalo quase sempre é I/O, configuração ou erro do programador. (#136, #145, #149)
5. **Segurança em camadas e sem confiança cega.** Senha única + gerenciador + 2FA; backup com versões; login extra na frente de serviços; "não confie, verifique". (#131, #146, 2025-09-10 ×2, 2026-07-31, 2026-08-07)
6. **Não invente criptografia nem aleatoriedade.** Use bibliotecas e geradores auditados; hash não cria entropia. (#131, #147, 2026-07-31, 2026-08-01)
7. **Entenda o que acontece por baixo.** De ABI e marshalling a cache L3, protocolos de bloco e percentis. (#136, #137, 2025-04-24, #149)
8. **Domínio antes de padrão.** Modelagem nasce do negócio; livros dão vocabulário. (#144, #120)
9. **Padronize para automatizar** (agora também para agentes de IA): `bin/deploy`, release por tag, Docker Compose em todo projeto. (#149, 2026-05-30)
10. **Hardware barato e genérico é armadilha.** SSD/SD/fonte sem marca, compre novo e de loja confiável. (#146, 2025-09-14, 2026-07-31)
11. **Opacidade é sinal de alerta; transparência é proteção.** Fingerprint opaco, defeat device, auditoria só para credenciados. (2026-07-08, 2026-08-12, 2026-08-07, 2026-11-04)

## 3. Heurísticas de decisão

- **Se o PM pedir "onde hospedo o app?"** → PaaS gerenciado ou servidor simples com Docker Compose e `bin/deploy`; Kubernetes só com escala e equipe que justifiquem. (#113, 2026-05-30)
- **Se o PM pedir "deixa o sistema rápido"** → teste de carga (Gatling/k6), ler percentis, `EXPLAIN ANALYZE`, só então otimizar código ou aumentar hardware. (#145, #149)
- **Se o PM pedir "coloca Redis/fila"** → perguntar se o dado se repete e se o banco é gargalo medido; banco pequeno é tão rápido quanto cache. (#145, #149)
- **Se o PM pedir "reescreve em Rust/Go"** → pedir os números; ajustar os 20% que dão 80%. (#136, #145)
- **Se o PM perguntar "qual linguagem?"** → camada do problema: app comercial = linguagem produtiva e madura da equipe; CLI = Go/Rust; big data = ecossistema Apache; sistemas = C/C++/Rust. (#136)
- **Se o PM pedir uma funcionalidade grande** → quebrar em tarefas de no máximo 2-3 dias, integrar diariamente atrás de feature flag. (#113, #120, #130)
- **Se o PM perguntar "quando fica pronto?"** → faixa ("2 a 4 dias"), velocidade observada, cortar escopo se não cabe; nunca pular testes para caber. (#120, #130)
- **Se o PM tiver dúvida entre duas tecnologias** → prova de conceito com prazo fixo e descarte do que não compensar. (#130, #119)
- **Se o PM pedir um sistema "igual ao X"** → explicar a escala real e começar pelo MVP com o essencial do domínio. (#119, #120, #144)
- **Se o PM disser "a taxa/regra é 10%"** → política/constante nomeada (padrão Strategy), porque vai mudar. (#144)
- **Se o PM quiser microsserviços para separar módulos** → módulos num monolito (bounded context ≠ microsserviço). (#144)
- **Se o PM pedir login/cadastro** → bcrypt/Argon2 com salt pelo framework, 2FA por TOTP (não só SMS), considerar passkeys. (#131)
- **Se o PM pedir geração de tokens, convites ou chaves** → gerador criptográfico da plataforma e teste que prova a fonte; nada derivado de ID, hora ou contador. (2026-07-31, 2026-08-01)
- **Se o PM pedir "criptografa esses dados"** → biblioteca de alto nível com AES-GCM; nunca esquema caseiro. (#147)
- **Se o PM quiser acessar painel interno de fora** → túnel + login de identidade na frente (Cloudflare Access) ou VPN mesh; nunca porta aberta nem banco exposto. (2025-09-10, #149)
- **Se o PM perguntar qual gerenciador de senhas** → Bitwarden ou similar hospedado; autohospedar só com quem cuide do servidor e do backup. (#131, 2025-09-10)
- **Se o PM configurar acesso SSH/GitHub** → chave ED25519 com passphrase, ssh-agent com expiração, senha desligada no servidor; chave física para contas críticas. (2025-09-09)
- **Se o PM começar um projeto** → `git init`, remoto privado, Dockerfile + docker-compose, CI com testes, README que diz o problema resolvido. (#146, #149, 2026-05-30)
- **Se o disco não montar ou arquivo sumir** → parar, fazer imagem com `dd`, só então recuperar; depois aposentar o disco. (#146)
- **Se o PM perguntar sobre backup** → disco externo + app nativo + histórico de versões (snapshots) contra ransomware; nuvem só como secundário. (#131, #146)
- **Se build/Git estiver lento em pasta de rede** → não usar SMB/NFS para Docker ou repositórios; disco local ou iSCSI. (2025-04-24)
- **Se o PM for incluir analytics/SDKs num app** → mínimo necessário, sem trackers de anúncio, coleta padrão desligada, nada de ID persistente não reiniciável; tratar brasileiros como europeus. (2026-07-08, 2026-11-04)
- **Se o produto puder ter menores no Brasil** → ECA Digital desde a concepção (verificação de idade sem autodeclaração, remoção rápida, controles), minimização LGPD, avaliação jurídica antes de E2E em recursos ao vivo. (2026-08-13, 2026-11-04)
- **Se o PM quiser regra configurável pelo servidor** → aceitar com log e transparência; jamais lógica que se comporta diferente para auditores. (2026-08-12)
- **Se chegar um PR ou a LLM gerar código** → revisão que não confia na descrição, foco em regressão, cobertura, código morto e números mágicos; humano decide. (2026-05-30, #130)
- **Se o PM pedir auditoria de um app ou código enorme** → agentes/subagentes com evidência por arquivo e linha, deixando claro o que não foi verificado. (2026-07-08, 2026-11-04)
- **Se o PM pedir "um computador para programar"** → mini-PC ou desktop recente, 32 GB RAM, NVMe PCIe 4.0; VRAM alta só se for rodar LLM local; nada genérico. (2025-09-14)
- **Se uma máquina estiver lenta "sem motivo"** → olhar primeiro métricas simples (clock da CPU, plano de energia, C-States) antes de reinstalar. (2025-05-21, 2025-04-17)
- **Se o problema for de confiança social (eleição, auditoria pública)** → lembrar que solução que só especialista verifica não gera confiança pública. (2026-08-07)

## 4. Tecnologias

| Tecnologia | Posição do Akita | Data | Fonte |
|---|---|---|---|
| Heroku / PaaS | Recomenda começar em PaaS, não em Kubernetes | 2022 | #113, #130 |
| Docker Compose | Obrigatório em todo projeto (etiqueta) | 2022-2026 | #113, #149, 2026-05-30 |
| Kubernetes, Kamal | Desnecessários para dev solo | 2026 | 2026-05-30 |
| Postgres (+ pg_trgm, JSON) | Banco padrão; subestimado; evite MongoDB só por JSON | 2023 | #145, #149 |
| Redis / filas | Só quando medido; RabbitMQ/Kafka/SQS para filas com garantias; NATS subestimado | 2023 | #145, #149 |
| Rust, Go | Rápidas; para CLIs/sistemas; nicho caro para apps comerciais | 2023 | #136, #145 |
| Ruby/Rails, Python, Node, PHP | Produtivas; escalam com um pouco mais de hardware | 2023 | #136, #145, #149 |
| Crystal | Simpatia: "sintaxe de Ruby com desempenho de Go" | 2023 | #145, #149 |
| Nim, Zig, V | Nim decepcionou; Zig/V imaturos (2023) | 2023 | #145 |
| Elasticsearch | Só quando o índice do banco não der conta | 2023 | #136, #149 |
| bcrypt/PBKDF2/Argon2 | Obrigatório para senhas | 2022 | #131 |
| Bitwarden / Vaultwarden | Preferência pessoal; autohospedado a partir de 2025 | 2022→2025 | #131, 2025-09-10 |
| LastPass, Authy, Google Authenticator | Evita (Google Auth em 2022; Authy por aprisionar; LastPass) | 2022-2025 | #131, 2025-09-10 |
| YubiKey 5 / FIDO2 | Recomenda para SSH e contas críticas | 2022, 2025 | #131, 2025-09-09 |
| btrfs + Timeshift | Recomenda no desktop Linux; ZFS só para NAS | 2023 | #146 |
| QEMU/KVM/libvirt | Para VMs com GPU dedicada | 2023 | #137 |
| Manjaro → Omarchy | Manjaro até 2025; série Omarchy a partir de set/2025 | 2023→2025 | #146, 2025-04-17, 2025-09-09 |
| GPUs | AMD para Linux (2023); "time verde" NVIDIA para IA/edição | 2023, 2025 | #137, 2025-09-14 |
| Noctua (ar) × water cooler | Prefere ar | 2025 | 2025-04-17, 2025-09-14 |
| Cloudflare Tunnel + Zero Trust | Recomenda para homelab | 2025 | 2025-09-10 |
| Hardware wallets | Não recomenda marca; critérios e multisig 2-de-3 | 2026 | 2026-07-31 |
| Claude Code, Codex (e Kimi K3 quando os outros recusam) | Ferramentas centrais de 2026 | 2026 | 2026-05-30, 2026-08-01 |

## 5. Evolução das opiniões

- **Autohospedar o gerenciador de senhas:** em 2022, "só para devops experiente; 99% devem usar o hospedado" (#131). Em 2025, ele mesmo migra para Vaultwarden no home server (2025-09-10).
- **Hospedagem:** em 2022, "comece no Heroku, que se paga pelos review apps e rollback" (#113, #130). Em 2026, home server próprio com Docker Compose, registry Gitea e `bin/deploy` via SSH, sem Kubernetes nem Kamal (2026-05-30).
- **Revisão de código:** de "o sênior revisa todo PR" (#130) para "LLMs revisam melhor que eu em consistência; eu decido" (2026-05-30).
- **Sistema operacional pessoal:** Manjaro GNOME com btrfs (2023) → Manjaro com kernel Zen (abr/2025) → Omarchy (set/2025).
- **Hardware:** Ryzen 5950X + RTX 3090 (2023) → Ryzen 7950X3D + RTX 4090, 96 GB (2025).
- **Confiança em hardware wallets:** usava ColdCard (até 2026, com post de abr/2026 sobre ela) → "hoje não recomendo nenhuma marca" (2026-07-31).
- **Papel da IA na segurança:** em 2026 usa agentes para auditar apps (jul e nov/2026), mas rejeita culpar a IA por bugs humanos (2026-07-31).

## 6. Contradições e tensões

- **`Location` em API REST:** no #149 diz que deve ser a URL completa; no #145 trocou para só o caminho por desempenho (e o caminho relativo é aceito pela especificação). Use o caminho.
- **Fixar versões × `latest`:** #149 manda fixar versões de imagem; no Vaultwarden (2025-09-10) e no `bin/deploy` (2026-05-30) ele usa `:latest`.
- **Segredos fora do código:** os 12 fatores (#113) e o `deploy.env` ignorado (2026-05-30) × senha SMTP e token escritos no compose do Vaultwarden (2025-09-10).
- **ANPD e ECA Digital:** crítica dura à medida contra o Discord por ameaçar criptografia e privacidade (2026-08-13) × defesa de que a mesma lei/agência obrigue o TikTok a se adequar ou sair (2026-11-04). Coerência possível: apoia minimização de dados, rejeita obrigação de vigiar conteúdo.
- **"Desligue SVM/IOMMU para máximo desempenho"** (2025-04-17) × uso intenso de VMs (#137): ele liga quando usa VMs.
- **Self-custody:** prega "não confie, verifique" e autocustódia, mas conclui que fazer tudo à mão é impraticável para quase todos (2026-07-31).
- **Hardware fraco ensina mais** (#149, 2025-09-14) × "compre o melhor que puder; preço reflete qualidade" (2025-09-14).

## 7. O que está datado (e o substituto)

| Ideia | Por que envelheceu | Substituto em 2026 |
|---|---|---|
| "Comece no Heroku" (2022) | Fim do plano grátis em 2022; futuro do Heroku a conferir | Render, Fly.io, Railway, ou VPS/home server com Docker Compose (como o próprio Akita) |
| CI com Travis/CircleCI | GitHub Actions dominante | GitHub Actions / GitLab CI |
| LastPass como opção válida (2022) | Vazamento grave no fim de 2022 | Bitwarden, 1Password, gerenciador do sistema; passkeys |
| Evitar Google Authenticator por perder códigos | Ganhou sincronização em 2023 | Qualquer app TOTP com backup, ou chave física |
| Senha forte por regras de composição | NIST 2024 prioriza comprimento e checagem de vazamento | Gerenciador + senha longa aleatória + passkeys |
| moment.js | Obsoleto | date-fns, `Date`/Temporal |
| exa (substituto de `ls`) | Abandonado | eza |
| "NVIDIA ruim para Wayland" (2023) | Grande melhora em 2024-2025 | AMD ainda mais simples, NVIDIA viável |
| Gatling incompatível com Java 21 (2023) | Corrigido | Versões atuais |
| Host network só no Linux (2023) | Docker Desktop passou a suportar (beta, 2024) | Conferir na versão usada |
| Kafka com ZooKeeper | KRaft substituiu ZooKeeper | Kafka em modo KRaft |
| Yuzu (emulador citado em #137) | Encerrado em 2024 | — |
| ED25519 "resistente a quântico" (2025) | Falso desde sempre | Acompanhar troca de chaves híbrida pós-quântica do OpenSSH/TLS |
| Seeds de ColdCard (firmwares 2021-2026) | Bug de entropia explorado em jul/2026 | Semente nova com entropia independente; mover fundos |

## 8. Índice

| Data | Título | URL | Cartão | Situação 2026 |
|---|---|---|---|---|
| 29/01/2022 | [Akitando] #113 - A Forma Ideal de Projetos Web, Os 12 Fatores | https://akitaonrails.com/2022/01/29/akitando-113-a-forma-ideal-de-projetos-web-os-12-fatores/ | completo | Atemporal (Heroku datado) |
| 30/05/2022 | [Akitando] #119 - Rant: Aprendizado na Beira do Caos | https://akitaonrails.com/2022/05/30/akitando-119-rant-aprendizado-na-beira-do-caos-rated-r/ | completo | Atemporal |
| 13/06/2022 | [Akitando] #120 - Discutindo Gestão | https://akitaonrails.com/2022/06/13/akitando-120-discutindo-gestao/ | completo | Atemporal |
| 25/10/2022 | [Akitando] #130 - Rant: Projetos, TESTES e Estimativa | https://akitaonrails.com/2022/10/25/akitando-130-rant-projetos-testes-e-estimativa-rated-r/ | completo | Atemporal |
| 08/11/2022 | [Akitando] #131 - Sua Segurança é uma DROGA | https://akitaonrails.com/2022/11/08/akitando-131-sua-seguranca-e-uma-droga-gerenciadores-de-senhas-2fa-encriptacao/ | completo | Atual |
| 18/01/2023 | [Akitando] #136 - Python? Java? Rust? Qual a Diferença? | https://akitaonrails.com/2023/01/18/akitando-136-python-java-rust-qual-a-diferenca-discutindo-linguagens/ | completo | Atemporal (detalhes errados corrigidos) |
| 01/02/2023 | [Akitando] #137 - Games em VM com GPU Passthrough | https://akitaonrails.com/2023/02/01/akitando-137-games-em-maquina-virtual-com-gpu-passthrough-entendendo-qemu-kvm-libvirt/ | completo | Atual |
| 11/08/2023 | [Akitando] #144 - Modelagem de Software é Difícil? | https://akitaonrails.com/2023/08/11/akitando-144-modelagem-de-software-e-dificil-ver-vs-enxergar/ | completo | Atemporal |
| 20/09/2023 | [Akitando] #145 - 16 Linguagens em 16 Dias (Rinha de Backend) | https://akitaonrails.com/2023/09/20/akitando-145-16-linguagens-em-16-dias-minha-saga-da-rinha-de-backend/ | completo | Atemporal |
| 19/10/2023 | [Akitando] #146 - Protegendo e Recuperando Dados Perdidos | https://akitaonrails.com/2023/10/19/akitando-146-protegendo-e-recuperando-dados-perdidos-git-backup-btrfs/ | completo | Atual |
| 10/11/2023 | [Akitando] #147 - Criptografia na Prática | https://akitaonrails.com/2023/11/10/akitando-147-criptografia-na-pratica-certificados-bittorrent-git-bitcoin/ | completo | Atemporal |
| 16/12/2023 | [Akitando] #149 - Docker Compose, Postgres, Testes de Carga | https://akitaonrails.com/2023/12/16/akitando-149-configurando-docker-compose-postgres-com-testes-de-carga-parte-final-da-rinha-de-backend/ | completo | Atual |
| 17/04/2025 | Configuração da BIOS do meu PC - X670E Aorus Xtreme | https://akitaonrails.com/2025/04/17/configuracao-da-bios-do-meu-pc-x670e-aorus-xtreme/ | completo | Atual |
| 24/04/2025 | Acessando seu NAS usando iSCSI em vez de SMB | https://akitaonrails.com/2025/04/24/acessando-seu-nas-usando-iscsi-em-vez-de-smb/ | completo | Atual |
| 21/05/2025 | Seu Windows pode estar Capado sem Você Saber | https://akitaonrails.com/2025/05/21/seu-windows-pode-estar-capado-sem-voce-saber-cheque-isto/ | curto | Atual |
| 09/09/2025 | Omarchy 2.0 - Entendendo SSH e Yubikeys | https://akitaonrails.com/2025/09/09/omarchy-2-0-entendendo-ssh-e-yubikeys/ | completo | Atual (erro sobre quântico) |
| 10/09/2025 | Omarchy 2.0 - Bitwarden Self-Hosted / VaultWarden | https://akitaonrails.com/2025/09/10/omarchy-2-0-bitwarden-self-hosted-vaultwarden/ | completo | Atual |
| 10/09/2025 | Protegendo seu Home Server com Cloudflare Zero Trust | https://akitaonrails.com/2025/09/10/protegendo-seu-home-server-com-cloudflare-zero-trust/ | completo | Atual |
| 14/09/2025 | Coisas que "Iniciantes" Ignoram sobre PCs | https://akitaonrails.com/2025/09/14/coisas-que-iniciantes-ignoram-sobre-pcs/ | completo | Atual (prazo curto) |
| 30/05/2026 | Boas práticas de projetos de código aberto com LLM - O Mínimo | https://akitaonrails.com/2026/05/30/boas-praticas-projetos-codigo-aberto-llm-o-minimo/ | completo | Atual |
| 08/07/2026 | Fiz o Fable 5 analisar código do TikTok, Clash of Kings e Gov.br | https://akitaonrails.com/2026/07/08/fable-5-analisar-codigo-tiktok-clash-of-kings-govbr-fingerprint/ | completo | Atual |
| 31/07/2026 | URGENTE - Se você guarda Bitcoins em ColdCard: MOVA TUDO | https://akitaonrails.com/2026/07/31/urgente-se-voce-guarda-bitcoins-em-coldcard-mova-tudo/ | completo | Atual |
| 01/08/2026 | Explorando o problema escandaloso do RNG da Coinkite | https://akitaonrails.com/2026/08/01/explorando-o-problema-escandaloso-do-rng-da-coinkite/ | completo | Atual |
| 07/08/2026 | Por que uma eleição digital perfeita ainda não seria viável? | https://akitaonrails.com/2026/08/07/por-que-uma-eleicao-digital-perfeita-ainda-nao-seria-viavel/ | completo | Atemporal (técnica) / opinião política |
| 12/08/2026 | Davi e Golias digital: MegaLag vs Honey/Paypal | https://akitaonrails.com/2026/08/12/davi-e-golias-digital-entendendo-megalag-vs-honey-paypal/ | completo | Atual |
| 13/08/2026 | Entendendo a censura ao Discord e a ECA digital | https://akitaonrails.com/2026/08/13/entendendo-a-censura-ao-discord-e-a-eca-digital/ | completo | Atual |
| 04/11/2026 | TikTok tecnicamente não se enquadra nas leis Brasileiras (LGPD/Felca) | https://akitaonrails.com/2026/11/04/tiktok-tecnicamente-nao-se-enquadra-nas-leis-brasileiras-lgpd-felca/ | completo | Atual |
