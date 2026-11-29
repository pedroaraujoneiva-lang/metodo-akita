# [Akitando] #54 - O Guia DEFINITIVO de UBUNTU para Devs Iniciantes

- **Fonte:** https://akitaonrails.com/2019/07/12/akitando-54-o-guia-definitivo-de-ubuntu-para-devs-iniciantes/ · vídeo https://www.youtube.com/watch?v=epiyExCyb2s
- **Data:** 12/07/2019 · **Tipo:** transcrição Akitando #54 (tutorial longo)
- **Situação em 2026:** Atual nos fundamentos (comandos e diretórios Linux, pipes, asdf, Docker para serviços, chaves SSH ed25519, Git, tmux, Vim) e Datado nas versões (Ubuntu 18.04, PostgreSQL 10, `apt-key` foi depreciado, YADR parado, preços de hardware de 2019).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
O melhor ambiente para desenvolver web é Linux (mais perto da produção); parta de um Ubuntu limpo, aprenda terminal e diretórios, instale build-essential, linguagens via asdf, serviços nativos ou via Docker, gere chave SSH ed25519, configure Git e aprenda tmux e Vim.

## Quando a LLM deve consultar este cartão
- Montar o ambiente de desenvolvimento do PM do zero (Linux, WSL2 ou VM).
- Ensinar comandos básicos de terminal ao PM.
- Escolher hardware de entrada para programar.
- Configurar chave SSH para GitHub e Git.
- Decidir entre instalar PostgreSQL nativo ou em container.

