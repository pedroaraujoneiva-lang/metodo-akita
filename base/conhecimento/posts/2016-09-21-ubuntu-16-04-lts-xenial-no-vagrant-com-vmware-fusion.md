# Ubuntu 16.04 LTS Xenial no Vagrant com Vmware Fusion

- **Fonte:** https://akitaonrails.com/2016/09/21/ubuntu-16-04-lts-xenial-no-vagrant-com-vmware-fusion/
- **Data:** 21/09/2016 · **Tipo:** tutorial
- **Situação em 2026:** Obsoleto nas versões (Ubuntu 16.04, Ruby 2.3, Node 6, Elasticsearch 2.4, Go 1.7, PostgreSQL 9.5); a ordem de setup (locale → pacotes base → banco → linguagens) e o cuidado com UTF-8 antes do PostgreSQL continuam úteis.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Prefira uma VM Linux completa (Vagrant + VMware Fusion) como máquina de dev estável, imune a upgrades do macOS; configure UTF-8 antes de tudo e instale um "cinto de utilidades" de linguagens (Ruby, Node, Java, Clojure, Rust, Crystal, Go, Elixir).

## Quando a LLM deve consultar este cartão
- Montar ambiente de dev Linux do zero (VM, WSL ou servidor de dev).
- Instalar PostgreSQL sem problemas de encoding.
- Decidir entre VM completa e Docker para desenvolvimento.

## Regras práticas
1. Configure o locale para en_US.UTF-8 antes de instalar pacotes como PostgreSQL; senão o banco nasce com encoding errado. [A]
2. Ordem: locale → `apt update/upgrade` → `build-essential` e libs → serviços (Redis, Memcached, PostgreSQL) → gerenciadores de linguagem. [A]
3. `trust` no pg_hba.conf e superusuário só em desenvolvimento. [A]
4. Serviços pesados (Elasticsearch) não sobem no boot; inicie só quando precisar. [A]
5. Espere ~1 mês antes de atualizar o sistema operacional principal ("nada ali vale o risco"). [A]
6. VM de dev com rede privada fixa, portas encaminhadas e pasta sincronizada via NFS; dê CPUs extras e ative virtualização aninhada. [A]
7. Use dotfiles prontos e estáveis (YADR) para não perder tempo customizando. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Sou old school": VM completa em vez de Docker para dev | Todas as dependências num lugar; máquinas voláteis ficam na nuvem | 2016 | Em 2026, Docker/Dev Containers dominam; VM ainda serve [C] |
| Ruby ainda é melhor via RVM | — | 2016 | Em 2017 ele troca por asdf (cartão próprio) |
| Ferramentas que todos deveriam ter: Ruby, Node, Java, Clojure, Rust, Crystal, Go, Elixir | "Cinto de utilidades" | 2016 | Gosto pessoal; Crystal e Clojure são nicho [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Vagrant 1.8 + vagrant-vmware-fusion | VM de dev | Mac Intel | Apple Silicon (boxes x86) [C] | macOS | Ver cartão de 2014 |
| bento/ubuntu-16.04 | Box base | 2016 | — | — | EOL [C] |
| PostgreSQL 9.5, Redis, Memcached, ImageMagick | Serviços | Dev Rails | — | Ubuntu | Versões atuais muito mais novas |
| RVM, YADR (ZSH) | Ruby e dotfiles | 2016 | — | Unix | YADR pouco mantido [C] |
| NodeSource (Node 6) | Node via apt | — | — | Ubuntu | Prefira gerenciador de versões (mise/nvm/fnm) [C] |
| OpenJDK, Elasticsearch 2.4, Leiningen | Java, busca, Clojure | Quando precisar | ES ligado o tempo todo (RAM) | Linux | ES 8/OpenSearch [C] |
| rustup, Crystal, Go 1.7, Elixir (Erlang Solutions) | Linguagens | — | — | Linux | Atuais (versões novas) |
| forego, goon | Procfile em Go; auxiliar do Elixir | — | — | — | Pouco usados [C] |
| iTerm2 + Solarized | Terminal | — | — | macOS | Atual |

## Receitas e comandos
```bash
sudo locale-gen "en_US.UTF-8"
sudo dpkg-reconfigure locales
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
sudo apt-get update && sudo apt-get upgrade
sudo apt-get install build-essential libssl-dev imagemagick libmagickwand-dev redis-server memcached
sudo apt-get install postgresql postgresql-contrib   # [C] sem fixar versão em 2026
sudo -i -u postgres createuser --interactive        # superusuário só em dev
```

## Como o Akita decidiria (heurísticas)
- Antes de instalar banco num Linux novo, ele garantiria UTF-8. [A]
- Para não ser pego por upgrade do sistema, ele isolaria o ambiente de dev numa VM. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** UTF-8 primeiro, serviços pesados sob demanda, esperar antes de atualizar o SO.
- **Discordo / alternativa:** para o PM em 2026: Docker Compose para serviços (PostgreSQL, Redis) e mise para linguagens; mais leve que VM e igual em Mac/Linux/WSL. [C]

## Termos explicados para o PM
- **Locale/encoding:** como o sistema representa letras; UTF-8 suporta acentos e emojis.
- **pg_hba.conf:** arquivo que define quem pode entrar no PostgreSQL e como.
- **Dotfiles:** arquivos de configuração pessoais do terminal e editores.

## Ligações
- [Small Bites] Vagrant + Ubuntu 14.04 + Chef Solo · https://akitaonrails.com/2014/07/28/small-bites-vagrant-ubuntu-14-04-chef-solo/
- Substituindo rvm, rbenv, nvm e outros pelo asdf · https://akitaonrails.com/2017/10/24/substituindo-rvm-rbenv-nvm-e-outros-pelo-asdf/
