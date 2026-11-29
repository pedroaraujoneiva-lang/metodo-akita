# Substituindo rvm, rbenv, nvm e outros pelo asdf

- **Fonte:** https://akitaonrails.com/2017/10/24/substituindo-rvm-rbenv-nvm-e-outros-pelo-asdf/
- **Data:** 24/10/2017 · **Tipo:** tutorial curto
- **Situação em 2026:** Atual na recomendação (asdf continua ativo; `.tool-versions` é padrão de fato, também lido pelo mise), Datado nos comandos (asdf 0.16+ foi reescrito em Go e mudou subcomandos: `asdf plugin add`, `asdf set` no lugar de `global/local` [C, conferir]).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Use um único gerenciador de versões (asdf) para todas as linguagens, com `.tool-versions` por projeto, em vez de RVM/rbenv/nvm/virtualenv; e não use Docker só para ter versões de linguagem na máquina de desenvolvimento.

## Quando a LLM deve consultar este cartão
- Instalar Ruby, Node, Python, Elixir etc. na máquina de dev.
- Projetos com versões diferentes da mesma linguagem.
- Decidir entre Docker e instalação nativa para desenvolvimento.

## Regras práticas
1. Use um só gerenciador (asdf) para todas as linguagens; um conjunto de comandos para tudo. [A]
2. Defina versão global e, dentro de cada projeto, `asdf local`, que grava `.tool-versions` (versione esse arquivo junto com o projeto). [A + C versionar]
3. Instale antes as dependências de compilação do sistema (openssl, libyaml, libffi, readline, zlib). [A]
4. Depois de instalar pacote global com executável (npm -g, gem), rode `asdf reshim <linguagem>`. [A]
5. Se a instalação falhar por dependência, remova a versão (`asdf remove`/`uninstall`) antes de tentar de novo. [A]
6. Versões antigas de Ruby (< 2.4) exigem OpenSSL 1.0 e GCC antigo; passe as variáveis de ambiente. [A]
7. Não use Docker para alternar versões de linguagem no dev: overhead de recursos e fricção não compensam; Docker é para servidores e infraestrutura. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| asdf substitui RVM, rbenv, nvm, virtualenv | Um gerenciador para tudo | 2017 | Sim; mise (compatível com `.tool-versions`) é alternativa mais rápida [C] |
| Docker para versões de linguagem no dev: "recomendo fortemente contra" | Overhead e fricção | 2017 | Em parte: Dev Containers popularizaram o oposto; para o runtime local, asdf/mise segue mais leve [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| asdf | Versões de qualquer linguagem | Sempre no dev | — | Linux, macOS, WSL | Atual (reescrito em Go) [C] |
| RVM, rbenv, nvm, virtualenv | Gerenciadores por linguagem | Projetos que já usam | Começar algo novo | Unix | Ainda existem; `python -m venv` continua necessário para isolar pacotes Python [C] |
| Docker | Containers | Servidores, infra, serviços (banco) | Só para trocar versão de linguagem (A) | Linux | Atual |
| Homebrew / apt / pacman | Dependências de compilação | Antes do asdf | — | Mac/Ubuntu/Arch | Atuais |
| mise | [C] Alternativa ao asdf em Rust | Quem quer velocidade | — | Unix | Atual [C] |

## Receitas e comandos
```bash
git clone https://github.com/asdf-vm/asdf.git ~/.asdf --branch v0.4.0   # 2017
echo -e '\n. $HOME/.asdf/asdf.sh' >> ~/.bashrc
asdf plugin-add ruby https://github.com/asdf-vm/asdf-ruby.git
asdf list-all ruby
asdf install ruby 2.4.2
asdf global ruby 2.4.2
asdf local ruby 2.3.4        # grava .tool-versions
asdf reshim nodejs
```
Em 2026: instale pelo gerenciador de pacotes (`brew install asdf`, AUR) e confira a sintaxe nova na documentação. [C]

## Como o Akita decidiria (heurísticas)
- Se o PM precisar de Ruby 3.3 num projeto e 3.4 noutro, ele usaria asdf com `.tool-versions`. [A]
- Se alguém propuser Docker só para trocar versão de Node no dev, ele recusaria. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** um gerenciador para todas as linguagens; `.tool-versions` no repositório.
- **Concordo em parte:** "Docker só em servidores": para serviços como PostgreSQL e Redis, Docker Compose no dev é prático e reprodutível; o runtime da linguagem pode ficar no asdf/mise.

## Termos explicados para o PM
- **Gerenciador de versões:** ferramenta que instala várias versões de uma linguagem e escolhe qual usar em cada pasta.
- **Shim:** pequeno "atalho" que redireciona o comando para a versão certa.
- **.tool-versions:** arquivo no projeto que diz quais versões usar.

## Ligações
- Arch Linux: A Melhor Distro de Todas · https://akitaonrails.com/2017/01/10/arch-linux-a-melhor-distro-de-todas/
- [Akitando] #54 - O Guia DEFINITIVO de UBUNTU para Devs Iniciantes · https://akitaonrails.com/2019/07/12/akitando-54-o-guia-definitivo-de-ubuntu-para-devs-iniciantes/