## Regras práticas
1. Desenvolva em Linux sempre que possível (produção é Linux); evite versões nativas de Windows de linguagens open source ("nunca funcionam 100%"); se precisar de Windows, dual boot ou VM (em breve WSL2). [A]
2. Hardware de entrada basta: 8 GB (ideal 16 GB), Core i5 6ª geração+ ou Ryzen equivalente, SSD. Iniciante deve até começar em máquina modesta e aprender a otimizar. Ryzen tinha melhor custo-benefício em 2019. [A] Em 2026: 16 GB e SSD de 512 GB como base. [C]
3. Leia as mensagens de erro e as instruções do instalador; metade dos problemas de iniciantes se resolve lendo. [A]
4. Aprenda o terminal: `whoami`, `pwd`, `cd`, `ls -la`, `touch`, `man`, `>` vs `>>`, `cat`/`less`, pipes (`ps aux | grep`), `tail -f` para logs, `awk`, histórico. Use `/tmp` para experimentar. Não mexa fora da sua home sem saber o que é. [A]
5. Entenda os diretórios: `/boot` (kernel), `/dev`, `/etc` (config), `/usr` (programas), `/var/log` (logs), `/proc` (processos), `/tmp`. [A]
6. Instale `build-essential` e libs `-dev` antes das linguagens; linguagens pelo asdf, nunca pelo apt (versões por projeto). [A]
7. Serviços (PostgreSQL, Redis, Memcached) podem ser nativos; se precisar de versões diferentes por projeto, rode-os em Docker com volume persistente. Redis/Memcached/Mongo vêm sem senha: nunca exponha na internet. [A]
8. No PostgreSQL de dev, crie usuário e banco com o mesmo nome do usuário do sistema; superusuário só em dev. [A]
9. Gere chave SSH ed25519 com passphrase, use `ssh-agent`, cadastre só a pública (GitHub, nuvem), faça backup da privada e nunca a compartilhe; se perder, gere outra e troque em todos os lugares. [A]
10. Configure `git config --global user.name/user.email`; Git é obrigatório. [A]
11. Use tmux ao fazer tarefas longas via SSH: a sessão sobrevive à queda de conexão. [A]
12. Saiba o básico de Vim; VS Code é "uma das melhores opções modernas" para quem não usa Vim. [A]
13. Fluxo 100% teclado (tmux + Vim) evita mouse e tendinite. [A]
14. Instale codecs restritos (`ubuntu-restricted-extras`); prefira Firefox, mas teste a aplicação também no Chrome. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Linux é o melhor ambiente para dev web | Paridade com produção | 2019 | Sim; Mac e WSL2 também servem [C] |
| Prefere Manjaro (rolling), mas indica Ubuntu a iniciantes | Mais suporte | 2019 | Sim |
| Usa Windows 10 como host e Linux em VMware | Explica em outro vídeo (#56) | 2019 | Depois migra para WSL2 (#60) |
| Iniciante deve começar em ambiente "hostil" (máquina fraca) | Aprende a otimizar | 2019 | Em parte (ver crítica) |
| Não é ativista de software livre; quer o melhor dos dois mundos | Produtividade | 2019 | Coerente com 2015-2016 |
| macOS ainda tem o melhor ambiente gráfico | — | 2019 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ubuntu 18.04 + GNOME | Distro de iniciante | Primeiro Linux | — | Linux | Use LTS atual (24.04/26.04) [C] |
| Manjaro/Arch | Distro rolling | Quem quer aprender/atual | — | Linux | Atuais |
| asdf | Versões de linguagens | Sempre | apt para linguagens | Unix | Atual |
| PostgreSQL, Redis, Memcached, MongoDB | Serviços de dev | Conforme projeto | Expor sem senha | Linux | Atuais |
| Docker CE + containerd | Serviços em container | Versões diferentes por projeto | — | Linux | Atual; `apt-key` substituído por keyrings em /etc/apt/keyrings [C] |
| ssh-keygen ed25519, ssh-agent | Identidade criptográfica | Sempre | RSA curto | Todos | Atual |
| Git | Versionamento | Sempre | — | Todos | Atual |
| tmux, GNU Screen | Multiplexador de terminal | SSH em servidores | — | Unix | Atuais (Zellij alternativa) [C] |
| Vim / GVim, VS Code | Editores | — | nano (opinião dele) | Todos | Atuais (Neovim) [C] |
| Tilix, Zsh, YADR | Terminal e dotfiles | Gosto | — | Linux | YADR parado; oh-my-zsh/starship [C] |
| Flat-Remix, Hack font, gnome-tweak-tool | Visual | Gosto | — | GNOME | Atuais |
| Dell Inspiron 15 3000, Ryzen | Hardware de entrada | 2019 | Máquinas tipo Positivo | — | Modelos antigos |
| Rufus | Gravar ISO em pendrive | Windows | — | Windows | Atual (Ventoy também) [C] |

## Receitas e comandos
```bash
sudo apt install build-essential libssl-dev git curl vim-gtk3 silversearcher-ag imagemagick
ps aux | grep bash | awk '{ print $2 }'
tail -f /var/log/syslog
docker run --rm --name pg-docker -e POSTGRES_PASSWORD=docker -d -p 5432:5432 \
  -v $HOME/docker/volumes/postgres:/var/lib/postgresql/data postgres
ssh-keygen -o -a 100 -t ed25519 -f ~/.ssh/id_ed25519 -C "seu@email"
eval "$(ssh-agent -s)" && ssh-add ~/.ssh/id_ed25519
git config --global user.name "Nome"; git config --global user.email "email"
tmux; tmux ls; tmux attach-session -t 0
sudo apt install ubuntu-restricted-extras
```

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar que computador comprar para começar: máquina intermediária com SSD; não precisa de topo de linha. [A]
- Se o PM precisar de PostgreSQL de duas versões: Docker para os serviços, asdf para as linguagens. [A]
- Se a LLM for orientar o PM num erro, primeiro peça para ler a mensagem inteira. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** fundamentos de terminal, asdf, chave ed25519 com passphrase, tmux em SSH, Linux como alvo.
- **Concordo em parte:** "comece em máquina fraca": útil para aprender, mas não deve virar obstáculo; para o PM, a máquina atual com WSL2 ou Linux basta.
- **Atualização:** use `/etc/apt/keyrings` em vez de `apt-key`; Docker oferece script oficial; muitos pacotes de dotfiles citados estão parados. [C]

## Termos explicados para o PM
- **Pipe (`|`):** liga a saída de um comando à entrada de outro.
- **Chave pública/privada:** par de chaves; a pública você mostra, a privada prova que é você.
- **Multiplexador (tmux):** vários terminais dentro de um, que continuam vivos se a conexão cair.
- **build-essential:** pacote com compiladores necessários para instalar muitas linguagens e bibliotecas.

## Ligações
- Substituindo rvm, rbenv, nvm e outros pelo asdf · https://akitaonrails.com/2017/10/24/substituindo-rvm-rbenv-nvm-e-outros-pelo-asdf/
- [Akitando] #56 - Falando um pouco de MAC, LINUX e WINDOWS · https://akitaonrails.com/2019/07/24/akitando-56-falando-um-pouco-de-mac-linux-e-windows-qual-eu-devo-escolher/
- [Akitando] #60 - Entendendo WSL 2 · https://akitaonrails.com/2019/09/04/akitando-60-entendendo-wsl-2-e-uma-curta-historia-sobre-windows-nt/
