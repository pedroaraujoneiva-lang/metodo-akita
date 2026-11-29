# O Ano do Linux no Desktop - Está Usável!

- **Fonte:** https://akitaonrails.com/2016/07/26/o-ano-do-linux-no-desktop-esta-usavel/
- **Data:** 26/07/2016 · **Tipo:** teste prático (WSL1, Insider build pré-Anniversary 14393)
- **Situação em 2026:** Obsoleto nos detalhes (WSL1, ConEmu, PostgreSQL nativo do Windows como contorno); a conclusão "Windows + Linux por baixo é viável para dev web" se consolidou com WSL2.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Três meses depois, o Bash on Windows ficou usável para desenvolvimento web (Ruby com RVM, bundle, Node, Go, Crystal), dispensando Vagrant; PostgreSQL e Elixir ainda falhavam e tinham contorno.

## Quando a LLM deve consultar este cartão
- PM em Windows querendo desenvolver Rails/Node/Go.
- Serviço não roda dentro do ambiente Linux: como contornar.
- Gerenciar vários processos de desenvolvimento (web, worker, Redis).

## Regras práticas
1. Para Rails no Windows, evite o Ruby nativo; use o Linux do Windows (antes, Vagrant). [A]
2. Se um serviço não roda no ambiente Linux, rode a versão nativa do Windows e conecte por `127.0.0.1:5432`; instale só a biblioteca cliente (`libpq-dev`) do lado Linux para compilar a gem. [A]
3. Sem init automático, suba serviços manualmente e gerencie processos com um Procfile (Foreman). [A]
4. Virtualização aninhada (Windows em VirtualBox sobre Linux) fica lentíssima; prefira hipervisor bom (VMware Fusion) ou hardware nativo. [A]
5. Reavalie tecnologias em preview após alguns meses: o veredito de abril mudou em julho. [D]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Windows 10 + Bash é usável como plataforma primária de dev web | RVM, bundle, Node, Go, Crystal funcionam | Jul/2016 | Sim com WSL2 [C] |
| Ruby for Windows: louvável, mas Ruby foi feito para Linux | Extensões em C com dependências | 2009-2016 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| WSL1 (Bash on Ubuntu on Windows) | Dev Linux no Windows | 2016 | PostgreSQL, Erlang (falhavam) | Windows 10 | WSL2 [C] |
| PostgreSQL for Windows | Contorno | Quando o Linux não roda o banco | — | Windows | Hoje rode no WSL2 ou Docker [C] |
| Foreman (Procfile) | Gerenciar processos de dev | Vários processos | — | Unix | Atual (Rails usa `bin/dev` com foreman/overmind) [C] |
| ConEmu | Terminal | 2016 | — | Windows | Windows Terminal [C] |
| Vagrant | VM de dev | Antes do WSL | Após WSL usável | — | Ver cartão 2014 |
| Crystal, Go, Node 6, Elixir 1.3 | Testados | — | Elixir falhou | WSL1 | Todos funcionam no WSL2 [C] |
| VMware Fusion | Hipervisor no Mac | — | — | macOS | Gratuito para uso pessoal desde 2024 [C] |

## Receitas e comandos
```yaml
# config/database.yml apontando para Postgres nativo do Windows (2016)
host: 127.0.0.1
port: 5432
```
```bash
sudo apt-get install libpq-dev   # para a gem pg compilar
```

## Como o Akita decidiria (heurísticas)
- Se o PM está preso ao Windows e precisa de Rails, ele usaria o Linux integrado do Windows e contornaria o que faltar com serviços nativos. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a direção e o pragmatismo dos contornos.
- **Atualização:** hoje `wsl --install` + Docker Desktop (backend WSL2) ou PostgreSQL no próprio Ubuntu do WSL resolvem; mantenha os projetos dentro do sistema de arquivos Linux (`~/`) e não em `/mnt/c`, por desempenho. [C]

## Termos explicados para o PM
- **Procfile:** arquivo que lista os processos de um app (web, worker) para subir todos com um comando.
- **Extensão nativa:** parte de uma biblioteca escrita em C que precisa ser compilada na sua máquina.

## Ligações
- O Ano do Linux no Desktop, pela Microsoft?? · https://akitaonrails.com/2016/04/12/o-ano-do-linux-no-desktop-pela-microsoft/
- Rodando Arch Linux sobre o Windows 10! · https://akitaonrails.com/2018/04/29/rodando-arch-linux-sobre-o-windows-10/
- [Akitando] #60 - Entendendo WSL 2 · https://akitaonrails.com/2019/09/04/akitando-60-entendendo-wsl-2-e-uma-curta-historia-sobre-windows-nt/
