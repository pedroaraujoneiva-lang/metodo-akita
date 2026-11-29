# [Akitando] #124 - Como Funciona Sockets, Cliente, Servidor e a Web? | Introdução a Redes Parte 4

- **Fonte:** https://akitaonrails.com/2022/08/04/akitando-124-como-funciona-sockets-cliente-servidor-e-a-web-introducao-a-redes-parte-4/
- **Data:** 04/08/2022 · **Tipo:** transcrição Akitando #124
- **Situação em 2026:** Atemporal · BSD sockets, portas, localhost vs 0.0.0.0, request/response e o "Big Loop" são a base de qualquer servidor hoje.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Socket é a generalização de "abrir um arquivo" para a rede: o servidor faz bind numa porta (só um número numa tabela do sistema operacional), escuta, aceita e responde num loop infinito; protocolos como HTTP são só o acordo de comandos entre as duas pontas.

## Quando a LLM deve consultar este cartão
- Subir um servidor web local ou em produção (escolha de porta, bind em localhost ou 0.0.0.0).
- "Funciona na minha máquina mas ninguém da rede acessa" / "porta já em uso".
- Depurar requisição HTTP (DevTools, curl, telnet).
- Escolher como dois programas trocam dados (pipe, arquivo, socket).
- Explicar ao PM o que é cliente, servidor, porta, HTTP, TLS.
- Decidir usar FTP/Telnet (não use) vs SFTP/SSH.

