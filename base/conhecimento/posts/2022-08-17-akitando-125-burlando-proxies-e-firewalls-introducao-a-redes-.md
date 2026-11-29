# [Akitando] #125 - Burlando Proxies e Firewalls | Introdução a Redes Parte 5 - SSH

- **Fonte:** https://akitaonrails.com/2022/08/17/akitando-125-burlando-proxies-e-firewalls-introducao-a-redes-parte-5-ssh/
- **Data:** 17/08/2022 · **Tipo:** transcrição Akitando #125 (com tutorial)
- **Situação em 2026:** Atemporal · injeção de comando, firewall, proxy e túneis SSH (-R, -L, -D) funcionam igual; para expor serviços hoje há alternativas mais prontas (Cloudflare Tunnel, Tailscale).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Todo input do usuário é "material radioativo" e precisa ser sanitizado na fronteira; e um firewall que bloqueia entrada mas deixa alguma saída aberta pode ser furado de dentro com túnel SSH, porque quem inicia a conexão de dentro abre caminho nos dois sentidos.

## Quando a LLM deve consultar este cartão
- Qualquer código que chama programa externo (shell, `exec`, `system`) com dado vindo do usuário.
- Validar parâmetros de URL, formulários e APIs.
- Expor temporariamente um serviço local (demo para cliente, webhook) sem IP público.
- Acessar banco ou serviço interno através de um servidor intermediário (bastion).
- Configurar firewall de servidor (o que liberar, o que bloquear).
- Entender por que o IP que a aplicação recebe não identifica o usuário.

