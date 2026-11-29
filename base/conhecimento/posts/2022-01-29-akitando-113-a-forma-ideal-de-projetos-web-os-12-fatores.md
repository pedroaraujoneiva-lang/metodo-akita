# [Akitando] #113 - A Forma Ideal de Projetos Web | Os 12 Fatores

- **Fonte:** https://akitaonrails.com/2022/01/29/akitando-113-a-forma-ideal-de-projetos-web-os-12-fatores/ · vídeo https://www.youtube.com/watch?v=gpJgtED36U4
- **Data:** 29/01/2022 · **Tipo:** transcrição Akitando #113
- **Situação em 2026:** Atemporal (os 12 fatores e o fluxo testes → CI → deploy contínuo) · a recomendação "comece no Heroku" está Datada (fim do plano grátis em 2022; o futuro do Heroku sob a Salesforce precisa ser conferido).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Todo projeto web deve seguir os 12 fatores (código em Git, dependências declaradas, configuração em variáveis de ambiente, serviços externos, processos sem estado, logs em STDOUT etc.) e ser entregue por testes + integração contínua + CI + deploy contínuo; isso não garante escala, mas sem isso não escala.

## Quando a LLM deve consultar este cartão
- Montar a estrutura inicial de um projeto web (qualquer linguagem).
- Escolher onde hospedar (PaaS tipo Heroku × VPS × Kubernetes).
- Decidir onde guardar uploads, logs, sessões e configuração.
- Configurar pipeline de CI/CD, staging e feature flags.
- Explicar ao PM por que "funciona na minha máquina" não basta.
- Planejar escalabilidade (conexões de banco, réplicas, cache).

