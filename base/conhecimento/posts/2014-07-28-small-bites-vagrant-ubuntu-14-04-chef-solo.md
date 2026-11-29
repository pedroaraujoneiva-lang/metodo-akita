# [Small Bites] Vagrant + Ubuntu 14.04 + Chef Solo

- **Fonte:** https://akitaonrails.com/2014/07/28/small-bites-vagrant-ubuntu-14-04-chef-solo/
- **Data:** 28/07/2014 · **Tipo:** tutorial
- **Situação em 2026:** Obsoleto · Ubuntu 14.04, RVM, Berkshelf e vagrant-omnibus envelheceram; ambientes de dev hoje usam Docker/Compose, Dev Containers ou o SO nativo com gerenciador de versões (mise/asdf). A ideia de ambiente de dev reprodutível e descartável continua.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Em Mac ou Windows, monte o ambiente de desenvolvimento numa VM Linux descrita em código (Vagrant + Chef Solo), que pode ser destruída e recriada idêntica a qualquer momento.

## Quando a LLM deve consultar este cartão
- Montar ambiente de dev com vários bancos (PostgreSQL, MySQL, Redis, MongoDB, Elasticsearch) em Mac/Windows.
- Decidir entre instalar serviços no sistema nativo ou isolá-los.
- Configurar senhas e permissões de banco em ambiente de desenvolvimento.

## Regras práticas
1. Desenvolva em Mac/Windows com serviços rodando numa VM Linux reprodutível; no Linux, use containers (plugin LXC do Vagrant). [A] Em 2026: Docker Compose ou Dev Containers fazem o mesmo papel com menos peso. [C]
2. Descreva a VM em código versionado (Vagrantfile + receitas) para poder `vagrant destroy` e `vagrant up --provision` e voltar ao mesmo estado. "É sempre bom poder começar do zero." [A]
3. Antes de escrever receita do zero, procure uma pronta (Chef Supermarket, GitHub) e leia o código dela. [A]
4. Trave dependências de receitas com arquivo de lock (Berksfile.lock, análogo ao Gemfile.lock). [A]
5. Senhas triviais (`root`/`postgres`, `trust` no pg_hba.conf) só em desenvolvimento; nunca leve para produção. [A]
6. Compartilhe a pasta de projetos com a VM via NFS para desempenho; use IP privado fixo se DHCP der problema. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Vagrant + Chef para dev em Mac/Windows | Ambiente igual ao servidor Linux, descartável | 2014 | Ideia sim; ferramentas não |
| ZSH (Oh-My-Zsh) é tão bom que vale pré-instalar | — | 2014 | Gosto; ZSH é padrão no macOS desde 2019 [C] |
| Usa VMware Fusion | — | 2014 | Pessoal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Vagrant | VMs de dev descritas em código | Precisa de VM completa (kernel, systemd) | Quando containers bastam [C] | Mac/Windows/Linux | Vivo, mas nicho (licença BSL da HashiCorp desde 2023) [C] |
| VirtualBox / VMware Fusion | Hipervisor | Mac Intel/Windows | Apple Silicon (VirtualBox limitado) [C] | Desktop | Ver nota |
| vagrant-lxc | Containers no Linux | Dev em Linux | — | Linux | Pouco mantido [C] |
| Chef Solo, Berkshelf | Provisionar a VM | 2014 | Projetos novos [C] | Linux | Em desuso [C] |
| RVM | Versões de Ruby | 2014 | 2026: prefira mise, asdf, rbenv [C] | Unix | Ainda existe |
| MySQL, PostgreSQL, MongoDB, Redis, Elasticsearch, Node, Java 7, ImageMagick | Serviços do "railsbox" | Dev | — | Linux | Versões citadas antigas |

## Receitas e comandos
```bash
# 2014, OS X com Ruby 2.0 do sistema
sudo gem install berkshelf
vagrant plugin install vagrant-berkshelf
vagrant plugin install vagrant-omnibus
git clone https://github.com/akitaonrails/vagrant-railsbox.git railsbox && cd railsbox
export VAGRANT_SYNCED_FOLDER=~/Sites
berks install
vagrant up --provision
vagrant ssh   # depois: rvm install ruby-2.1.2
```
Provavelmente não funciona mais sem ajustes (box 14.04, plugins). [C]

## Como o Akita decidiria (heurísticas)
- Se o PM usar Mac e o servidor for Linux, ele isolaria os serviços num ambiente Linux reprodutível. [A]
- Se algo quebrar no ambiente de dev, ele preferiria destruir e recriar a consertar à mão. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** ambiente reprodutível, versionado, descartável; credenciais fracas só em dev.
- **Discordo / alternativa:** hoje use `docker compose` com serviços (postgres, redis) e o runtime da linguagem nativo ou em Dev Container; ganha leveza e paridade com produção, perde-se a VM "completa". O próprio Akita adota Docker em 2016 e WSL2 em 2019 (ver cartões #48 e #60).

## Termos explicados para o PM
- **VM (máquina virtual):** um computador simulado dentro do seu.
- **Provisionar:** instalar e configurar automaticamente o que a máquina precisa.
- **NFS:** jeito de compartilhar pastas pela rede como se fossem locais.

## Ligações
- Conversando com Adam Jacob · https://akitaonrails.com/2009/11/18/conversando-com-adam-jacob/
- Ubuntu 16.04 LTS Xenial no Vagrant com Vmware Fusion · https://akitaonrails.com/2016/09/21/ubuntu-16-04-lts-xenial-no-vagrant-com-vmware-fusion/
