# Windows Subsystem for Linux é Bom, Mas Ainda Não Suficiente

- **Fonte:** https://akitaonrails.com/2017/09/20/windows-subsystem-for-linux-e-bom-mas-ainda-nao-suficiente/
- **Data:** 20/09/2017 · **Tipo:** benchmark + ensaio
- **Situação em 2026:** Superado · o WSL testado (WSL1, tradução de chamadas) foi substituído pelo WSL2 (2019), que roda um kernel Linux real numa VM leve, com disco rápido e apps gráficos (WSLg); o método de medir com a suíte de testes real e o guia "qual sistema para qual perfil" continuam úteis.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Em 2017 o WSL era um feito técnico, mas o acesso a arquivos era pelo menos 4x mais lento; para desenvolver no Windows, uma VM Linux completa (VirtualBox) foi 2,5x mais rápida, e a escolha de sistema deve seguir o perfil de trabalho.

## Quando a LLM deve consultar este cartão
- O PM usa Windows e vai programar (Ruby, Node, Python) — decidir entre WSL, VM, dual boot ou Linux puro.
- Testes ou instalações lentas no Windows.
- Escolher computador/sistema para desenvolvimento, design ou jogos.

## Regras práticas
1. Compare ambientes com um caso real (a suíte de testes do projeto, instalar algo do código-fonte), não com benchmark sintético. [A]
2. Fluxo de desenvolvimento pesado em I/O (npm/yarn, webpack, carregar muitos arquivos) sofre em camadas de sistema de arquivos emuladas. [A]
3. Se o ambiente for lento, teste uma VM completa com disco virtual; o gargalo costuma ser o sistema de arquivos, não CPU/RAM. [A]
4. Pastas compartilhadas entre hospedeiro e VM podem perder arquivos ocultos e permissões; copie com `tar` para dentro da VM. [A]
5. No WSL (2017) os serviços (PostgreSQL etc.) não sobem sozinhos após reiniciar; inicie manualmente. [A, datado]
6. Escolha de sistema por perfil: dev web → qualquer um, Linux serve; gamer → Windows; app iOS → precisa de Mac; Android → qualquer; criativo → Mac ou Windows; misto (dev + criativo) → Mac, ou Windows com Linux virtualizado. [A]
7. Use um gerenciador de versões (asdf) para várias linguagens no mesmo ambiente. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| WSL ainda não serve para o dia a dia | Sistema de arquivos ≥4x mais lento | WSL1, 2017 | Não: WSL2 resolveu dentro do disco Linux [C] |
| Se puder, compre um Mac | Melhor combinação de software comercial + open source | 2017 | Em boa parte; Apple Silicon reforçou [C] |
| Linux é fraco para edição de vídeo 4K e GPU | Suporte a CUDA/OpenCL ruim | 2017 | Melhorou (DaVinci Resolve no Linux, drivers NVIDIA) mas ainda atrás [C] |
| Falta de compatibilidade binária afasta software comercial do Linux | Distros recompilam contra glibc etc. | Atemporal | Atenuado por Flatpak/AppImage/Snap e Proton para jogos [C] |
| VirtualBox empatou com VMware | Mesmo tempo na suíte | 2017 | Ambos existem; VMware Workstation virou gratuito para uso pessoal (2024) [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| WSL1 | Rodar binários Linux no Windows sem kernel Linux | — | Projetos com muito I/O | Windows 10 | Superado pelo WSL2 [C] |
| WSL2 [C] | Linux real em VM leve | Dev no Windows; guarde o projeto em `~` dentro do Linux, não em `/mnt/c` | Acessar arquivos do Windows de dentro do Linux (lento) | Windows 10/11 | Atual |
| VirtualBox / VMware | VM completa | Linux isolado no Windows/Mac | — | Qualquer | Atuais |
| asdf | Várias versões de linguagens | Sempre | — | Linux/macOS/WSL | Atual (alternativa `mise`) [C] |
| Xming | Servidor X no Windows | Apps gráficos Linux (2017) | — | Windows | Dispensável com WSLg [C] |
| PhantomJS | Navegador sem tela para testes | — | — | — | Obsoleto (ver post de 2017) |
| Manjaro GNOME | Distro favorita dele na época | — | — | Linux | Existe |

## Receitas e comandos
- Iniciar serviço no WSL1: `sudo /etc/init.d/postgresql start`. [A, datado; no WSL2 com systemd ativado sobe sozinho C]
- Apps gráficos via X (2017): instalar Xming, `export DISPLAY=:0`, `sudo apt install gvim`. [A, datado]
- Resultados da mesma suíte (888 testes): WSL 5min35s (carregar 49 s); Mac Mini 2012 3min38s; Linux Mint nativo 3min02s; VirtualBox 2min03s (carregar 6 s); VMware 2min03s. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "posso programar no meu Windows?", em 2017 ele diria VM Linux; hoje, pela lógica de medir, a resposta seria WSL2 com o projeto dentro do disco Linux. [A / D]
- Se o PM for fazer app para iPhone, ele diria que precisa de Mac. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** medir com caso real; escolher sistema pelo perfil; sistema de arquivos como gargalo.
- **Discordo / alternativa (por ter mudado):** hoje, para dev web no Windows, WSL2 + VS Code (Remote WSL) é o caminho padrão; ganha integração, perde só um pouco ao mexer em arquivos do lado Windows. [C]
- **Concordo em parte:** "gamer precisa de Windows" — o Proton (Steam Deck) fez muitos jogos rodarem bem no Linux, exceto os com anti-cheat restritivo. [C]

## Correções
| No original | Correto |
|---|---|
| Macs mais caros "por uma diferença absurda de mais de um milhão de reais" | Exagero ou erro de tradução; o sentido é "às vezes por uma diferença absurda" de preço |
| "Ubuntu 16.04 nativo" + `/etc/init.d/PostgreSQL` | O nome do script é em minúsculas: `/etc/init.d/postgresql` |

## Termos explicados para o PM
- **WSL:** recurso do Windows para rodar programas de Linux.
- **Máquina virtual (VM):** um computador simulado dentro do seu.
- **Chamada de sistema (syscall):** pedido que um programa faz ao sistema operacional (abrir arquivo, usar rede).
- **Compatibilidade binária:** um programa já compilado continuar rodando em versões novas do sistema.
- **LTS:** versão com suporte longo, que muda pouco por anos.

## Ligações
- Otimizando o Linux para Computadores Lentos (2017): https://akitaonrails.com/2017/01/17/otimizando-o-linux-para-computadores-lentos/
- O ano do Linux no desktop está usável (2016): http://www.akitaonrails.com/2016/07/26/o-ano-do-linux-no-desktop-esta-usavel
- Do Macbook Pro para o Dell XPS (2017): http://www.akitaonrails.com/2017/01/31/do-macbook-pro-para-o-dell-xps-arch-linux-para-usuarios-criativos
- Iniciante: Longa Vida ao PhantomJS (2017): https://akitaonrails.com/2017/10/31/iniciante-longa-vida-ao-phantomjs-vamos-usar-chrome-headless-agora/
