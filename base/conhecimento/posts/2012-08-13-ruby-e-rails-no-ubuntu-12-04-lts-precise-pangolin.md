# Ruby e Rails no Ubuntu 12.04 LTS Precise Pangolin

- **Fonte:** https://akitaonrails.com/2012/08/13/ruby-e-rails-no-ubuntu-12-04-lts-precise-pangolin/
- **Data:** 13/08/2012 (atualizado depois; substituído pelo post de 2015 sobre o 14.04) · **Tipo:** tutorial
- **Situação em 2026:** Obsoleto · versões (Ubuntu 12.04, Ruby 1.9.3/2.0, PostgreSQL 9.3), RVM em vez de gerenciadores atuais e Nginx compilado pelo Passenger ficaram para trás; a lógica (pacotes de sistema + headers para gems nativas, locale UTF-8, gerenciador de versões de Ruby, Git obrigatório) continua valendo.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Passo a passo para montar ambiente Ruby/Rails num Ubuntu: RVM em modo usuário, pacotes de compilação, bancos (MySQL, PostgreSQL do repositório oficial, MongoDB, Redis, Memcached), ImageMagick, locale UTF-8, Vim com os vimfiles do Akita, Git e Nginx + Passenger.

## Quando a LLM deve consultar este cartão
- Montar máquina de desenvolvimento Ruby/Rails em Linux.
- Preparar VPS pequeno para servir Rails.
- Entender por que gems nativas falham ao instalar (faltam headers `-dev`).

## Regras práticas
1. Use um gerenciador de versões de Ruby (o Akita preferia RVM ao rbenv em 2012); nunca dependa do Ruby do sistema. [A] (hoje: mise, rbenv, chruby ou asdf [C])
2. Para gems com extensão nativa, instale o pacote do serviço e também o de desenvolvimento (`libpq-dev`, `libmysqlclient-dev`, `libmagickwand-dev`). [A]
3. Configure o locale do sistema para UTF-8 antes de instalar o PostgreSQL. [A]
4. Para versão recente do PostgreSQL, use o repositório oficial (apt.postgresql.org), não o pacote antigo da distro. [A]
5. Em máquina de desenvolvimento pode usar `trust` no `pg_hba.conf`; nunca em produção. [A dev · C alerta]
6. Git é obrigatório no ecossistema Ruby. [A]
7. Em VPS pequeno, Nginx + Passenger com Ruby em modo usuário é aceitável. Aponte o `root` do Nginx para a pasta `public` do app. [A]
8. Coloque Ruby/gemset e branch Git no prompt do terminal para saber onde está. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Prefere RVM a rbenv | Gosto pessoal (testou rbenv) | 2012 | O próprio Akita mudou de ferramentas depois; hoje outras opções dominam [D/C] |
| Prefere Vim a Sublime Text | Gosto pessoal | 2012 | Opinião (anos depois ele adota outras ferramentas; conferir lote de Linux) [D] |
| A maioria dos apps Rails usa PostgreSQL, MySQL, MongoDB ou Redis | — | 2012 | PostgreSQL domina; MongoDB perdeu espaço em Rails [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ubuntu LTS | SO de dev/servidor | Linux para Ruby | — | Linux | Use LTS atual (24.04) [C] |
| RVM | Versões de Ruby | — | Projetos novos (prefira mise/rbenv) [C] | Linux/macOS | Ainda existe, menos usado [C] |
| PostgreSQL | Banco principal | Padrão para Rails | — | Linux | Atual (17/18) [C] |
| MySQL, MongoDB, Redis, Memcached | Bancos/cache | Conforme necessidade | MongoDB como banco principal de Rails [C] | Linux | Ativos |
| ImageMagick (rmagick/mini_magick) | Imagens | Processar imagens | — | Linux | Hoje libvips é preferido no Rails [C] |
| Vim + vimfiles do Akita | Editor | Quem gosta | — | Linux/macOS | Opinião pessoal |
| Nginx + Passenger | Servir Rails | VPS simples | — | Linux | Ativos; Rails 8 sugere Kamal + Thruster [C] |
| init script do Linode (`/etc/init.d`) | Iniciar Nginx | — | Hoje | Linux | Substituído por systemd [C] |

## Receitas e comandos
```bash
# Princípio que continua: headers de desenvolvimento para gems nativas
sudo apt install build-essential libssl-dev libyaml-dev zlib1g-dev libpq-dev
# Gerenciador de versões moderno [C]
curl https://mise.run | sh && mise use -g ruby@3.4
```

## Como o Akita decidiria (heurísticas)
- Para desenvolver Ruby/Rails, ele usa Linux (Ubuntu) ou Mac; Windows só com muita adaptação. [D, a partir deste post e do de Luis Lavena]
- Servidor: Linux com Nginx na frente do app. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** lógica de pacotes, locale UTF-8, gerenciador de versões, Git.
- **Concordo em parte:** compilar Nginx via Passenger e `chown /opt` são gambiarras da época.
- **Discordo / alternativa:** hoje, para dev, contêiner de desenvolvimento ou `mise` + PostgreSQL em Docker deixa o ambiente reproduzível; para produção, Kamal ou PaaS. [C]

## Correções
| No original | Correto |
|---|---|
| `/etc/apt/preferences/pgdg.pref` | `/etc/apt/preferences.d/pgdg.pref` [C] |
| `sudo su postgresql` | `sudo su postgres` [C] |
| Ubuntu 12.04 com PostgreSQL 9.3 e Ruby 2.0 (conteúdo atualizado depois da data) | Mistura de versões por atualizações sucessivas [C] |
| "trapeceei" | trapaceei [C] |

## Termos explicados para o PM
- **Gerenciador de versões:** ferramenta que deixa ter várias versões de Ruby na mesma máquina.
- **Pacote `-dev`:** arquivos necessários para compilar programas que usam uma biblioteca.
- **VPS:** servidor virtual alugado.

## Ligações
- "Ruby e Rails no Ubuntu 14.04 LTS Trusty Tahr" (2015, mesmo lote); "Conversando com Hongli Lai e Ninh Bui (Phusion)".
