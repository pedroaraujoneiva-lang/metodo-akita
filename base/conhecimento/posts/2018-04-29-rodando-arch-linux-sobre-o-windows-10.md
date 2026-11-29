# Rodando Arch Linux sobre o Windows 10!

- **Fonte:** https://akitaonrails.com/2018/04/29/rodando-arch-linux-sobre-o-windows-10/
- **Data:** 29/04/2018 · **Tipo:** tutorial + benchmark (WSL1 com ArchWSL vs. Manjaro no VMware)
- **Situação em 2026:** Obsoleto nos detalhes (WSL1, fakeroot-tcp, yaourt, repositório archlinuxfr, VcXsrv, sem systemd); a lição de benchmark (I/O de arquivos domina a experiência de dev) explica por que o WSL2 trocou a arquitetura. ArchWSL ainda existe [C, conferir].
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Arch roda dentro do WSL (ArchWSL) com pacman, AUR, asdf, Ruby, Node e Go funcionando, mas o I/O de arquivos do WSL1 era ordens de grandeza mais lento que uma VM; por isso o Akita continuava no VMware.

## Quando a LLM deve consultar este cartão
- Medir desempenho de ambiente de desenvolvimento (VM vs WSL vs nativo).
- Subir vários serviços de dev (web, banco, Redis, mailcatcher) com um comando.
- Instalar Ruby com jemalloc ou versões legadas.

## Regras práticas
1. Ao comparar ambientes, meça com a suíte de testes real e separe CPU de I/O: aqui, carregar arquivos levou 15 s no VMware e 3 min 16 s no WSL1, embora a CPU empatasse. [A]
2. Benchmark total pode esconder a experiência: I/O lento faz cada arquivo aberto no editor engasgar. [A]
3. Crie usuário não-root com sudo (visudo) antes de instalar coisas. [A]
4. Sem systemd, suba serviços como processos de usuário e orquestre com Procfile (`foreman start -f Procfile.dev`). [A]
5. Compile Ruby com jemalloc para reduzir uso de memória (`RUBY_EXTRA_CONFIGURE_OPTIONS="--with-jemalloc"`). [A]
6. Versões legadas (Ruby < 2.4 com OpenSSL 1.0) são inseguras e fora de suporte: use só para manter legado, por sua conta e risco. [A]
7. Repositórios com `SigLevel = Never` desligam a verificação de assinatura: evite. [C, o Akita usou para instalar yaourt]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| WSL (1) ainda é "brinquedo" para trabalho real | I/O lento, sem daemons | Abr/2018 | Superado pelo WSL2 |
| Tilix é o mais próximo do iTerm2 | Splits e temas | 2018 | Pouco mantido hoje [C] |
| i3/tiling e layouts Dvorak/Colemak são para quem quer adaptação séria | Gosto | 2018 | Gosto |
| Pela primeira vez em 15 anos se vê voltando 100% ao Windows | WSL quase lá | 2018 | Concretizou com WSL2 (Akitando #60) |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ArchWSL (yuk7) | Arch no WSL | Fãs de Arch no Windows | — | Windows | Existe; também há Arch oficial para WSL desde 2025 [C, conferir] |
| WSL1 | Linux no Windows | 2018 | I/O pesado | Windows 10 | WSL2 [C] |
| VMware Workstation Pro | VM de dev dele | 2018 | — | Windows | Gratuito para uso pessoal desde 2024 [C] |
| VcXsrv / Xming | Servidor X para GUI | WSL1 | — | Windows | WSLg nativo no Windows 11 [C] |
| yaourt / pacaur / fakeroot-tcp | AUR | 2018 | — | WSL1 | Use yay/paru [C] |
| asdf, jemalloc, Ruby 2.5, Node 10, Go 1.9 | Linguagens | — | — | — | Versões antigas |
| Foreman + Procfile.dev | Subir vários processos | Dev | — | Unix | Atual (Rails `bin/dev`) |
| PostgreSQL (pg_ctl manual) | Banco | — | — | WSL1 | Roda normal no WSL2 com systemd [C] |
| mailcatcher | Capturar e-mails de dev | Dev Rails | — | — | letter_opener/MailHog/Mailpit [C] |
| RSpec | Testes Ruby | Benchmark real | — | — | Atual |

## Receitas e comandos
```text
# Procfile.dev
web: bundle exec puma -C config/puma.rb -p 3000
db: su postgres -c 'pg_ctl start -D /var/lib/postgres/data'
redis: redis-server /usr/local/etc/redis.conf
mailcatcher: mailcatcher -f
```
```bash
foreman start -f Procfile.dev
RUBY_EXTRA_CONFIGURE_OPTIONS="--with-jemalloc" asdf install ruby 2.5.1
```

## Como o Akita decidiria (heurísticas)
- Antes de trocar o ambiente de dev, ele rodaria a suíte de testes nos dois e olharia o tempo de carregar arquivos. [A]
- Se o ambiente não tem systemd, ele usaria Procfile. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** método de benchmark com projeto real; Procfile; jemalloc.
- **Atualização:** WSL2 (kernel real, ext4 em disco virtual) resolveu o I/O desde que os arquivos fiquem no sistema de arquivos Linux; systemd é suportado; GUI via WSLg. [C]

## Termos explicados para o PM
- **I/O de arquivos:** ler e gravar no disco; se é lento, tudo parece travado.
- **Daemon:** programa que roda em segundo plano (como o banco de dados).
- **jemalloc:** gerenciador de memória alternativo que reduz consumo do Ruby.

## Ligações
- O Ano do Linux no Desktop - Está Usável! · https://akitaonrails.com/2016/07/26/o-ano-do-linux-no-desktop-esta-usavel/
- Da Microsoft para a Apple e de Volta · https://akitaonrails.com/2017/11/21/da-microsoft-para-a-apple-e-de-volta/
- [Akitando] #60 - Entendendo WSL 2 · https://akitaonrails.com/2019/09/04/akitando-60-entendendo-wsl-2-e-uma-curta-historia-sobre-windows-nt/