## Regras práticas
1. Trate todo dado vindo do usuário (URL, formulário, cabeçalho) como suspeito; sanitize ou valide antes de usar. [A]
2. Nunca monte comando de shell concatenando texto do usuário: `;` permite rodar qualquer comando e roubar, por exemplo, a chave SSH do servidor. [A] Melhor ainda: não use shell; chame o programa com lista de argumentos (`execFile`/`spawn` no Node, `subprocess.run([...])` no Python) e valide com lista do que é permitido. [C]
3. Sanitize só na fronteira (onde o dado entra), não em toda função interna; programação defensiva em excesso é amadorismo. "Sniper, não metralhadora". [A]
4. Código de júnior não vai para produção sem revisão de pelo menos um sênior. [A]
5. Firewall de servidor: comece negando tudo e libere só o necessário (ex.: entrada 80/443). [A]
6. Lembre que firewall que só barra entrada é furado por conexão iniciada de dentro (túnel SSH para porta de saída liberada). Bloqueie saída também se o ambiente exige. [A / D]
7. Para expor um serviço local por um servidor público: `ssh -R` (remote forwarding); para navegar por um servidor remoto: `ssh -D` (proxy SOCKS5). [A]
8. O IP que sua aplicação vê normalmente é do NAT, proxy ou túnel, não do computador do usuário; identifique usuários por login/cookie, não por IP. [A]
9. Saiba os riscos quando quebrar regras; não exponha à força algo que você não sabe se é seguro. [A] Furar o proxy da empresa pode violar política interna e contrato; só faça com autorização. [C]
10. Aprenda regex: é obrigatória para validar entrada. [A]
11. Explore as ferramentas que usa todo dia (SSH faz muito mais que abrir terminal). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Todo usuário é malicioso até prova em contrário | Hackers usam programas de jeitos não previstos | Sempre | Sim |
| Sanitização só onde entra dado do usuário | Redundância e ruído no resto | Sempre | Sim |
| Bloquear YouTube/redes sociais na empresa é retrógrado | Mentalidade dos anos 2000 | 2022 | Opinião; empresas reguladas ainda filtram por segurança [C] |
| Quem expõe site inseguro à força é péssimo profissional, mesmo sabendo redes | Responsabilidade | 2022 | Sim |
| Express já sanitiza para você | Frameworks cuidam do que o iniciante esquece | 2022 | Não para shell: Express não protege `exec`; cada tipo de injeção tem sua defesa [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Node.js `url`, `child_process.exec` | Ler query string; rodar programa externo | — | `exec` com input do usuário | Qualquer | Atual (prefira `execFile`/`spawn`) [C] |
| cowsay | Exemplo de programa de terminal | Brincadeira | — | Linux | — |
| SSH / sshd (`/etc/ssh/sshd_config`) | Terminal remoto, túneis | Sempre que precisar de acesso remoto | Login root com senha [C] | Linux/macOS/Windows | Atual |
| systemd (`systemctl`), OpenRC, runit | Gerenciar daemons | Servidores | — | Linux | Atual |
| DigitalOcean (droplet/VPS) | Servidor barato com IP público | Testes, túneis | — | Nuvem | Atual |
| Proxy HTTP / SOCKS5 | Intermediar navegação | Empresas, túnel pessoal | — | — | Atual |
| Firewall (allow/deny) | Filtrar pacotes | Todo servidor | — | Linux: ufw/nftables [C] | Atual |
| Express | Framework web Node | APIs | — | Node | Atual |
| HTTP Tunnel | Túnel antigo sobre HTTP | — | — | — | Histórico |
| Regex | Validar e limpar texto | Sanitização | Validações complexas demais (use biblioteca) [C] | Todas | Atemporal |

## Receitas e comandos
- Concatenação de comandos no shell: `cowsay hello; ls -la`. É assim que a injeção funciona. [A]
- Mudar porta do sshd: em `/etc/ssh/sshd_config` ligar `AllowTcpForwarding yes`, `GatewayPorts yes`, `Port 80`; depois `systemctl restart sshd`. [A]
- Conectar em porta não padrão: `ssh root@IP -p 80`. [A]
- Remote forwarding (expor localhost:3000 na porta 7000 do servidor): `ssh -R IP:7000:127.0.0.1:3000 root@IP -p 80`. [A]
- Proxy SOCKS5 pessoal: `ssh -D 1337 -q -C -N root@IP -p 50000`, depois configurar proxy SOCKS `localhost:1337` no sistema/navegador. [A]
- Sanitização drástica (só letras e números), como ele mostra: `msg.replace(/[^a-zA-Z0-9]/g, '')`. [A ideia · C sintaxe]
- Alternativa segura [C]: `execFile('cowsay', [msg], cb)` não passa por shell, então `;` vira texto.
- Local forwarding (citado sem exemplo): `ssh -L 5432:db-interno:5432 usuario@bastion` para acessar um banco interno. [C exemplo]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um recurso que roda comando do sistema com texto do usuário, ele exigiria sanitização e explicaria o risco de injeção com exemplo. [A]
- Se o PM quiser mostrar um protótipo local para alguém de fora, ele usaria túnel SSH reverso para um VPS. [A]
- Se o PM pedir "proteger tudo", ele validaria só nas fronteiras, sem espalhar checagens. [A]
- Se o PM perguntar por que o IP de vários usuários é igual, ele explicaria NAT/proxy. [A]
- Se um júnior entregar código para produção, ele pediria revisão de sênior. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** input é radioativo; sanitizar na fronteira; firewall deny-by-default; túneis SSH são canivete suíço.
- **Concordo em parte:** a correção com regex funciona, mas a defesa principal contra injeção de comando é não usar shell e passar argumentos separados; contra SQL, consultas parametrizadas; contra HTML, escapar na saída. Validar por lista de permitidos é melhor que remover caracteres ruins.
- **Concordo em parte:** túnel SSH manual para expor serviço. Em 2026, Cloudflare Tunnel, Tailscale Funnel ou ngrok fazem isso com TLS e autenticação prontos. Ganha-se facilidade; perde-se independência de um fornecedor.
- **Discordo / alternativa:** o exemplo usa `ssh root@IP` com senha. Em servidor real: chave SSH, login root desativado, `PasswordAuthentication no`.

## Correções
| No original | Correto |
|---|---|
| Portas "25, 193" de clientes de e-mail | SMTP 25/587, IMAP 143/993, POP3 110/995; 193 não é porta de e-mail [C] |
| Express "já vem preparado" para sanitizar | Express não sanitiza entrada por padrão nem protege `exec`; é preciso biblioteca/validação [C] |
| "ssd redireciona o pacote" | sshd (digitação) |
| "exporto como um serviço SOCKS5" | exposto (digitação) |

## Termos explicados para o PM
- **Injeção (injection):** enfiar comandos dentro de um campo que deveria ser só texto.
- **Sanitizar:** limpar ou rejeitar o que o usuário mandou antes de usar.
- **Query string:** a parte da URL depois do `?` (ex.: `?message=bom+dia`).
- **Firewall:** porteiro que deixa passar ou barra pacotes por regras (allow/deny).
- **Proxy:** intermediário que navega por você; os sites só veem o proxy.
- **Túnel SSH:** um cano criptografado por dentro de uma conexão SSH, que leva outro tráfego.
- **Remote forwarding (-R):** abre uma porta no servidor de fora que leva para sua máquina.
- **SOCKS5 (-D):** proxy pessoal que manda sua navegação sair pelo servidor remoto.
- **Daemon:** programa de fundo que o sistema inicia e mantém rodando.
- **VPS/droplet:** servidor virtual alugado.

## Ligações
- [Akitando] #124 - Sockets, Cliente, Servidor e a Web: https://akitaonrails.com/2022/08/04/akitando-124-como-funciona-sockets-cliente-servidor-e-a-web-introducao-a-redes-parte-4/
- [Akitando] #126 - Criando uma Rede Segura (VPN e NAS): https://akitaonrails.com/2022/08/29/akitando-126-criando-uma-rede-segura-introducao-a-redes-parte-6-vpn-e-nas/
- Guia de Sobrevivência para uma Internet Censurada (2026): https://akitaonrails.com/2026/08/19/guia-de-sobrevivencia-para-uma-internet-censurada/