## Regras práticas
1. Em desenvolvimento, faça bind em `127.0.0.1`/`localhost` para ninguém da rede acessar; em servidor, em `0.0.0.0` para aceitar de qualquer placa de rede. Só localhost e 127.0.0.1 são a mesma coisa. [A]
2. Use portas entre 1024 e 49151 para apps em desenvolvimento (3000, 4000, 8000, 8080): não exigem root nem conflitam com portas efêmeras. [A]
3. Portas não têm significado especial; são convenção. Abaixo de 1024 exigem administrador no Linux. [A]
4. Conheça as portas famosas: 22 SSH, 25 SMTP, 53 DNS, 80 HTTP, 443 HTTPS, 993 IMAPS. [A, corrigido]
5. Para inspecionar requisições, use a aba Network do DevTools; para testar sem navegador, `curl`/`wget` (ou `telnet` em HTTP puro, só para estudo). [A]
6. Não use Telnet nem FTP em produção: são anteriores à criptografia. Use SSH e SFTP. [A]
7. TLS é uma camada à parte: a aplicação recebe a requisição já descriptografada. Configure HTTPS no servidor web/proxy, não dentro do código de negócio. [A / D onde configurar]
8. Respostas HTTP devem ter status code correto e `Content-Type` adequado; é por ele que o navegador decide como tratar o conteúdo. [A]
9. Aprenda a fundação (bind, listen, accept, send) e não a biblioteca: toda linguagem usa as mesmas primitivas do sistema operacional. [A]
10. Separe mentalmente programas de "tiro curto" (recebem entrada, processam, saem: grep, sed) de programas persistentes (servidores, GUIs, jogos), que são um "Big Loop". [A]
11. Não enfie tudo em HTTP só porque é o que os tutoriais ensinam; a internet tem outros protocolos. [A]
12. Arquitetura em camadas (como o modelo OSI) é boa inspiração: cada camada com sua responsabilidade, trocável sem afetar as outras. [A]
13. Em linguagens de alto nível, as bibliotecas cuidam de buffers (80/20); desça para C/Rust só nos 20% que precisam de controle. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Saber a fundação vale mais que saber uma linguagem | Primitivas do SO são as mesmas | Sempre | Sim |
| Telnet e FTP morreram por segurança | Sem criptografia | 2022 | Sim |
| SSH é a única boa alternativa a telnet e ftp | Terminal remoto + SFTP | 2022 | Sim |
| Centralizar tudo em HTTP levou a "jardins murados" | Antes cada um subia seu IRC/NNTP e participava da rede | 2022 | Sim, como diagnóstico; fediverso (Mastodon/ActivityPub) e Nostr tentam reverter [C] |
| TLS dificultou o aprendizado amador | Não dá mais para "fuçar" com telnet | 2022 | Sim, em parte |
| Big Loop é um dos padrões mais comuns | Servidores, GUIs e jogos são loops orientados a evento | Sempre | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Node.js (`http`, `fs`) | Servidor web e arquivos do exemplo | Protótipos, APIs | — | Qualquer | Atual |
| BSD/POSIX sockets | API de rede padrão | Base de tudo | — | Unix, Windows (Winsock) | Atemporal |
| Pipes (`cat x \| grep y`) | IPC serial entre programas | Encadear comandos | Comunicação contínua bidirecional | Unix/Linux | Atual |
| `ps -ax`, `kill`, `taskkill` | Ver e encerrar processos | — | — | Linux / Windows | Atual |
| telnet, ftp (pacote inetutils) | Conexão em texto / transferência de arquivos | Só para estudo | Produção | Linux (Arch: inetutils) | Obsoleto para uso real |
| SSH / SFTP | Terminal remoto e arquivos com criptografia | Sempre | — | Todos | Atual |
| curl, wget | "Navegador sem tela" | Testar APIs, baixar | — | Todos | Atual |
| Axios, HttpClient (Java/C#), http.client (Python) | Clientes HTTP em código | Integrações | — | — | Atual |
| DevTools (aba Network) | Ver request/response | Depuração web | — | Navegadores | Atual |
| Prometheus | Exemplo de leitor de logs/métricas | Monitoramento | — | — | Atual |
| Tomcat (8080), Django, Laravel, Spring | Frameworks citados | — | — | — | Atual |
| NNTP/Usenet, Gopher, IRC | Protocolos antigos de aplicação | — | — | — | Histórico/nicho |

## Receitas e comandos
```js
// Servidor mínimo Node.js (exemplo do site oficial, adaptado por ele)
const http = require('http');
const hostname = '127.0.0.1'; // use '0.0.0.0' para aceitar conexões externas
const port = 3000;
const server = http.createServer((req, res) => {
  res.statusCode = 200;
  res.setHeader('Content-Type', 'text/plain');
  res.end('Hello World\n');
});
server.listen(port, hostname, () => console.log(`http://${hostname}:${port}/`));
```
- Testar à mão: `telnet localhost 3000`, digitar `GET / HTTP/1.0` e dar Enter duas vezes. [A] Hoje: `curl -v http://localhost:3000/`. [C]
- FTP anônimo de estudo: `ftp ftp.unicamp.br`, usuário `anonymous`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar por que o app "não abre no celular" na mesma rede, ele checaria se o servidor está em localhost e mudaria para 0.0.0.0 (ciente do risco). [A/D]
- Se o PM pedir para transferir arquivos com o servidor, SFTP via SSH, nunca FTP. [A]
- Se o PM pedir para explicar um bug de API, ele abriria DevTools/curl e olharia request e response crus. [A/D]
- Se o PM quiser que o código cuide de criptografia, ele diria que TLS fica numa camada de baixo (servidor web/proxy). [A/D]
- Se aparecer escolha de linguagem, ele lembraria que a fundação de rede é a mesma em todas. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** sockets como arquivos, portas como convenção, localhost vs 0.0.0.0, Big Loop, SSH/SFTP.
- **Concordo em parte:** "as únicas duas formas de IPC são pipes e arquivos". Simplificação didática: existem memória compartilhada, filas de mensagem, sinais e Unix domain sockets. Para app moderno, a escolha costuma ser socket/HTTP, fila (Redis, RabbitMQ) ou banco.
- **Concordo em parte:** no pseudocódigo o `listen` fica dentro do loop; nas APIs reais, `bind` e `listen` acontecem uma vez e só o `accept` se repete. A ideia do loop está certa.
- **Complemento [C]:** em 2026, servidores HTTP falam HTTP/2 e HTTP/3 (sobre QUIC/UDP); a lógica request/response é a mesma, mas não dá para testar HTTP/2 com telnet.

## Correções
| No original | Correto |
|---|---|
| Portas "de 0 até 65 mil 536" | 0 a 65.535 (65.536 valores) |
| NTP na porta 37 | NTP usa a porta 123/UDP; a 37 é o antigo protocolo TIME |
| 49.152 = 2^15 − 2^14 | 49.152 = 2^15 + 2^14 |
| Ctrl+Shift+J abre o DevTools | Ctrl+Shift+J abre o Console do Chrome; F12 ou Ctrl+Shift+I abre o DevTools (Mac: Cmd+Option+I) [C] |
| Isolamento de memória "já na época do Windows 3.1" | Proteção de memória completa por processo veio com Windows NT/95 em diante; no 3.1 era parcial [C] |
| Errata dele: ondas sem fio precisam de meio | Ondas eletromagnéticas se propagam no vácuo (ele mesmo corrige no início) |

## Termos explicados para o PM
- **Processo / PID:** um programa rodando e seu número de identificação, que muda a cada execução.
- **Memória virtual:** cada programa acha que tem a memória toda; o SO faz a ponte com a memória real.
- **IPC:** jeitos de dois programas conversarem (pipes, arquivos, sockets).
- **Socket:** a "tomada" de rede; IP e porta de cada ponta.
- **Porta:** número de 0 a 65.535 que diz qual programa recebe o pacote. Como o ramal de um telefone.
- **Bind / listen / accept:** reservar a porta / ficar esperando / aceitar a conexão.
- **localhost (127.0.0.1):** o próprio computador, inacessível de fora.
- **0.0.0.0:** "todas as placas de rede"; acessível de fora.
- **Protocolo:** o idioma combinado entre cliente e servidor (HTTP, FTP, SSH).
- **Request / Response:** o pedido e a resposta do HTTP.
- **Status code 200 / Content-Type:** "deu certo" / "o tipo do conteúdo é...".
- **TLS:** a criptografia do HTTPS.
- **Big Loop:** programa que fica num laço esperando eventos.

## Ligações
- [Akitando] #123 - Como sua Internet Funciona: https://akitaonrails.com/2022/07/23/akitando-123-como-sua-internet-funciona-introducao-a-redes-parte-3/
- [Akitando] #125 - Burlando Proxies e Firewalls (SSH): https://akitaonrails.com/2022/08/17/akitando-125-burlando-proxies-e-firewalls-introducao-a-redes-parte-5-ssh/
