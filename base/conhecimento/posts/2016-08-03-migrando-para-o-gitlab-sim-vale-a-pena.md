# Migrando para o GitLab! Sim, vale a pena!

- **Fonte:** https://akitaonrails.com/2016/08/03/migrando-para-o-gitlab-sim-vale-a-pena/
- **Data:** 03/08/2016 · **Tipo:** tutorial
- **Situação em 2026:** Datado · preços, versões (GitLab 8.x, docker-machine, gitlab-ci-multi-runner) e a própria conta mudaram; a lógica de calcular custo de SaaS x auto-hospedado e CI com autoscale continua útil.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para uma empresa com dezenas de devs, hospedar o próprio GitLab CE com CI (GitLab Runner com autoscale) numa nuvem barata saía de 4x a 11x mais barato que GitHub + Travis, com qualidade parecida.

## Quando a LLM deve consultar este cartão
- Decidir entre GitHub, GitLab (SaaS ou auto-hospedado) ou Bitbucket.
- Montar integração contínua (CI) e decidir quantos builds simultâneos ter.
- Configurar um servidor Linux novo na nuvem (swap, locale, atualizações automáticas).
- Fazer conta de custo "pagar serviço x hospedar sozinho".

## Regras práticas
1. Antes de escolher plataforma, faça a planilha: custo por usuário, por repositório e de CI, para o **seu** tamanho de time. A conta muda muito com 8, 30 ou 100 devs. [A]
2. Reserve cerca de 1 semana de um programador mediano para migrar e configurar; inclua esse custo na conta. [A]
3. Faça primeiro uma instalação descartável para "sentir" o ambiente, só depois migre tudo. [A]
4. Comece pela instalação mais fácil (imagem pronta de um clique), com pelo menos 4 GB de RAM. [A]
5. Não economize em builds simultâneos de CI: fila de build faz o time evitar ou ignorar testes, e a qualidade cai. [A]
6. Use autoscale no CI (máquinas criadas por demanda e cobradas por hora), com cache de dependências e espelho de imagens Docker na mesma rede privada e mesma região. [A]
7. Exija que o merge request só possa ser aceito se o build passar. [A]
8. Em todo servidor Linux novo na nuvem: crie swap, ajuste `swappiness`, configure locale UTF-8 e ligue atualização automática de segurança. [A]
9. Importar de GitHub é lento por causa de limite de taxa da API; planeje horas por projeto grande. Do Bitbucket, o importador trazia quase só o código. [A, datado]
10. Prefira software que seja um monólito simples e entendível (como o GitLab: Rails, jQuery, Sidekiq+Redis) quando você pretende mantê-lo ou contribuir. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| GitLab + Runner + Digital Ocean é "grande vitória" | 4x–11x mais barato | 2016, GitHub mudando para cobrança por usuário; Travis caro | A conta precisa ser refeita; GitHub Actions mudou o cenário [C] |
| GitHub é o único monopólio real de repositórios | Todo open source está lá | 2016 (Microsoft comprou em 2018) [C] | Em boa parte sim |
| Bitbucket nunca foi competição séria | Atlassian prioriza Jira/Confluence | 2016 | Sim [C] |
| Ter boa suíte de testes automatizados é inegociável | Qualidade cai sem feedback rápido | Atemporal | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| GitLab CE | Repositórios, issues, merge requests, CI | Empresa que quer controle/auto-hospedagem | Time pequeno sem quem administre servidor [C] | Linux (pacote Omnibus) | Atual |
| GitLab Runner | Executa o CI em contêineres Docker | Sempre com GitLab | — | Linux | Atual (nome `gitlab-runner`; autoscale hoje via plugins "fleeting", docker-machine foi descontinuado) [C] |
| GitHub | Hospedagem de código | Open source, padrão de mercado | — | SaaS | Atual; GitHub Actions dá CI incluído [C] |
| Travis CI / CircleCI / Semaphore | CI como serviço | — | Custo alto por builds simultâneos | SaaS | Travis perdeu relevância [C] |
| Digital Ocean | Máquinas virtuais baratas | Servidores pequenos | — | IaaS | Atual |
| Minio | Clone do S3 (armazenamento de arquivos) auto-hospedado | Cache de CI | — | Docker | Atual (mudou licença para AGPL e reduziu edição livre — conferir) [C] |
| Docker registry mirror | Cache local de imagens | Acelerar builds | — | Docker | Atual |
| Code Climate | Qualidade de código | Integra com qualquer CI | — | SaaS | Existe [C] |

