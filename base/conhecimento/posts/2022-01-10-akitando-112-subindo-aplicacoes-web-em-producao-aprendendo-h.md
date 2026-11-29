# [Akitando #112] Subindo Aplicações Web em Produção | Aprendendo HEROKU

- **Fonte:** https://akitaonrails.com/2022/01/10/akitando-112-subindo-aplicacoes-web-em-producao-aprendendo-heroku/
- **Data:** 10/01/2022 · **Tipo:** transcrição Akitando #112 (tutorial comentado)
- **Situação em 2026:** Datado · o fluxo de trabalho (git push → build de imagem → containers atrás de load balancer, config em variáveis de ambiente, lockfile, releases com rollback) é o padrão-ouro e continua atual; o Heroku em si perdeu o plano gratuito em nov/2022 (o `hobby-dev` citado não existe mais) e perdeu relevância para alternativas.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O jeito certo de colocar app web em produção é o do Heroku: código no Git, deploy por `git push`, app empacotado em imagem rodando em vários containers atrás de um balanceador, dependências travadas por lockfile, configuração e segredos em variáveis de ambiente, logs centralizados e rollback em um comando; FTP no servidor é parar no tempo.

## Quando a LLM deve consultar este cartão
- O PM pergunta "como colocamos isso no ar?" ou "precisamos de servidor?".
- Configurar deploy, variáveis de ambiente, segredos, `.env`.
- Escolher gerenciador de dependências e lockfile.
- Escalar uma aplicação web (mais instâncias) e entender os limites.
- Explicar load balancer, proxy reverso e containers ao PM.
- Planejar rollback e logs em produção.