## Regras práticas
1. **Código:** todo código e configuração de deploy fica num repositório Git; nada é editado direto no servidor (SSH/FTP), porque o que não está no Git se perde e não dá para reconstruir. [A]
2. **Dependências:** declare todas num manifesto (`package.json`, `composer.json`, `Gemfile`...) e instale com o mesmo comando em dev e em produção; não dependa de pacote do sistema operacional da máquina. [A] Use também o arquivo de lock para fixar versões. [C]
3. **Configuração:** tudo que muda entre ambientes (senha de banco, chaves, URLs) vai em variáveis de ambiente (`.env` em dev); tenha no mínimo os ambientes desenvolvimento, teste e produção. Em teste, não mande SMS/e-mail de verdade, só registre no log. [A]
4. **Backing services:** banco, Redis, filas, e-mail são serviços externos acessados por URL. Não instale MySQL, Redis e RabbitMQ juntos na mesma máquina da aplicação. Em dev, rode cada um num container com Docker Compose; isso também denuncia conexões "localhost" fixas no código. [A]
5. **Build, release, run:** gere uma imagem imutável a cada deploy (como `docker build` ou `git push heroku`). Assim o rollback é trocar de imagem. [A]
6. **Sem estado:** a aplicação nunca grava no disco do container. Uploads vão para S3/Azure Blob/GCS; dados para Postgres/Redis; logs para um serviço externo. Tudo dentro do container é efêmero e some no próximo deploy. [A]
7. **Port binding:** todo serviço fica exposto numa porta. Tarefas agendadas não usam o `cron` local do servidor; use um serviço/agendador externo acessado pela rede. [A] (Hoje há agendadores nativos das plataformas, como Heroku Scheduler, cron jobs do Kubernetes ou filas com agendamento. [C])
8. **Concorrência:** escale horizontalmente (mais processos/containers) atrás de um balanceador de carga (NGINX, HAProxy, ou o da plataforma). Threads e I/O assíncrono ajudam, mas a máquina tem limite. [A]
9. **Descartabilidade:** containers devem poder ser derrubados e recriados a qualquer hora (estude SIGTERM, shutdown gracioso, rolling restart). Servidor invadido não se conserta: apaga e reinstala por script, sem perder dados. [A]
10. **Paridade dev/prod:** dev, staging e produção o mais parecidos possível, com deploy frequente (vários por semana ou por dia), nunca releases mensais. [A]
11. **Logs:** escreva logs no STDOUT, nunca em arquivo com rotação dentro do container; a plataforma coleta e envia para um serviço (Papertrail, Logstash/Kibana). [A]
12. **Processos admin:** tarefas pontuais (console, migração) rodam num container separado e descartável com a mesma imagem (`heroku run bash`), nunca via SSH num container web. [A]
13. **Testes obrigatórios:** toda funcionalidade e toda correção de bug vem com no mínimo testes unitários; para bug, escreva um teste que reproduz o bug. Pull request sem teste é rejeitado. [A]
14. **Integre todo dia:** pelo menos uma vez por dia faça pull, rebase do seu branch e rode os testes; quanto mais demora, piores os conflitos. [A]
15. **CI:** cada push dispara build e testes num servidor (GitLab CI, CircleCI; hoje também GitHub Actions [C]). O branch `main` tem que estar sempre funcionando; trabalho inacabado fica em branches. [A]
16. **Deploy contínuo:** testes passaram → deploy automático para staging; produção pode ser automática ou liberada manualmente por QA. [A]
17. **Feature flags:** funcionalidade longa entra escondida atrás de uma flag (variável de ambiente ou permissão por usuário), para integrar cedo sem expor ao usuário. [A]
18. **Não construa "para o caso de":** não faça hoje o que não precisa hoje; todo software desnecessário é um buraco de segurança esperando (exemplo: Log4j). [A]
19. **Escala não é automática:** cada servidor de banco aceita um número máximo de conexões; muitos containers web esgotam o banco. Mitigue com cache (Redis) e réplicas só de leitura, sabendo que réplicas também têm limite de sincronização. [A] Um pooler de conexões como PgBouncer também ajuda. [C]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Comece no Heroku, mesmo com dinheiro; não vá direto para Kubernetes | Simples, seguro, sem aprisionamento; infra própria só com dados de uso que justifiquem | 2022 | A lógica sim (PaaS primeiro). O Heroku em si perdeu plano grátis em nov/2022 e seu futuro precisa ser conferido; alternativas: Render, Fly.io, Railway [C] |
| O custo do Heroku se compara ao salário de um devops, não ao preço da máquina EC2 | Você paga pela pessoa que não precisa contratar | 2022 | Sim, como raciocínio |
| Dokku ou PaaS caseiro nunca é "instalou e esqueceu" | Precisa de alguém de infra mantendo | 2022 | Sim [A]; em 2025 ele mesmo passa a usar ferramentas de homelab, ver cartões de 2025 [D] |
| Firebase/App Engine aprisionam | Você programa para a plataforma e não sai mais | 2022 | Sim |
| Framework que não facilita os 12 fatores é um péssimo framework | Todos os modernos facilitam | 2022 | Sim |
| Qualidade do software é proporcional à qualidade da comunicação da equipe | Bugs refletem equipe disfuncional, não ferramenta | recorrente | Sim |
| Log4j foi "estupidez" de biblioteca que faz demais | Log deveria só escrever em STDOUT | dez/2021 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Heroku | PaaS: deploy por `git push`, dynos, add-ons, pipelines | Começo de projeto web | Quando o custo por dyno não compensa e já há dados de uso e equipe de infra | Nuvem | Datado; conferir status [C] |
| Docker / Docker Compose | Rodar cada serviço num container, em dev | Sempre em dev multi-serviço | — | Linux, macOS, Windows (WSL2) | Atual |
| Kubernetes | Orquestração; "Heroku privado" | Só com escala e equipe que justifiquem | Projetos pequenos | Nuvem/servidor | Atual |
| Dokku | "Heroku light" num VPS | Quem aceita manter a infra | Quem não tem tempo de infra | Linux | Atual (alternativas: Coolify, Kamal [C]) |
| Papertrail, Logstash/Kibana | Coletar logs | Sempre em produção | — | Serviço | Atual |
| S3, Azure Blob, Google Cloud Storage | Arquivos e uploads | Sempre que precisa persistir arquivo | — | Nuvem | Atual |
| Redis | Cache, aliviar o banco | Leituras repetidas | Como banco principal | Qualquer | Atual |
| NGINX, HAProxy | Balanceador de carga | Mais de um servidor web | — | Linux | Atual |
| GitLab CI, CircleCI | Integração contínua | Todo projeto | — | Serviço | Atual (+ GitHub Actions [C]) |
| Google App Engine, Firebase | PaaS proprietário | Protótipo descartável [D] | Quando quer independência | Nuvem Google | Atual, mesmo risco de aprisionamento |

