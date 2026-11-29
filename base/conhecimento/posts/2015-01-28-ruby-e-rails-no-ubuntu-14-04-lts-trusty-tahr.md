# Ruby e Rails no Ubuntu 14.04 LTS Trusty Tahr

- **Fonte:** https://akitaonrails.com/2015/01/28/ruby-e-rails-no-ubuntu-14-04-lts-trusty-tahr/
- **Data:** 28/01/2015 · **Tipo:** tutorial
- **Situação em 2026:** Obsoleto · Ubuntu 14.04, Ruby 2.2, Vagrant + VMware, RVM, YADR e Nginx compilado pelo Passenger ficaram para trás; vale a lógica: desenvolver Rails em Linux (VM no Mac/Windows), PostgreSQL como banco relacional principal, Redis para filas, headers `-dev`, locale UTF-8, Git obrigatório.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Versão atualizada do guia de ambiente: o Akita desenvolve dentro de uma VM Ubuntu via Vagrant (com VMware Fusion no Mac), instala RVM, PostgreSQL ("o melhor banco relacional"), Redis, Memcached, ImageMagick, Vim/Zsh com YADR e Nginx + Passenger.

## Quando a LLM deve consultar este cartão
- Escolher em que ambiente/SO desenvolver Rails.
- Montar um ambiente Linux reproduzível.

## Regras práticas
1. Desenvolva Rails num Linux; se a máquina for Mac ou Windows, use uma VM (Vagrant) com pastas sincronizadas e portas redirecionadas. [A] (hoje: Docker/devcontainer ou WSL2 no Windows [C])
2. O banco relacional padrão é PostgreSQL. [A]
3. Instale Redis se for usar Sidekiq/Resque; Memcached para cache. [A]
4. Instale pacotes `-dev` para as gems nativas; configure locale UTF-8. [A]
5. Git é obrigatório. [A]
6. Na VM, VMware é mais estável e rápido que VirtualBox (segundo ele). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| PostgreSQL é "o melhor banco relacional" | — | 2015 | Sim, é a escolha padrão [C] |
| Prefere Vim (com YADR) | Gosto pessoal | 2015 | Opinião |
| RVM em modo usuário + Nginx/Passenger serve para VPS pequeno | Simplicidade | 2015 | Superado por Kamal/containers [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Vagrant + VMware Fusion/VirtualBox | VM de desenvolvimento | — | Hoje (Docker/devcontainers são mais leves) [C] | macOS/Windows hospedeiro, Ubuntu convidado | Em declínio [C] |
| Ubuntu LTS | SO | Dev e servidor | — | Linux | Use 24.04 [C] |
| RVM | Versões de Ruby | — | Novos projetos | Linux | Prefira mise/rbenv [C] |
| PostgreSQL, Redis, Memcached, ImageMagick | Serviços | Conforme necessidade | — | Linux | Ativos (libvips preferido a ImageMagick) [C] |
| Zsh + YADR, Vim | Shell/editor | Gosto | — | Linux/macOS | YADR pouco mantido [C] |
| Nginx + Passenger | Servir app | — | — | Linux | Ativos |

## Como o Akita decidiria (heurísticas)
- PM com notebook Windows ou Mac: programe Rails dentro de Linux (VM/container/WSL2), igual ao servidor. [A base · C ferramenta atual]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** ambiente de dev igual ao de produção (Linux), PostgreSQL.
- **Concordo em parte:** no macOS atual muitos devs rodam Ruby nativo com Homebrew + mise sem VM; funciona bem.
- **Discordo / alternativa:** VM inteira é pesada; prefira containers para serviços (PostgreSQL, Redis) e Ruby nativo ou devcontainer. [C]

## Correções
| No original | Correto |
|---|---|
| `passenger_ruby .../ruby-2.2.2.0/ruby` | `ruby-2.2.0` [C] |
| "A maioria das aplicações Rails utilizar" | utiliza [C] |

## Termos explicados para o PM
- **Vagrant:** ferramenta que cria máquinas virtuais de desenvolvimento a partir de um arquivo de configuração.
- **Pasta sincronizada:** pasta do seu computador que aparece dentro da VM.

## Ligações
- "Ruby e Rails no Ubuntu 12.04 LTS Precise Pangolin" (2012), "Conversando com Luis Lavena (Ruby no Windows)" (mesmo lote).
