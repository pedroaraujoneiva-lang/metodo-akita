# [Akitando] #47 - Entendendo "Devops" para Iniciantes em Programação (Parte 1) | Série "Começando aos 40"

- **Fonte:** https://akitaonrails.com/2019/04/10/akitando-47-entendendo-devops-para-iniciantes-em-programacao-parte-1-serie-comecando-aos-40/ · vídeo https://www.youtube.com/watch?v=bwO8EZf0gLI
- **Data:** 10/04/2019 · **Tipo:** transcrição Akitando #47
- **Situação em 2026:** Atemporal · aula de história e conceitos (hospedagem compartilhada, LAMP, CGI/FastCGI, jails/containers, hypervisors tipo 1 e 2, paravirtualização, VT-x/AMD-V, VPS, gerência de configuração, "você não é o Netflix"); os conceitos não mudaram. O catálogo marcou "Datado".
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Infraestrutura evoluiu de servidores configurados à mão e hospedagem compartilhada para containers (o kernel "mente" para o processo), virtualização (o hypervisor "mente" para o sistema operacional) e infraestrutura como código; escolha ferramentas pelo seu tamanho, não pelo que Netflix ou Twitter usam.

## Quando a LLM deve consultar este cartão
- Explicar ao PM a diferença entre container, máquina virtual e VPS.
- Escolher entre hospedagem compartilhada, VPS, nuvem.
- Escolher ferramenta de automação (Ansible vs Chef/Puppet).
- Alguém propõe tecnologia "porque o Google/Twitter usa".
- Decidir o que fazer com servidor invadido ou com defeito inexplicável.

## Regras práticas
1. Em infraestrutura, as prioridades são confiabilidade e segurança; troca-se desempenho por confiabilidade. [A]
2. Container ≠ VM: container é o mesmo kernel restringindo e escondendo recursos de um processo (jails, zones, OpenVZ, depois Docker); VM simula a máquina e roda outro kernel via hypervisor. Container é mais leve; VM permite outro sistema operacional. [A]
3. Hypervisor tipo 1 roda direto no hardware (vSphere, Xen, Hyper-V); tipo 2 roda sobre um SO (VirtualBox, VMware Workstation, Parallels, QEMU). Instruções VT-x/AMD-V tornaram a virtualização quase nativa. [A]
4. Para um app web simples num VPS com deploys frequentes, use ferramenta sem agente via SSH (Ansible; antes, Capistrano/Fabric). Para frotas com papéis diferentes (web, banco, cache), gerência de configuração com receitas (Chef/Puppet). [A]
5. Máquina invadida ou com problema inexplicável: não conserte; destrua e recrie a partir da automação. Projete a arquitetura para isso. [A]
6. "Devíamos usar X porque o Twitter usa": ignore. Você não é o Netflix; não use Apache Mesos em 3 máquinas. [A]
7. Protocolos em texto aberto (Telnet, FTP, HTTP, SMTP sem TLS) são farejáveis; use SSH, SFTP, HTTPS, SMTP com TLS. [A]
8. Bons profissionais são "preguiçosos": automatizam o que repetem. [A]
9. Em hospedagem compartilhada, rodar o código do usuário dentro do processo do servidor web (mod_php) é rápido e inseguro; FastCGI com usuário próprio é mais seguro e gasta mais memória: troca clássica. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Devops" é difícil de definir: não é cargo, ferramenta, metodologia nem cultura, e é tudo isso | Melhor entender pelos problemas | 2019 | Sim |
| Ansible é evolução de Fabric, que clonou Capistrano | História | 2019 | Sim |
| Active Directory é das tecnologias que ele mais detestou | "Extensão do Registry para servidor" | 2019 | Opinião |
| Boas práticas de unicórnios só fazem sentido para eles | Escala e contexto únicos | 2019 | Sim, atemporal |
| Nunca foi sysadmin em tempo integral | Honestidade sobre a fonte | 2019 | Contexto |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Hospedagem compartilhada + cPanel (LAMP) | Sites pequenos baratos | WordPress/PHP simples | Apps com dependências próprias | Linux | Ainda existe (Locaweb, GoDaddy, Hostinger) [C] |
| Apache (virtual hosts, mod_php, FastCGI, suPHP) | Servidor web | — | — | Linux | Apache vivo; NGINX/Caddy mais comuns; PHP-FPM [C] |
| chroot, FreeBSD jails, Linux VServer, Solaris zones, OpenVZ | Isolamento de processos | Histórico | — | Unix | Base conceitual do Docker |
| VMware, Xen, Hyper-V, VirtualBox, Parallels, QEMU | Hypervisors | — | — | — | Atuais (KVM domina nuvem [C]) |
| VPS (imagens/snapshots) | Servidor virtual em minutos | Apps pequenos e médios | — | Nuvem | Atual (DigitalOcean, Hetzner, Linode) |
| CFEngine, Puppet, Chef | Gerência de configuração cliente-servidor | Frotas com papéis | 1 máquina | Linux | Em declínio [C] |
| Capistrano, Fabric, Ansible | Automação sem agente via SSH | Deploy de app web em VPS | — | Linux | Ansible atual; Kamal (37signals) para deploy de containers [C] |
| Telnet, FTP | Acesso/transferência sem criptografia | Nunca | Sempre | — | Obsoletos |
| SSH, SFTP | Acesso seguro | Sempre | — | — | Atuais |
| Apache Mesos | Orquestração (Twitter) | Escala gigante | Pequenas empresas | — | Aposentado em 2021 (Attic) [C] |
| Active Directory | Gestão de identidades Windows | Corporações Windows | — | Windows Server | Atual (Entra ID) [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM tem um app pequeno, ele indicaria VPS + Ansible (ou PaaS), não cluster. [A + D]
- Se um servidor foi invadido, ele recriaria do zero com automação. [A]
- Se alguém justificar tecnologia pelo uso em big tech, ele descartaria o argumento. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** conceitos, "você não é o Netflix", recriar em vez de consertar.
- **Atualização:** para o PM em 2026, as opções simples são PaaS (Render, Fly.io, Railway, Heroku) ou VPS com Kamal/Docker Compose; Kubernetes só com escala e equipe. [C]

## Termos explicados para o PM
- **Hypervisor:** "supervisor de sistemas operacionais"; finge ser o hardware para cada VM.
- **Container:** processo isolado que acha que está sozinho na máquina, mas divide o kernel.
- **VPS:** servidor virtual alugado, pronto em minutos.
- **Infraestrutura como código:** descrever servidores em arquivos versionados que uma ferramenta aplica.
- **Sniffing:** "escutar" o tráfego da rede para ler dados não criptografados.

## Ligações
- [Akitando] #48 - Entendendo "Devops" para Iniciantes (Parte 2) · https://akitaonrails.com/2019/04/17/akitando-48-entendendo-devops-para-iniciantes-em-programacao-parte-2-serie-comecando-aos-40/
- Conversando com Luke Kanies · https://akitaonrails.com/2009/11/18/conversando-com-luke-kanies/
- Conversando com Adam Jacob · https://akitaonrails.com/2009/11/18/conversando-com-adam-jacob/