## Receitas e comandos
- Deploy: `git push heroku main`. Console isolado: `heroku run bash`. Banco: `heroku pg:psql`. [A]
- Pipeline mínimo: push → CI builda imagem (Dockerfile) e roda testes → se passar, deploy automático para staging → QA aprova → produção. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "onde hospedo o app novo?", ele tenderia a um PaaS gerenciado, não a Kubernetes nem VPS barato, porque o barato cai na hora que mais precisa. [A]
- Se o PM pedir "guarda as fotos dos usuários", ele usaria armazenamento de objetos (S3), nunca uma pasta no servidor. [A]
- Se o PM disser "a funcionalidade vai levar semanas", ele integraria todo dia atrás de feature flag, não num branch longo. [A]
- Se o PM pedir "deixa preparado para o futuro", ele recusaria a abstração extra até a necessidade aparecer. [A]
- Se o PM perguntar "vai aguentar muitos acessos?", ele olharia primeiro o banco (conexões, cache, réplicas), não só o número de servidores. [A]
- Se o projeto herdado for bagunçado, ele melhoraria um fator por vez, com a equipe comprometida a não aumentar a sujeira. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** os 12 fatores e as 4 regras (testes, integração, CI, deploy contínuo) continuam sendo o padrão.
- **Concordo em parte:** "comece no Heroku". O princípio de PaaS primeiro vale, mas o Heroku ficou caro para projeto pequeno; Render, Fly.io, Railway ou Kamal num VPS são opções comuns. Ganha-se preço, perde-se parte da maturidade dos add-ons.
- **Concordo em parte:** "PR sem teste é sempre rejeitado, sem exceções". Bom padrão; em protótipo descartável de PM, testes do caminho crítico bastam no começo (o próprio Akita, no #119 e no #130, aceita protótipos e provas de conceito descartáveis antes de se comprometer com testes).
- **Discordo / alternativa:** "nunca use cron". Num app de um servidor só, um cron simples pode bastar; a regra importa quando há vários containers.

## Correções
| No original | Correto |
|---|---|
| MySQL costuma estar na porta 3601 | Porta padrão do MySQL é 3306 |
| `compose update` | `composer install` (ou `composer update` para atualizar versões) |
| "extritamente" | estritamente |

## Termos explicados para o PM
- **PaaS (plataforma como serviço):** você entrega o código e a plataforma cuida dos servidores. Como alugar um apartamento mobiliado em vez de construir a casa.
- **Container:** caixa isolada com o programa e tudo que ele precisa; descartável.
- **Stateless (sem estado):** o servidor não guarda nada importante; se morrer, outro igual assume.
- **Staging:** cópia do ambiente de produção para testar antes de liberar.
- **CI (integração contínua):** robô que roda os testes a cada mudança.
- **Feature flag:** interruptor que liga uma funcionalidade só para alguns usuários.
- **Réplica de leitura:** cópia do banco que só responde consultas, para dividir a carga.

## Ligações
- [Akitando] #130 - Rant: Projetos, TESTES e Estimativa (sobre testes e integração contínua): https://akitaonrails.com/2022/10/25/akitando-130-rant-projetos-testes-e-estimativa-rated-r/
- [Akitando] #149 - Docker Compose, Postgres, testes de carga (limites de conexões na prática): https://akitaonrails.com/2023/12/16/akitando-149-configurando-docker-compose-postgres-com-testes-de-carga-parte-final-da-rinha-de-backend/
