# Tema 08 · Linux, hardware, web e infraestrutura (parte A)

Lote de 53 posts (2007 a 2020). Cartões em `../posts/`. Marcação: [A] o Akita diz · [D] deduzido · [C] complemento (não é do Akita).

## 1. Mapa do tema

| Subtema | Posts (cartões) |
|---|---|
| **Escolha de sistema operacional (Mac × Linux × Windows)** | 2009-07-19 Comprei meu primeiro Mac · 2012-04-20 Mac edição 2012 · 2015-11-10 No Macs for the Rest of Us · 2017-01-12 Migrando para longe da Apple · 2017-11-21 Da Microsoft para a Apple e de volta · 2019-07-24 Akitando #56 |
| **Distros e desktop Linux** | 2017-01-06 Fedora 25 · 2017-01-10 Arch Linux · 2017-01-31 Dell XPS + Arch/Manjaro · 2017-03-14 GPU Optimus · 2019-07-12 Akitando #54 (Ubuntu) |
| **Linux dentro do Windows (WSL)** | 2016-03-31 Nova era Microsoft · 2016-04-12 Ano do Linux no Desktop (preview) · 2016-07-26 Está usável · 2018-04-29 Arch sobre Windows · 2019-09-04 Akitando #60 (WSL2) |
| **Ambiente de desenvolvimento** | 2014-07-28 Vagrant + Chef Solo · 2014-07-31 IDEs e editores · 2016-09-21 Ubuntu 16.04 no Vagrant · 2017-10-24 asdf · 2019-07-12 Akitando #54 |
| **Infraestrutura, devops, gerência de configuração** | 2009-11-18 Luke Kanies (Puppet) · 2009-11-18 Adam Jacob (Chef) · 2019-04-10 Akitando #47 · 2019-04-17 Akitando #48 |
| **Web: uploads, CDN, auto-hospedagem** | 2016-07-28 Uploads · 2016-08-09 Slack → Rocket.chat · 2016-08-12 Hack Mattermost · 2016-08-13 Mattermost · 2007-07-08 Hanselminutes (HTML/CSS, design no meio real) |
| **Hardware e criação (GPU, vídeo, foto, 3D)** | 2017-01-31 Dell XPS · 2017-06-21 Blender · 2019-09-26 Akitando #62 (fotografia) · 2019-08-07 Akitando #58 (bastidores) · 2010-10-31 Dicas de Mac para palestrantes |
| **Open source, licenças, mercado** | 2016-04-22 Software Livre: Exercício de Capitalismo · 2020-03-04 Akitando #73 · 2014-07-06 Alguém deixou a comunidade · 2011-02-20 Microsoft do "Mal" · 2015-11-10 (software comoditizado) |
| **Entrevistas (frameworks e plataformas)** | 2007-07-08 DHH e Fowler · 2008-01-01 Adrian Holovaty (Django) · 2008-02-18 Scott Hanselman |
| **Carreira, aprendizado, atitude** | 2007-03-14 Um Desabafo · 2007-04-14 Seja Arrogante · 2013-04-01 Restrições são libertadoras · 2018-09-06 Akitando #8 · 2018-11-29 Akitando #30 (backups, escrita) |
| **Pessoal/histórico (sem conteúdo técnico relevante)** | 2007-01-27 Crazy ones · 2007-06-13 Discurso de Jobs · 2007-06-30 Primeiro aniversário · 2008-01-19 I Am Legend · 2012-04-09 Screencasts · 2012-05-08 Kanjis · 2015-10-13 Novo layout · 2018-09-25 #13 · 2018-09-27 #14 |

## 2. Princípios recorrentes

