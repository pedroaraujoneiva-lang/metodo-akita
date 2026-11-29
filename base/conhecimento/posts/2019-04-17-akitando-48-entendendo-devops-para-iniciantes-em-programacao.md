# [Akitando] #48 - Entendendo "Devops" para Iniciantes em Programação (Parte 2) | Série "Começando aos 40"

- **Fonte:** https://akitaonrails.com/2019/04/17/akitando-48-entendendo-devops-para-iniciantes-em-programacao-parte-2-serie-comecando-aos-40/ · vídeo https://www.youtube.com/watch?v=mcwnQVAn0pw
- **Data:** 17/04/2019 · **Tipo:** transcrição Akitando #48
- **Situação em 2026:** Atual · IaaS/PaaS/SaaS, containers (cgroups, namespaces, union FS), Docker, Docker no Mac/Windows via VM, 12 fatores e Kubernetes continuam corretos. Envelheceram: Docker Machine (descontinuado), plano gratuito do Heroku (fim em 2022), Kubernetes já sem Docker como runtime (dockershim removido em 2022, como ele previu). O catálogo marcou "Datado".
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
A AWS transformou servidor em software (cobrança por hora e controle por API), o Heroku inventou o PaaS e educou devs com os 12 fatores, e Docker padronizou containers (o kernel Linux isolando processos, não virtualização); quem não tem sysadmin deve usar PaaS e SaaS em vez de montar infraestrutura.

## Quando a LLM deve consultar este cartão
- Decidir onde hospedar um app do PM (PaaS, VPS, AWS, Kubernetes).
- Decidir se monta serviço próprio (e-mail, Redis, upload) ou contrata SaaS.
- Explicar Docker, Docker Compose, Kubernetes.
- Definir boas práticas de arquitetura de app web (12 fatores, escala horizontal).
- Avaliar se vale quebrar em microsserviços.

