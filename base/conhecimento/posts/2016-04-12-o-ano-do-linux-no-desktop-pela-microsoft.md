# O Ano do Linux no Desktop, pela Microsoft??

- **Fonte:** https://akitaonrails.com/2016/04/12/o-ano-do-linux-no-desktop-pela-microsoft/
- **Data:** 12/04/2016 · **Tipo:** tutorial + teste prático (Insider Build 14316)
- **Situação em 2026:** Obsoleto · relata os defeitos do primeiro preview do WSL1 (memória fixa, sem symlinks, sem /dev/pts, PostgreSQL não sobe); tudo isso foi resolvido, e o WSL2 usa kernel Linux real. Vale como método de teste e pelas boas práticas de setup.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
O primeiro "Bash on Windows" ainda não servia para desenvolvimento sério (PostgreSQL, Node, ZSH e Go falhavam); promissor, mas "segure os cavalos".

## Quando a LLM deve consultar este cartão
- Configurar um Ubuntu recém-instalado (WSL, VM, servidor) para desenvolvimento.
- Avaliar uma tecnologia em preview antes de adotá-la.
- Entender por que rodar como root é má prática.

## Regras práticas
1. Antes de adotar uma tecnologia nova, teste com sua stack real (banco, runtime, gerenciador de versões) e verifique as issues abertas no repositório. [A] Se falha, espere. [A]
2. Nunca trabalhe como root: crie usuário sem privilégios e adicione ao grupo sudo. [A]
3. Configure locale UTF-8 no shell (`LANG`, `LC_ALL`) e gere o locale. [A]
4. Instale primeiro a toolchain de compilação (`build-essential` e bibliotecas -dev) antes de linguagens. [A]
5. Se um gerenciador de versões não funciona (RVM), tente outro (rbenv + ruby-build). [A]
6. Preview "apenas para desenvolvedores" não vai para servidor de produção. [A]
7. Componente que evolui rápido deveria ser atualizável separado do SO (crítica ao WSL atrelado ao Windows). [A] (A Microsoft fez exatamente isso depois, com o WSL na Microsoft Store. [C])

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Ainda não migre para Windows para dev Linux | Falhas de memória, symlinks, pts | Abr/2016 | Superado; WSL2 resolve [C] |
| ack é muito melhor que grep | — | 2016 | ripgrep é o padrão hoje [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| WSL1 (Build 14316) | Ubuntu 14.04 userland no Windows | Teste | Dev sério em 2016 | Windows 10 Insider | Substituído por WSL2 [C] |
| ConEmu | Console melhor que cmd.exe | 2016 | — | Windows | Windows Terminal é o padrão [C] |
| rbenv + ruby-build | Versões de Ruby | Quando RVM falha | — | Unix | Atual (mise também) [C] |
| RVM, NVM, ZSH, PostgreSQL 9.3, Node 5, Go | Testados | — | Falharam no preview | WSL1 | Funcionam no WSL2 [C] |
| Redis, Memcached, Elixir (iex) | Testados | — | — | WSL1 | Funcionaram (mix falhou) |

## Receitas e comandos
```bash
useradd novo_usuario -m -s /bin/bash
passwd novo_usuario
usermod -aG sudo novo_usuario
# /etc/bash.bashrc
export LANGUAGE=en_US.UTF-8 LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
sudo locale-gen en_US.UTF-8 && sudo dpkg-reconfigure locales
sudo apt-get install build-essential curl git libssl-dev libreadline-dev zlib1g-dev libyaml-dev libsqlite3-dev libxml2-dev libxslt-dev
```
Lista de pacotes reduzida; nomes de alguns pacotes mudaram nas versões novas do Ubuntu. [C] No WSL2 atual o instalador já cria o usuário não-root. [C]

## Como o Akita decidiria (heurísticas)
- Se o PM quiser adotar algo em preview no projeto real, ele testaria a stack inteira e provavelmente esperaria. [A]
- Ao preparar qualquer Ubuntu de dev, ele começaria por usuário não-root, UTF-8 e build-essential. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** método de avaliação (testar a stack real, ler issues) e boas práticas de setup.
- **Atualização:** em 2026, `wsl --install` traz Ubuntu com kernel real; PostgreSQL, Docker, Node e ZSH funcionam. [C]

## Termos explicados para o PM
- **root:** superusuário que pode tudo; um erro como root pode destruir o sistema.
- **Symlink:** atalho de arquivo no Unix.
- **Locale:** configuração de idioma e codificação de texto; UTF-8 evita acentos quebrados.

## Ligações
- [Off-Topic] Uma Nova Era para a Microsoft · https://akitaonrails.com/2016/03/31/off-topic-uma-nova-era-para-a-microsoft/
- O Ano do Linux no Desktop - Está Usável! · https://akitaonrails.com/2016/07/26/o-ano-do-linux-no-desktop-esta-usavel/
