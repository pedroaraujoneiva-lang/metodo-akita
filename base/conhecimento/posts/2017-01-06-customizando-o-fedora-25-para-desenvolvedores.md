# Customizando o Fedora 25 para Desenvolvedores

- **Fonte:** https://akitaonrails.com/2017/01/06/customizando-o-fedora-25-para-desenvolvedores/
- **Data:** 06/01/2017 · **Tipo:** tutorial
- **Situação em 2026:** Datado · Fedora 25, Terminix (virou Tilix), Corebird, LastPass, applets Java e PhantomJS envelheceram; o mapa Ubuntu→Fedora (apt→dnf, service→systemctl), GNOME como desktop "parecido com macOS" e o uso de asdf continuam válidos. Ele próprio trocou Fedora por Arch dias depois.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Fedora com GNOME (já com Wayland) funciona "de fábrica" como substituto do macOS para desenvolvedor; SSD importa mais que CPU, e gerenciador de versões (asdf) é necessário para trabalhar com projetos de clientes.

## Quando a LLM deve consultar este cartão
- Configurar Fedora (ou outra distro RPM) para desenvolvimento.
- Traduzir comandos Ubuntu ↔ Fedora.
- Decidir hardware: reaproveitar PC velho com SSD.
- Escolher desktop Linux para quem vem do macOS.

## Regras práticas
1. Para quem vem do macOS, GNOME é o desktop Linux mais natural (atalhos e visual bons sem fuçar); Unity, KDE e XFCE exigiriam customização. [A]
2. Hardware velho (Core i3/i5, 8 GB) serve para desenvolver; o gargalo é o HD mecânico: troque por SSD e aumente RAM. [A]
3. Em Fedora: `dnf` no lugar de apt-get (sem `update` separado), `systemctl` no lugar de `service`. [A]
4. Pacotes de linguagem da distro atrasam; para trabalho profissional com várias versões, use gerenciador de versões (asdf). [A]
5. `trust` no PostgreSQL só em dev ("NUNCA em produção"). [A]
6. Escolha partição criptografada na instalação, mas faça backup regular (relatos de upgrades que trancaram partições). [A]
7. Apps web (Electron) consomem muita RAM; prefira nativos quando houver. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| GNOME 3.22 é muito bem feito; Unity é feio | Aparência e atalhos de fábrica | 2017 | GNOME segue padrão no Fedora/Ubuntu [C] |
| Não gosta de tmux/screen localmente | Atalhos; prefere Terminator (estilo iTerm2) | 2017 | Gosto pessoal |
| GIMP é pesadelo de usabilidade | Tema estilo Photoshop ajuda | 2017 | GIMP 3 (2025) melhorou [C, conferir] |
| Sentirá falta de Keynote e iMovie | Kdenlive é boa alternativa | 2017 | Kdenlive e DaVinci Resolve no Linux [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Fedora + GNOME (Wayland) | Desktop de dev | Quem quer atual e estável | — | Linux | Atual |
| dnf, systemctl | Pacotes e serviços | Fedora/RHEL | — | Linux | Atuais |
| asdf | Versões de linguagens (Erlang, Elixir, Node, Go...) | Vários projetos/versões | — | Unix | Atual; mise é alternativa mais rápida [C] |
| RVM | Ruby | 2017 | — | Unix | Ver cartão asdf |
| Crystal (pré-1.0) | Linguagem estilo Ruby compilada | Experimentos | — | Linux | 1.x lançado em 2021 [C] |
| Docker + docker-compose | Containers | Serviços de dev | — | Linux | Atual (Fedora prefere Podman) [C] |
| Terminator / Terminix | Terminal | — | — | Linux | Terminix → Tilix (pouco mantido) [C] |
| Hack (fonte), gnome-tweak-tool, Vim + YADR | Ambiente | — | — | Linux | Atuais (YADR pouco mantido) |
| PhantomJS, Brunch | Testes headless, build Phoenix | 2017 | — | — | Obsoletos (Playwright, esbuild) [C] |
| GIMP, Spotify, Corebird, Evolution | Desktop | — | Corebird morto | Linux | — |
| LastPass, Authy | Senhas, 2FA | — | LastPass (vazamentos 2022) [C] | — | Prefira Bitwarden/1Password [C] |

## Receitas e comandos
```bash
sudo dnf -y install postgresql-server postgresql-contrib postgresql-devel memcached redis
sudo postgresql-setup --initdb
sudo sed -i.bak 's/ident/trust/' /var/lib/pgsql/data/pg_hba.conf   # só dev
sudo systemctl start postgresql
git clone https://github.com/asdf-vm/asdf.git ~/.asdf
asdf plugin-add elixir && asdf install elixir <versão> && asdf global elixir <versão>
```
Sintaxe do asdf mudou em versões novas (`asdf plugin add`, `asdf set`) [C, conferir].

## Como o Akita decidiria (heurísticas)
- Se o PM tiver um PC antigo, ele colocaria SSD e Linux antes de comprar máquina nova. [A]
- Se o projeto exige versões específicas de linguagem, ele usaria gerenciador de versões, não o pacote da distro. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** SSD > CPU para dev, GNOME para ex-usuário de Mac, gerenciador de versões.
- **Concordo em parte:** Fedora vs. Ubuntu vs. Arch é questão de gosto; para iniciante, Ubuntu LTS ou Fedora são mais tranquilos que Arch. [C]

## Termos explicados para o PM
- **Wayland/X.org:** sistemas que desenham as janelas na tela; Wayland é o novo.
- **dnf/apt:** comandos que instalam programas no Fedora e no Ubuntu.
- **Gerenciador de versões:** permite ter Ruby 3.2 num projeto e 3.4 em outro.

## Ligações
- Arch Linux: A Melhor Distro de Todas · https://akitaonrails.com/2017/01/10/arch-linux-a-melhor-distro-de-todas/
- Substituindo rvm, rbenv, nvm e outros pelo asdf · https://akitaonrails.com/2017/10/24/substituindo-rvm-rbenv-nvm-e-outros-pelo-asdf/