## Regras práticas
1. Nunca atualize código direto no servidor por FTP/SSH nem configure tudo à mão numa máquina só (stack LAMP dos anos 90). Use deploy por Git e imagens reproduzíveis. [A]
2. Saber Git é básico; sem Git não há projeto moderno. Rode `git status` antes de todo commit e mantenha `.gitignore`. [A]
3. Toda dependência é declarada no arquivo do gerenciador da linguagem (Gemfile, package.json, composer.json, pom.xml/build.gradle, requirements.txt, go.mod, Cargo.toml) e travada por um lockfile que vai para o repositório e nunca é editado à mão. Nunca baixe biblioteca em zip para dentro do projeto. [A]
4. Configuração e segredos ficam em variáveis de ambiente. Localmente, `.env` (sempre no `.gitignore`) e um `.env.example` versionado. Nenhuma credencial jamais entra no Git. [A]
5. Declare como a aplicação roda num `Procfile` (web, worker) e teste localmente com foreman/goreman antes de subir. [A]
6. Rode a aplicação em ambiente restrito: se ela não cabe em ~512 MB de RAM, procure vazamento de memória ou desperdício antes de comprar máquina maior. [A]
7. Escalar instâncias não é bala de prata: o banco e os serviços de baixo também precisam aguentar. Use a escala horizontal principalmente para ajustar custo ao tráfego (menos instâncias de madrugada). [A]
8. Centralize logs de todas as instâncias num serviço pesquisável (Papertrail) e tenha alerta de erros (Rollbar). [A]
9. Console remoto em produção (`heroku run bash`, `rails console`) só para quem tem experiência: o que você roda no banco é permanente; arquivos criados lá somem. [A]
10. Use migrations do framework para criar e alterar tabelas; não crie tabelas à mão no console (o tutorial faz isso só por didática). [A]
11. Mantenha releases numeradas e saiba fazer rollback para a última versão boa em vez de consertar no sufoco. [A]
12. Banco gerenciado: escolha o tamanho com cuidado; mudar de plano depois não é trivial. [A]
13. Sistema sem acesso controlado sob pico (venda de ingresso, loteria) precisa de fila virtual na frente, e mesmo assim pode falhar se for mal implementado. [A]
14. Ative 2FA na conta da plataforma. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Quem não segue no mínimo os 12 fatores não é sênior | É o básico do básico | 2022 | Sim, como régua [D] |
| Heroku é o estado da arte de deploy; tudo (Docker, Compose, Dokku, Kubernetes) tenta imitá-lo | Heroku (2008) antecede o Docker (2013) | 2022 | O modelo sim; a plataforma perdeu espaço [C] |
| O mesmo tutorial de 2010 funciona em 2022 | Estabilidade da plataforma | 2022 | Em grande parte, mas sem plano grátis [C] |
| Para PHP novo, prefira Laravel a Symfony | Comunidade e ecossistema | 2022 | Sim, Laravel segue dominante [C] |
| Sistemas do Estado nunca serão tão bons quanto os melhores privados | Sem concorrência, sem incentivo | 2022 (Mega da Virada) | Opinião política dele; tratar como opinião |
| Software nunca está pronto; "tá funcionando, não mexe" cria ilhas radioativas | Integrações viram gambiarras | 2022 | Sim |
| Python: pip + requirements.txt "não é perfeito" | — | 2022 | Em 2026, uv/poetry com lockfile são o padrão de fato [C] |
| Papertrail e Rollbar em toda aplicação | Logs pesquisáveis e alerta | 2022 | Ideia vale; ferramentas variam [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Heroku | PaaS: deploy por git push, dynos, add-ons | Time pequeno que quer zero infraestrutura e aceita pagar mais | Orçamento apertado, necessidade de controle fino, custo em escala | CLI em Linux/Mac/Win | Sem plano grátis desde 2022; mercado migrou para Render, Fly.io, Railway e para deploy próprio em VPS (ex.: Kamal) [C, conferir situação atual] |
| heroku-cli | Login, create, logs, ps:scale, config, releases, pg:psql | Com Heroku | — | Arch: `yay -S heroku-cli`; Ubuntu: snap | Atual |
| Buildpacks | Montar a imagem a partir do código | Heroku, Cloud Native Buildpacks | Quando precisa controle total (Dockerfile) [C] | — | Atual (CNB) |
| Docker / Docker Compose | Containers locais, rede virtual, simular load balancer | Desenvolvimento e produção | — | Linux nativo; Mac/Win via VM | Atual |
| NGINX / HAProxy | Load balancer, proxy reverso | Na frente de várias instâncias | — | Linux | Atual |
| Procfile + foreman/goreman/forego/node-foreman | Declarar e rodar processos | Sempre | — | Qualquer | Atual |
| Composer, Bundler, npm/yarn, Maven/Gradle, pip, go mod, Cargo | Gerenciar dependências | Sempre o da linguagem | Baixar zip manual | Qualquer | Atual (yarn perdeu espaço para pnpm; Python para uv) [C] |
| `.env` / `.env.example` | Config local | Desenvolvimento | Produção (use env real) | Qualquer | Atual |
| Postgres gerenciado (Heroku Postgres) | Banco | Apps web | — | — | Atual (planos pagos) |
| Papertrail, Rollbar | Logs e erros | Toda app | — | SaaS | Atuais (alternativas: Sentry etc.) [C] |
| Laravel, Symfony | Frameworks PHP | Laravel para projeto novo | — | — | Atual |

## Receitas e comandos
```bash
heroku login                         # com 2FA ligado
heroku create                        # registra app e cria o remote "heroku"
git push heroku main                 # build + deploy
heroku ps:scale web=2                # 2 instâncias (web=0 desliga)
heroku logs --tail                   # logs ao vivo
heroku addons:create papertrail      # add-on de logs
heroku run bash                      # container temporário para tarefas (cuidado)
heroku config:set TIMES=20           # variável de ambiente
heroku config                        # listar (inclui DATABASE_URL)
heroku addons:create heroku-postgresql:hobby-dev   # [obsoleto: plano gratuito extinto]
heroku pg:psql                       # console do Postgres
heroku releases                      # histórico
heroku releases:rollback v10         # voltar versão
```
```
# Procfile (PHP do tutorial)
web: heroku-php-apache2 web/
# Rails seria: web: bin/rails server
```

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar como publicar o app, ele recomendaria uma PaaS no modelo Heroku (git push, containers, env vars), nunca VPS configurada à mão por FTP. [A]
- Se o PM quiser "aguentar o pico" só subindo mais servidores, ele perguntaria se o banco aguenta e sugeriria fila virtual para picos extremos. [A]
- Se o PM colar senha no código, ele mandaria tirar e usar variável de ambiente imediatamente. [A]
- Se a app pedir muita RAM, ele investigaria vazamento antes de pagar mais. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** todas as práticas (Git, lockfile, env vars, imagens, rollback, logs centralizados, migrations).
- **Concordo em parte:** Heroku como recomendação concreta. Em 2026 ele é caro para pequenos projetos e não tem plano grátis; para um PM iniciante, Render, Fly.io ou Railway dão a mesma experiência; quem quer custo baixo usa VPS com ferramenta de deploy por containers (Kamal, Coolify, Dokku). A escolha troca simplicidade por custo e controle. [C]
- **Discordo / alternativa:** o tom sobre funcionários públicos é opinião política, não critério técnico; a lição técnica (sem incentivo a manter, sistemas viram ilhas) vale para qualquer organização.

## Correções
| No original | Correto |
|---|---|
| `compose update` / `compose require` | `composer update` / `composer require` |
| "Dependências instaladas com `bundle update`" | Para adicionar uma gem nova, `bundle install` (ou `bundle add`); `bundle update` atualiza versões travadas [C] |
| Dyno gratuito "com uns 4 cores" | Dynos pequenos compartilham CPU; os números exatos variam por plano [C, conferir] |
| PDO "é a mesma coisa que um DAO" | PDO é uma camada de acesso a banco (parecida com JDBC); DAO é um padrão de projeto [C] |
| "Vamos copiar e colocar" | copiar e colar |

## Termos explicados para o PM
- **PaaS:** plataforma que roda seu app sem você cuidar de servidor (Heroku, Render).
- **Dyno / container:** uma "caixinha" isolada onde uma cópia do app roda.
- **Load balancer / proxy reverso:** porteiro que recebe todas as visitas e distribui entre as cópias do app.
- **Lockfile:** lista exata das versões de cada biblioteca, para todo mundo instalar igual.
- **Variável de ambiente:** configuração passada ao app de fora do código (senhas, URLs).
- **Migration:** script versionado que cria ou altera tabelas do banco.
- **Rollback:** voltar para a versão anterior que funcionava.

## Ligações
- [Akitando #113] 12 fatores / continuação (episódio seguinte; outro lote)
- [Akitando #139] Entendendo Como Containers Funcionam (2023)
- Meu "Netflix Pessoal" com Docker Compose (2024)