## Receitas e comandos
- Reconfigurar GitLab após mudar `/etc/gitlab/gitlab.rb`: `sudo gitlab-ctl reconfigure` e `sudo gitlab-ctl restart`. Console: `gitlab-rails console`. [A]
- Swap num servidor novo (Ubuntu, como root): `fallocate -l 4G /swapfile; chmod 600 /swapfile; mkswap /swapfile; swapon /swapfile`; `vm.swappiness=10` e `vm.vfs_cache_pressure=50` em `/etc/sysctl.conf`; linha `/swapfile none swap sw 0 0` no `/etc/fstab`. [A]
- Atualização automática de segurança: `sudo dpkg-reconfigure --priority=low unattended-upgrades`. [A]
- `.gitlab-ci.yml` básico: imagem Docker, `services` (postgres, redis), `cache` de gems, `before_script` (bundle, db:create db:migrate) e `test` com `rspec`. [A]
- Autoscale no `config.toml`: `concurrent` (limite global), `limit` por runner, `IdleCount`, `IdleTime`, `MaxBuilds`, cache S3 apontando para o Minio. [A; sintaxe atual mudou, conferir docs C]

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "onde guardamos o código e rodamos testes?", ele faria a conta de custo para o tamanho do time e pesaria auto-hospedar. [A]
- Se o CI estiver lento ou com fila, ele aumentaria a concorrência de builds antes de cortar testes. [A]
- Se houver opção open source madura que economiza muito, ele tende a adotá-la e contribuir. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** fazer a conta; CI rápido e obrigatório no merge; configurar o básico de qualquer servidor.
- **Concordo em parte:** auto-hospedar. Para time pequeno (como o do PM), GitHub com Actions ou GitLab.com gratuito costuma sair mais barato que o tempo de alguém administrando servidor, backups e segurança. [C]
- **Discordo / alternativa:** o custo de manter (atualizações, incidentes, backup) não entrou na planilha; inclua. [C]

## Correções
| No original | Correto |
|---|---|
| "USD 10.560 a mais por ano" (100 devs) | USD 10.560 é o **total** anual no plano novo (880 × 12); o aumento sobre os USD 5.400 atuais é ~USD 5.160/ano |
| Runner: "USD 840" por ano | 3 máquinas de USD 10/mês dão USD 360/ano; os USD 840 provavelmente incluem máquinas extras (não explicado) |
| Omnibus: "tudo é orquestrado com Docker" | O pacote Omnibus é orquestrado por receitas Chef (`gitlab-ctl reconfigure`), não Docker [C] |

## Termos explicados para o PM
- **CI (integração contínua):** robô que roda todos os testes a cada envio de código e avisa se algo quebrou.
- **Runner:** a máquina "operária" que executa esses testes.
- **Autoscale:** criar e apagar máquinas sozinho conforme a demanda, pagando por hora.
- **Merge request / pull request:** pedido para juntar uma alteração ao código principal, com revisão.
- **Swap:** espaço em disco usado como memória extra quando a RAM acaba.
- **SaaS:** software que você aluga pela internet em vez de instalar.

## Ligações
- 3 Meses de GitLab. A Era do SaaS Híbrido: https://akitaonrails.com/2016/11/16/3-meses-de-gitlab-a-era-do-saas-hibrido/
- SmallTips: Rodando o GitLab CI Runner Localmente (2018)
- Post de 2007 sobre Git x Subversion: /2007/09/22/jogar-pedra-em-gato-morto-por-que-subversion-no-presta/