1. **O ambiente de dev deve imitar produção, e produção é Linux.** VM Linux no Mac (2014, 2016), Linux nativo (2015-2017), Linux dentro do Windows (2016-2019). Cartões: `2014-07-28-small-bites-vagrant…`, `2016-09-21-ubuntu-16-04…`, `2019-07-12-akitando-54…`, `2019-09-04-akitando-60…`.
2. **Ambiente reprodutível e descartável.** Descreva em código, destrua e recrie em vez de consertar à mão (Vagrant/Chef 2014; Kanies/Jacob 2009; "máquina invadida: recrie" no #47).
3. **Linguagens via gerenciador de versões, nunca pelo pacote do sistema.** RVM → asdf (2017 em diante, `.tool-versions` por projeto). Cartões `2017-10-24-substituindo…`, `2017-01-10-arch…`, `2019-07-12-akitando-54…`.
4. **Escolha pelo perfil, sem lealdade a marcas.** iOS → Mac; .NET → Windows; web → Linux/Mac (depois Windows+WSL2); PC fraco → Linux. Cartões `2015-11-10…`, `2017-11-21…`, `2019-07-24-akitando-56…`.
5. **Não reinvente infraestrutura que você não domina.** PaaS e SaaS para quem não tem sysadmin; auto-hospedar só com escala e competência. Cartões `2019-04-17-akitando-48…`, `2016-08-09-moving-away…`, `2016-07-28-atualizando…`.
6. **Você não é o Netflix.** Rejeite tecnologia justificada só pelo uso em big tech. `2019-04-10-akitando-47…`.
7. **Entenda a camada de baixo para não ser enganado.** Docker não é VM; fora do Linux ele roda numa VM; container = kernel "mentindo" ao processo. `2017-11-21…`, `2019-04-17-akitando-48…`.
8. **Teste a stack real antes de adotar, e meça.** WSL preview (2016), benchmark RSpec VM × WSL (2018), Rocket.chat × Mattermost (2016).
9. **Open source é mercado de trocas voluntárias, com licenças.** Código sem licença não se usa; fork é a saída; empresas abrem o que é commodity. `2016-04-22…`, `2020-03-04-akitando-73…`, `2015-11-10…`.
10. **Aprenda por conta própria, em inglês, de forma incremental; foque na qualidade do próprio trabalho.** `2007-03-14…`, `2007-04-14…`, `2018-09-06-akitando-8…`.
11. **Restrições geram foco.** Convenções de framework, dyno de 512 MB, slides curtos. `2013-04-01…`, `2007-07-08…`, `2019-04-17-akitando-48…`.
12. **Backup de tudo, com redundância e cópia fora da nuvem.** `2018-11-29-akitando-30…`, `2016-08-13…`, `2017-11-21…`.

## 3. Heurísticas de decisão (se o PM pedir X → o Akita tende a Y)

**Sistema operacional e hardware**
- "Qual computador comprar para programar?" → máquina intermediária com SSD e 16 GB; não precisa de topo de linha; Ryzen tem bom custo-benefício (fontes: #54, #56, 2017-11-21). [A] Em 2026 qualquer um dos três sistemas serve para web. [C]
- "Mac, Windows ou Linux?" → depende do perfil: iOS exige Mac (usado serve); Office/Adobe e web → Windows + WSL2; orçamento curto ou PC fraco → Linux; dinheiro sobrando → tanto faz (#56, 2015-11-10). [A]
- "Vou comprar o notebook que acabou de sair para rodar Linux" → espere 3 meses e confira a página do modelo na Arch Wiki (2017-01-31). [A]
- "Qual distro?" → iniciante: Ubuntu LTS; quer aprender a fundo e ter tudo atualizado: Arch (ou Manjaro em notebook); estável e atual: Fedora (2017-01-10, #54, #56). [A]
- "Quero deixar meu Linux lindo e personalizado" → faça uma vez para aprender, mas não passe anos customizando; use bons padrões (2015-11-10). [A]
- "Desktop Linux trava ao copiar arquivo grande" → swappiness baixo, dirty bytes, escalonador de I/O; kernel de desktop só no desktop (2017-01-10). [A]
- "Preciso de Photoshop e Linux ao mesmo tempo" → VM ou WSL, não dual boot; dual boot só para usos separados (2017-11-21). [A]

**Ambiente de desenvolvimento**
- "Estou no Windows e vou fazer Rails/Node/Python" → WSL2 + Ubuntu + VS Code Remote; nunca as versões nativas de Windows dessas linguagens (#60, 2016-07-26, 2014-07-31). [A]
- "Preciso de Ruby 3.3 num projeto e 3.4 noutro" → asdf com `.tool-versions` (2017-10-24). [A]
- "Vou usar Docker para trocar a versão do Node" → não; Docker para serviços e servidores, asdf para linguagens (2017-10-24). [A]
- "Preciso de PostgreSQL de duas versões" → serviços em Docker com volume, linguagens no asdf (#54). [A]
- "Que editor/IDE usar?" → linguagem dinâmica: editor rápido + terminal (VS Code é ótima opção, Vim para quem gosta); iOS/Windows desktop/Java Swing: a IDE oficial; saiba o básico de Vim para servidores (2014-07-31, #54). [A]
- "Como busco algo no projeto inteiro?" → ferramenta especializada (ag em 2014; ripgrep em 2026 [C]) (2014-07-31).
- "Linux recém-instalado, por onde começo?" → usuário não-root, locale UTF-8 antes de instalar banco, build-essential, depois linguagens (2016-04-12, 2016-09-21, #54). [A]
- "Vou fazer uma tarefa longa via SSH" → abra tmux antes (#54). [A]
- "Como me autentico no GitHub?" → chave ed25519 com passphrase, ssh-agent, backup da privada (#54). [A]

**Infraestrutura e deploy**
- "Onde hospedo meu app? Não temos sysadmin" → PaaS (Heroku na época; hoje Render/Fly/Railway ou Kamal em VPS [C]) + banco gerenciado + SaaS; compare com o custo de um sysadmin, não com centavos por hora (#48). [A]
- "Vamos usar Kubernetes/Mesos no MVP" → não; Compose/PaaS bastam; "você não é o Netflix" (#47, #48). [A]
- "Quero quebrar em microsserviços" → só com motivo real, como o app não caber num container; antes corte gordura (#48). [A]
- "Tenho vários servidores configurados à mão" → automatize com infraestrutura como código; app simples em VPS → ferramenta sem agente (Ansible); frota com papéis → gerência de configuração (#47, 2009-11-18). [A]
- "Escrevi um script de setup de servidor" → torne-o idempotente e versionado (Adam Jacob, 2009). [A + D]
- "Um servidor foi invadido / está estranho" → destrua e recrie a partir da automação (#47). [A]
- "Vamos auto-hospedar o chat/ferramenta para economizar" → time pequeno: pague o SaaS; só com escala e alguém de ops; se fizer: TLS, firewall, monitoramento, banco com réplicas (2016-08-09). [A]
- "MongoDB numa máquina só em produção" → veto; replica set de 3 (2016-08-09). [A]
- "Usuários vão subir fotos/arquivos" → direct upload para storage de objetos, processamento assíncrono e CDN; nunca disco local nem upload síncrono ao app (2016-07-28). [A]
- "O app é pequeno, não precisa de CDN" → precisa; "não existe desculpa" (2016-07-28). [A]
- "Docker no Mac é mais leve que VM" → é uma VM por baixo (2017-11-21, #48). [A]
- "Vamos usar a tecnologia em preview já no projeto" → teste a stack inteira e leia as issues; provavelmente espere (2016-04-12). [A]

**Open source e fornecedores**
- "Achei um código no GitHub sem licença" → não use (2016-04-22, #73). [A]
- "Que licença coloco no nosso repositório?" → MIT/BSD na dúvida; GPL/AGPL se quer obrigar derivados abertos (#73). [A]
- "Nosso SaaS usa uma biblioteca AGPL" → risco: audite dependências (#73). [A]
- "Vamos usar o serviço exclusivo da nuvem X" → pese o lock-in e a portabilidade (#73). [D]
- "Fulano famoso abandonou a linguagem; trocamos?" → não por isso; avalie a comunidade e leia a fonte original (2014-07-06). [A]
- "Entre duas ferramentas abertas parecidas" → a de código testado, arquitetura clara e UI responsiva, mesmo exigindo um contorno (2016-08-13). [A]
- "Falta um recurso no open source" → contorno externo (trigger, configuração) antes de manter fork (2016-08-12). [A]

**Comunicação, aprendizado e carreira**
- "Vou fazer uma demo ao vivo" → grave antes; fonte grande, alto contraste, Wi-Fi/Bluetooth desligados, na tomada (2010-10-31). [A]
- "Qual tecnologia aprender para ganhar mais?" → pergunta errada; fundamentos, antecipação, open source (2007-03-14). [A]
- "Estou desmotivado, vou trocar de emprego" → primeiro faça o trabalho atual no máximo; aprenda as áreas vizinhas (#8). [A]
- "Material em português ou inglês?" → original em inglês quando a precisão importa (2007-04-14). [A]

## 4. Tecnologias: recomenda × evita (com datas)

| Tecnologia | Posição do Akita | Data(s) | Observação 2026 [C] |
|---|---|---|---|
| macOS / MacBook | Recomendava fortemente (melhor hardware e SO) | 2009-2015 | — |
| macOS / MacBook | Abandona: "macOS chegou ao fim" | 2016-2017 | Não se confirmou (Apple Silicon) |
| Mac | "Tanto faz se tem dinheiro; obrigatório para iOS" | 2019 | Excelente para dev hoje |
| Windows (dev não-.NET) | Evitar ("uma parte funciona, nunca 100%") | 2014-2015 | — |
| Windows 10 + VM Linux | Usa como principal | 2017-2019 | — |
| Windows + WSL2 | Recomenda para dev web no Windows | 2019 | Padrão hoje |
| Ubuntu LTS | Para iniciantes e web | 2015, 2019 | Atual |
| Unity (Ubuntu) | Feio/"brinquedo" | 2017 | Extinto |
| Fedora + GNOME | Bom, mas trocou por Arch | 2017 | Atual |
| Arch / Manjaro | "Melhor distro"; Manjaro em notebook | 2017-2019 | Atual; use yay/paru |
| Homebrew | Obrigatório no Mac; MacPorts/Fink, evitar | 2009-2019 | Atual |
| Vagrant + VirtualBox/VMware | Dev em VM | 2014-2017 | Nicho; Docker/WSL2 |
| Chef/Puppet | Gerência de configuração para frotas | 2009, 2014, 2019 | Em declínio |
| Ansible / Capistrano | Deploy sem agente para apps em VPS | 2019 | Ansible e Kamal atuais |
| RVM | Usava | até 2016 | Trocado por asdf |
| asdf | "O último gerenciador de versões" | 2017-2019 | Atual (mise alternativa) |
| Docker | Servidores e serviços, não para trocar versão de linguagem | 2017-2019 | Atual |
| Kubernetes | Para escala grande e sysadmins | 2019 | Atual |
| Heroku (PaaS) | Recomendado a quem não tem sysadmin | 2016-2019 | Alternativas: Render, Fly, Railway |
| Cloudinary + CDN | Uploads e assets | 2016 | Rails: Active Storage |
| Slack | Ótimo; pague se time pequeno | 2016 | — |
| Rocket.chat | "Bom o suficiente", depois descartado (lento) | 2016 | Reavaliar |
| Mattermost | Preferido (Go, testes, UI rápida) | 2016 | Atual |
| MongoDB | Só com replica set; prefere PostgreSQL em instalações pequenas | 2016-2019 | — |
| PostgreSQL | Banco padrão nos setups | 2014-2019 | Atual |
| TextMate → Sublime/Atom → Vim; VS Code | Editores | 2009 → 2014 → 2019 | VS Code padrão; Atom morto |
| ag (silver searcher) | Melhor que grep/ack | 2014 | ripgrep |
| Keynote | Melhor que PowerPoint; depois aceitou PowerPoint | 2010 → 2017 | — |
| Office | Insubstituível (LibreOffice/Google Docs não chegam perto) | 2015-2019 | — |
| Blender, Kdenlive, Darktable | Criação no Linux | 2017 | Atuais |
| Licenças MIT/BSD | Na dúvida | 2020 | Atual |
| AGPL | Atenção em SaaS | 2020 | Atual |

## 5. Evolução das opiniões

- **Mac → Linux → Windows+VM → WSL2.** 2009: guia de Mac como plataforma ideal. 2015-11: dólar caro, recomenda PC com Linux, mas ainda acha o Mac superior. 2016-2017: deixa a Apple ("presa em 2010"), adota Arch/Manjaro no Dell XPS. 2017-11: Windows 10 como host com Linux em VM. 2019-07/09: "tanto faz com dinheiro"; WSL2 vira recomendação para dev web no Windows. (Cartões 2009-07-19, 2015-11-10, 2017-01-12, 2017-01-31, 2017-11-21, #56, #60.)
- **Windows para desenvolvimento.** 2014: "não use Windows" para nada além de Java/.NET. 2016: anúncio do WSL anima, preview decepciona, julho "está usável". 2018: ainda lento demais (I/O). 2019: WSL2 resolve. (2014-07-31, 2016-03-31, 2016-04-12, 2016-07-26, 2018-04-29, #60.)
- **Microsoft como empresa.** 2007 (entrevista): perdeu reputação. 2008/2011: "não sou fortemente contra", defende contra antitruste. 2016-2019: elogia a era Nadella. 2020: aponta a AWS como "a Microsoft dos anos 90". (2007-07-08, 2008-02-18, 2011-02-20, 2016-03-31, #73.)
- **Ambiente de dev isolado.** 2014-2016: Vagrant + Chef/VM completa ("sou old school", contra Docker no dev). 2017: Docker só em servidores, asdf no dev. 2019: Docker para serviços no dev, asdf para linguagens. (2014-07-28, 2016-09-21, 2017-10-24, #54.)
- **Gerenciador de versões.** RVM (2014-2016) → asdf (2017 em diante).
- **Editores.** TextMate (2009) → Sublime/Atom/Vim (2014) → Vim/GVim, com VS Code reconhecido como excelente (2019).
- **"Faça o que ama".** 2007: publica e endossa o discurso de Jobs. 2018: chama de "pior conselho"; reinterpreta como amar o próprio esforço. (2007-06-13, #8.)
- **Apresentações.** 2010: Keynote muito superior. 2017: superou o preconceito e usa PowerPoint.

## 6. Contradições e tensões

- **Docker no desenvolvimento:** 2016-2017 contra ("overhead não compensa"; "sou old school") × 2019 recomenda Docker para serviços no dev (#54). Conciliação: linguagens no asdf, serviços em container. [D]
- **Arch "para iniciantes" (2017) × Ubuntu para iniciantes (#54, 2019).** Arch para aprender; Ubuntu para começar sem atrito.
- **"Iniciante deve começar em máquina fraca" (#54) × "rodar dois sistemas exige hardware top" (2017-11-21).** Contextos diferentes (aprendizado × uso profissional com VM).
- **Auto-hospedagem para ter controle dos dados (2016) × "use PaaS/SaaS, não faça infra sozinho" (#48, 2019).** Ele tinha equipe e escala; a regra geral é SaaS.
- **AWS como caminho natural (#48) × AWS "a Microsoft dos anos 90" (#73).** Conveniência real vs. lock-in; decidir conscientemente.
- **"Estude por conta, sempre, inclusive de madrugada" (2007, #8) × sinais de cansaço que ele mesmo relata (#30, #58).** Use o princípio do esforço consistente com ritmo sustentável. [C]

## 7. O que está datado (e o substituto)

| Datado | Substituto em 2026 [C] |
|---|---|
| WSL1, ConEmu, VcXsrv/X410, fakeroot-tcp | WSL2 com systemd, Windows Terminal, WSLg |
| Vagrant + Chef Solo + Berkshelf para dev | Docker Compose, Dev Containers, mise/asdf |
| RVM | asdf ou mise |
| pacaur, yaourt, cower, Arch Anywhere, Antergos | yay/paru, archinstall, EndeavourOS |
| Bumblebee/primusrun/optirun | PRIME render offload (`prime-run`) |
| Unity, Tilix, YADR, Terminix | GNOME/KDE; Ghostty/WezTerm/Kitty; oh-my-zsh/starship |
| Atom, TextMate | VS Code, Zed, Neovim |
| ag (silver searcher) | ripgrep |
| Docker Machine, boot2docker | Docker Desktop, OrbStack, Colima |
| Heroku com plano grátis | Render, Fly.io, Railway, Kamal em VPS |
| Attachinary/Carrierwave/Paperclip | Active Storage (Rails) ou presigned URLs |
| forever/Upstart para Node | systemd, PM2, containers |
| `apt-key` | keyrings em `/etc/apt/keyrings` |
| Mongrel/Webrick em produção | Puma |
| Boot Camp, VirtualBox em Mac | Apple Silicon: Parallels, VMware Fusion, UTM |
| "macOS chegou ao fim" (2017) | Apple Silicon recolocou o Mac entre as melhores opções |
| Google Reader, Flash, Silverlight, Mesos, CentOS, LastPass | Leitores RSS atuais; HTML5; Kubernetes; Rocky/Alma; Bitwarden/1Password |

## 8. Índice

| Data | Título | URL | Cartão | Situação |
|---|---|---|---|---|
| 2007-01-27 | Off Topic: "Here's to the crazy ones ..." | https://akitaonrails.com/2007/01/27/off-topic-heres-to-the-crazy-ones/ | curto | Histórico |
| 2007-03-14 | Off Topic: Um Desabafo | https://akitaonrails.com/2007/03/14/off-topic-um-desabafo/ | completo | Atemporal |
| 2007-04-14 | Off Topic: Seja Arrogante! | https://akitaonrails.com/2007/04/14/off-topic-seja-arrogante/ | completo | Atemporal |
| 2007-06-13 | Off Topic: Steve Jobs, Discurso em Stanford, 2005 | https://akitaonrails.com/2007/06/13/off-topic-steve-jobs-discurso-em-stanford-2005/ | curto | Histórico |
| 2007-06-30 | Primeiro Aniversário | https://akitaonrails.com/2007/06/30/primeiro-aniversario/ | curto | Pessoal |
| 2007-07-08 | Hanselminutes: Entrevista com David Hansson e Martin Fowler | https://akitaonrails.com/2007/07/08/hanselminutes-entrevista-com-david-hansson-e-martin-fowler/ | completo | Atemporal (método) / Datado (tecnologias) |
| 2008-01-01 | Conversando com Adrian Holovaty | https://akitaonrails.com/2008/01/01/conversando-com-adrian-holovaty/ | completo | Histórico |
| 2008-01-19 | Off Topic: "I am Legend" - HORRÍVEL! | https://akitaonrails.com/2008/01/19/off-topic-i-am-legend-horrvel/ | curto | Pessoal |
| 2008-02-18 | Conversando com Scott Hanselman | https://akitaonrails.com/2008/02/18/conversando-com-scott-hanselman/ | completo | Histórico |
| 2009-07-19 | [Off-Topic] Comprei meu primeiro Mac, e agora? | https://akitaonrails.com/2009/07/19/off-topic-comprei-meu-primeiro-mac-e-agora/ | completo | Datado |
| 2009-11-18 | Conversando com Luke Kanies | https://akitaonrails.com/2009/11/18/conversando-com-luke-kanies/ | completo | Datado |
| 2009-11-18 | Conversando com Adam Jacob | https://akitaonrails.com/2009/11/18/conversando-com-adam-jacob/ | completo | Datado |
| 2010-10-31 | [Off-Topic] Dicas de Mac para Palestrantes | https://akitaonrails.com/2010/10/31/off-topic-dicas-de-mac-para-palestrantes/ | completo | Atemporal (regras) / Datado (detalhes) |
| 2011-02-20 | [Off-Topic] Desmistificando a Microsoft do "Mal" | https://akitaonrails.com/2011/02/20/off-topic-desmistificando-a-microsoft-do-mal/ | curto | Histórico |
| 2012-04-09 | Screencasts Liberados Gratuitamente! | https://akitaonrails.com/2012/04/09/screencasts-liberados-gratuitamente/ | curto | Histórico |
| 2012-04-20 | [Off-Topic] Comprei meu primeiro Mac, e agora? (Edição 2012) | https://akitaonrails.com/2012/04/20/off-topic-comprei-meu-primeiro-mac-e-agora-edicao-2012/ | curto | Datado |
| 2012-05-08 | [Off-Topic] Lendo com legendas sobre Kanjis em páginas japonesas | https://akitaonrails.com/2012/05/08/off-topic-lendo-com-legendas-sobre-kanjis-em-paginas-japonesas/ | curto | Obsoleto |
| 2013-04-01 | [Off-Topic] Restrições são libertadoras: menos é mais | https://akitaonrails.com/2013/04/01/off-topic-restricoes-sao-libertadoras-menos-e-mais/ | completo | Atemporal |
| 2014-07-06 | [Off-Topic] Alguém importante deixou a comunidade! E agora?? | https://akitaonrails.com/2014/07/06/off-topic-alguem-importante-deixou-a-comunidade-e-agora/ | completo | Atemporal |
| 2014-07-28 | [Small Bites] Vagrant + Ubuntu 14.04 + Chef Solo | https://akitaonrails.com/2014/07/28/small-bites-vagrant-ubuntu-14-04-chef-solo/ | completo | Obsoleto |
| 2014-07-31 | [Small Bites] IDEs e Editores, como escolher? | https://akitaonrails.com/2014/07/31/small-bites-ides-e-editores-como-escolher/ | completo | Datado |
| 2015-10-13 | Novo Layout (versão 2015) | https://akitaonrails.com/2015/10/13/novo-layout-versao-2015/ | curto | Histórico |
| 2015-11-10 | Situação Brasil: No Macs for the Rest of Us | https://akitaonrails.com/2015/11/10/situacao-brasil-no-macs-for-the-rest-of-us/ | completo | Datado |
| 2016-03-31 | [Off-Topic] Uma Nova Era para a Microsoft | https://akitaonrails.com/2016/03/31/off-topic-uma-nova-era-para-a-microsoft/ | completo | Histórico |
| 2016-04-12 | O Ano do Linux no Desktop, pela Microsoft?? | https://akitaonrails.com/2016/04/12/o-ano-do-linux-no-desktop-pela-microsoft/ | completo | Obsoleto |
| 2016-04-22 | [Off-Topic] Software Livre: Exercício de CAPITALISMO | https://akitaonrails.com/2016/04/22/off-topic-software-livre-exercicio-de-capitalismo/ | completo | Atemporal |
| 2016-07-26 | O Ano do Linux no Desktop - Está Usável! | https://akitaonrails.com/2016/07/26/o-ano-do-linux-no-desktop-esta-usavel/ | completo | Obsoleto |
| 2016-07-28 | Atualizando Meus Posts Antigos Sobre Uploads | https://akitaonrails.com/2016/07/28/atualizando-meus-posts-antigos-sobre-uploads/ | completo | Atual (princípios) |
| 2016-08-09 | Moving away from Slack into Rocket.chat. Good Enough. | https://akitaonrails.com/2016/08/09/moving-away-from-slack-into-rocket-chat-good-enough/ | completo | Datado |
| 2016-08-12 | Hackeando o Mattermost Team Edition | https://akitaonrails.com/2016/08/12/hackeando-o-mattermost-team-edition/ | completo | Datado |
| 2016-08-13 | Escolhendo MatterMost no lugar de Rocket.chat e Slack | https://akitaonrails.com/2016/08/13/escolhendo-mattermost-no-lugar-de-rocket-chat-e-slack/ | completo | Datado |
| 2016-09-21 | Ubuntu 16.04 LTS Xenial no Vagrant com Vmware Fusion | https://akitaonrails.com/2016/09/21/ubuntu-16-04-lts-xenial-no-vagrant-com-vmware-fusion/ | completo | Obsoleto |
| 2017-01-06 | Customizando o Fedora 25 para Desenvolvedores | https://akitaonrails.com/2017/01/06/customizando-o-fedora-25-para-desenvolvedores/ | completo | Datado |
| 2017-01-10 | Arch Linux: A Melhor Distro de Todas | https://akitaonrails.com/2017/01/10/arch-linux-a-melhor-distro-de-todas/ | completo | Datado |
| 2017-01-12 | Off-Topic: Por que Estamos Todos Migrando para Longe da Apple? | https://akitaonrails.com/2017/01/12/off-topic-por-que-estamos-todos-migrando-para-longe-da-apple/ | completo | Histórico |
| 2017-01-31 | Do MacBook Pro para o Dell XPS: Arch Linux para Usuários Criativos | https://akitaonrails.com/2017/01/31/do-macbook-pro-para-o-dell-xps-arch-linux-para-usuarios-criativos/ | completo | Datado |
| 2017-03-14 | Habilitando a GPU Optimus NVIDIA no Dell XPS 15 com Linux | https://akitaonrails.com/2017/03/14/habilitando-a-gpu-optimus-nvidia-no-dell-xps-15-com-linux/ | curto | Obsoleto |
| 2017-06-21 | Começando com Blender | https://akitaonrails.com/2017/06/21/comecando-com-blender/ | completo | Datado |
| 2017-10-24 | Substituindo rvm, rbenv, nvm e outros pelo asdf | https://akitaonrails.com/2017/10/24/substituindo-rvm-rbenv-nvm-e-outros-pelo-asdf/ | completo | Atual |
| 2017-11-21 | Da Microsoft para a Apple e de Volta | https://akitaonrails.com/2017/11/21/da-microsoft-para-a-apple-e-de-volta/ | completo | Datado |
| 2018-04-29 | Rodando Arch Linux sobre o Windows 10! | https://akitaonrails.com/2018/04/29/rodando-arch-linux-sobre-o-windows-10/ | completo | Obsoleto |
| 2018-09-06 | [Akitando] #8 - Procure o que você Ama ... SÓ QUE NÃO! | https://akitaonrails.com/2018/09/06/akitando-8-procure-o-que-voce-ama-so-que-nao/ | completo | Atemporal |
| 2018-09-25 | [Akitando] #13 - Consertando Justice League | https://akitaonrails.com/2018/09/25/akitando-13-consertando-justice-league/ | curto | Pessoal |
| 2018-09-27 | [Akitando] #14 - Consertando The Last Jedi | https://akitaonrails.com/2018/09/27/akitando-14-consertando-the-last-jedi/ | curto | Pessoal |
| 2018-11-29 | [Akitando] #30 - Minha Máquina do Tempo / Meus Sites de Anime | https://akitaonrails.com/2018/11/29/akitando-30-minha-maquina-do-tempo-meus-sites-de-anime/ | curto | Atemporal (backups) |
| 2019-04-10 | [Akitando] #47 - Entendendo "Devops" (Parte 1) | https://akitaonrails.com/2019/04/10/akitando-47-entendendo-devops-para-iniciantes-em-programacao-parte-1-serie-comecando-aos-40/ | completo | Atemporal |
| 2019-04-17 | [Akitando] #48 - Entendendo "Devops" (Parte 2) | https://akitaonrails.com/2019/04/17/akitando-48-entendendo-devops-para-iniciantes-em-programacao-parte-2-serie-comecando-aos-40/ | completo | Atual |
| 2019-07-12 | [Akitando] #54 - O Guia DEFINITIVO de UBUNTU para Devs Iniciantes | https://akitaonrails.com/2019/07/12/akitando-54-o-guia-definitivo-de-ubuntu-para-devs-iniciantes/ | completo | Atual |
| 2019-07-24 | [Akitando] #56 - Falando um pouco de MAC, LINUX e WINDOWS | https://akitaonrails.com/2019/07/24/akitando-56-falando-um-pouco-de-mac-linux-e-windows-qual-eu-devo-escolher/ | completo | Atual |
| 2019-08-07 | [Akitando] #58 - Aniversário de UM ANO!! | https://akitaonrails.com/2019/08/07/akitando-58-aniversario-de-um-ano-bastidores-do-canal/ | curto | Pessoal |
| 2019-09-04 | [Akitando] #60 - Entendendo WSL 2 | https://akitaonrails.com/2019/09/04/akitando-60-entendendo-wsl-2-e-uma-curta-historia-sobre-windows-nt/ | completo | Atual |
| 2019-09-26 | [Akitando] #62 - Aprendendo "Fotografês" | https://akitaonrails.com/2019/09/26/akitando-62-aprendendo-fotografes-brinquedos-de-miami/ | curto | Atemporal |
| 2020-03-04 | [Akitando] #73 - RANT: A Realidade do "Software Livre" | https://akitaonrails.com/2020/03/04/akitando-73-rant-a-realidade-do-software-livre/ | completo | Atual |