## Regras práticas
1. Dev sem experiência de sysadmin, sem ninguém de infraestrutura em tempo integral: use PaaS (Heroku na época). Não compare só centavos por hora; compare com o custo de um sysadmin pela vida toda da aplicação. "Não tente fazer infra sozinho se nunca fez." [A]
2. Se o app não paga a conta do PaaS, o problema é o negócio, não a hospedagem. [A]
3. Não monte o que é SaaS maduro: e-mail (SendGrid, Mailgun), Redis gerenciado, cache, upload/imagens (Cloudinary), monitoramento (New Relic), logs (Papertrail). [A]
4. Siga os 12 fatores (12factor.net): app sem estado, configuração em variáveis de ambiente, escala horizontal com mais containers em vez de máquina maior. [A]
5. Recursos limitados (dyno de 512 MB) revelam código ruim; não use máquina maior como muleta. [A]
6. Microsserviços só com motivo real (ex.: a aplicação não cabe num container); não quebre em dezenas sem necessidade. [A]
7. Um processo por container (um para PostgreSQL, outro para Redis, outro para NGINX); use imagens base pequenas (Alpine); orquestre localmente com Docker Compose. [A]
8. Docker não é VM: usa cgroups, namespaces e union filesystem do kernel Linux; no Windows/Mac sempre roda dentro de uma VM Linux, portanto com perda de desempenho. [A]
9. Kubernetes é para orquestrar infraestrutura grande (multi-zona, federação); para começar, Compose basta. Para ser sysadmin moderno, aprenda Docker, Kubernetes em nuvem de verdade e, acima de tudo, Linux. [A]
10. Sysadmin bom é paranoico: confere duas vezes, redundância, backup do backup, testa restauração, monitora. Um erro de digitação num script enviado a dezenas de servidores pode derrubar tudo. [A]
11. Git é obrigatório para qualquer desenvolvedor. [A]
12. Dados ultrassensíveis (governo, saúde, finanças): nuvem privada (OpenStack, OpenShift). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Heroku é a recomendação para quem não tem sysadmin | Usabilidade, add-ons integrados, banco gerenciado | 2019 | O princípio sim; em 2026 Heroku encolheu; Render, Fly.io, Railway, ou Kamal num VPS [C] |
| A história da infra web divide-se em antes e depois da AWS | Cobrança por uso e API | 2019 | Sim |
| Buildpacks do Heroku eram o "Dockerfile" 5 anos antes | Containers proprietários | 2019 | Sim (Cloud Native Buildpacks hoje) [C] |
| Futuro do Docker incerto com Kubernetes | Kubernetes tirando o Docker do runtime | 2019 | Acertou em parte: Docker vive como ferramenta de dev; containerd no Kubernetes [C] |
| ITIL é o "waterfall" da infraestrutura | Burocracia | 2019 | Opinião coerente com 2009 |
| Contra microsserviços sem motivo | — | 2019 | Sim; ele reforça isso em anos seguintes [D] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| AWS (EC2, S3, SQS, EBS) | IaaS | Controle total, escala | Sem conhecimento de infra | Nuvem | Atual |
| Azure, Google Cloud | IaaS concorrentes | — | — | Nuvem | Atuais |
| Linode, DigitalOcean | VPS | Apps simples, custo previsível | — | Nuvem | Atuais (Linode = Akamai) [C] |
| Heroku (dynos, buildpacks, add-ons) | PaaS | Sem sysadmin | Custo alto em escala | Nuvem | Ativo; sem plano grátis [C] |
| OpenStack, OpenShift, Cloud Foundry, Eucalyptus | Nuvem privada | Dados sensíveis | Pequenas empresas | Data center | OpenShift atual; Eucalyptus morto [C] |
| SendGrid, Mailgun, RedisLabs, Memcachier, Cloudinary, New Relic, Papertrail, CloudAMQP | SaaS | Sempre que maduro | Montar o seu sem motivo | Nuvem | Maioria ativa [C] |
| cgroups, namespaces, LXC | Base de containers | — | — | Linux | Atuais |
| Docker, Dockerfile, Docker Compose | Containers | Empacotar e rodar serviços | Achar que é VM | Linux (nativo); VM no Mac/Windows | Atuais |
| Docker Machine | Provisionar hosts Docker | — | — | — | Descontinuado [C] |
| Kubernetes (GKE, EKS), Swarm, Mesos, Nomad | Orquestração | Escala grande, equipe dedicada | Projeto pequeno | Nuvem | Kubernetes padrão; Mesos aposentado [C] |
| Alpine, CoreOS | Imagens base mínimas | Containers | — | — | Alpine atual; CoreOS → Fedora CoreOS [C] |
| OCI, gVisor, Kata Containers | Padrões e runtimes alternativos | — | — | — | Atuais |
| Git / GitHub | Versionamento | Sempre | SourceSafe, ClearCase, CVS | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "onde coloco meu app?", sem equipe de infra: PaaS + bancos gerenciados + SaaS. [A]
- Se o PM quiser Kubernetes para um MVP: não. [D, coerente com #47]
- Se o app não cabe no container/plano: primeiro otimizar e cortar gordura, depois particionar. [A]
- Se alguém disser que Docker no Mac é mais leve que VM: explicar que roda numa VM. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** PaaS/SaaS para quem não tem infra, 12 fatores, um processo por container, microsserviços só com motivo.
- **Atualização:** alternativas ao Heroku em 2026 incluem Render, Fly.io, Railway; e o próprio ecossistema Rails (37signals) popularizou Kamal para deploy em VPS próprio, coerente com o lema "faça você mesmo quando já sabe". Avalie custo × conhecimento da equipe. [C]

## Termos explicados para o PM
- **IaaS/PaaS/SaaS:** alugar máquinas / alugar uma plataforma que roda seu código / alugar um software pronto.
- **12 fatores:** lista de boas práticas para apps web rodarem bem na nuvem.
- **Escala horizontal:** mais cópias pequenas do app, em vez de uma máquina gigante.
- **Orquestrador (Kubernetes):** sistema que liga, desliga e recria containers em muitas máquinas.
- **Union filesystem:** disco em camadas; cada mudança é uma camada nova por cima.

## Ligações
- [Akitando] #47 - Entendendo "Devops" para Iniciantes (Parte 1) · https://akitaonrails.com/2019/04/10/akitando-47-entendendo-devops-para-iniciantes-em-programacao-parte-1-serie-comecando-aos-40/
- Atualizando Meus Posts Antigos Sobre Uploads · https://akitaonrails.com/2016/07/28/atualizando-meus-posts-antigos-sobre-uploads/
- Moving away from Slack into Rocket.chat. Good Enough. · https://akitaonrails.com/2016/08/09/moving-away-from-slack-into-rocket-chat-good-enough/
