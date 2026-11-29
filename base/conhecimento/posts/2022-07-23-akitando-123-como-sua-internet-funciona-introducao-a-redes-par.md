# [Akitando] #123 - Como sua Internet Funciona | Introdução a Redes Parte 3

- **Fonte:** https://akitaonrails.com/2022/07/23/akitando-123-como-sua-internet-funciona-introducao-a-redes-parte-3/
- **Data:** 23/07/2022 · **Tipo:** transcrição Akitando #123
- **Situação em 2026:** Atemporal · IP, máscara, ARP, DHCP, DNS, NAT e CGNAT funcionam igual; só a adoção de IPv6 avançou mais do que ele esperava.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Na rede local os pacotes andam por MAC address (ARP), o DHCP distribui endereços, o DNS traduz nomes, o gateway leva para fora e o NAT/CGNAT do provedor é o "PBX com ramais" que esconde todo mundo atrás de poucos IPv4; o IPv6 resolveria isso, mas o sucesso do IPv4 atrasou a migração.

## Quando a LLM deve consultar este cartão
- Configurar rede de casa/escritório: roteador, DHCP, IP fixo para NAS ou impressora, DNS.
- Diagnosticar "não conecta": ping, traceroute, `arp -a`, `dig`, conflito de IP.
- Projetar app com conexão direta entre usuários (chamada de voz/vídeo, jogo online, P2P): NAT atrapalha.
- Expor um serviço caseiro para a internet (CGNAT impede acesso de fora).
- Decidir sobre IPv6, DNS seguro (DoH/DoT) e privacidade na rede.
- Explicar ao PM o que é IP, máscara, DNS, porta.

## Regras práticas
1. Estude o modelo OSI como mapa mental, mas pense em TCP/IP na prática. [A]
2. Máscara de rede é uma operação AND bit a bit sobre o IP; saber fazer isso é obrigação do programador. [A]
3. Em casa, uma rede /24 (até ~254 aparelhos) basta. [A]
4. Use as faixas privadas para redes internas: 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16. [A]
5. Dê IP fixo, por reserva no DHCP (amarrado ao MAC), a aparelhos que outros acessam (NAS, impressora, servidor). [A]
6. Troque o DNS do provedor por um público (1.1.1.1 Cloudflare, 8.8.8.8 Google) e, se puder, ative DNS sobre HTTPS/TLS; para mais privacidade, um DNS local com cache (Pi-hole). [A]
7. Use switch, nunca hub, quando vários aparelhos compartilham a rede: hub entrega todos os pacotes a todos. [A]
8. Regra número um em computação: não confie em ninguém; trate tudo como suspeito. [A]
9. Só acesse e só sirva sites em HTTPS; o provedor vê todo o tráfego. [A]
10. Se o app precisa que dois usuários se conectem diretamente, conte com NAT dos dois lados: use ICE (STUN/TURN) e protocolos como RTP, ou um servidor intermediário. [A]
11. Atrás de CGNAT ninguém de fora acha você; para expor serviço caseiro você precisa de IP público, IPv6 ou túnel. [A / D túnel]
12. Não desligue os endereços IPv6 temporários do sistema operacional: eles protegem sua privacidade. [A]
13. Serviços grandes respondem DNS com IPs do data center mais próximo e o cliente faz round-robin; mantenha o login em cookies/estado compartilhado, não no servidor específico. [A / D regra]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Modem do provedor basta para a maioria, mas ele prefere roteador separado | Desempenho e segurança | 2022 | Sim |
| Trocar o DNS do provedor | Provedor vê e pode revender dados; escolher "o menor de dois males" | 2022 | Sim |
| Usar Pi-hole como DNS caseiro | Cache esconde do upstream quando você pediu | 2022 | Sim |
| NAT é paliativo; o inimigo do IPv6 foi o sucesso do IPv4 | Ninguém migra o que é opcional | 2022 | Sim; mas a adoção cresceu muito (perto de metade do tráfego do Google em 2025-2026, Brasil acima da média) [C] |
| Migração só acontecerá quando for obrigatória | Lei do menor esforço | 2022 | Em parte: operadoras móveis empurraram IPv6 sem obrigação legal [C] |
| Programadores logo vão precisar furar NAT ou implementar IPv6 | VoIP, P2P | 2022 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `ping` (ICMP) | Testar se responde e latência | Diagnóstico | Alguns hosts bloqueiam ICMP [C] | Todos | Atual |
| `arp -a` | Ver tabela IP → MAC | Conflito de IP, achar aparelho | — | Windows, Linux, macOS | Atual |
| `dig` | Consultar DNS | Ver registros A, AAAA, CNAME | — | Linux/macOS (Windows: `nslookup`) [C] | Atual |
| `traceroute` / `tracert` | Ver o caminho até um IP | Achar onde a rota trava | — | Linux / Windows | Atual |
| `ipconfig` | Ver IPs da máquina | — | — | Windows (Linux: `ip addr`) [C] | Atual |
| Wireshark | Capturar pacotes | Depurar protocolo | Rede alheia sem permissão | Todos | Atual |
| Pi-hole | DNS caseiro com cache e bloqueio | Rede doméstica | — | Linux/Raspberry Pi/Docker | Atual |
| DoH / DoT (1.1.1.1) | DNS criptografado | Sempre que possível | — | Roteador, SO, navegador | Atual |
| TP-Link Archer C6 | Roteador doméstico dele | — | — | — | Modelo velho em 2026 [C] |
| NAT / CGNAT / NAT64 | Tradução de endereços | — | — | Provedores | Atual |
| ICE, STUN, TURN, RTP | Conexão P2P através de NAT | Voz/vídeo, jogos | — | WebRTC [C] | Atual |
| IPv6 | Endereços de 128 bits | Novos sistemas devem suportar | — | Todos | Atual, adoção crescente |
| IP2Location, ipapi.co | Geolocalização de IP | Estimativa | Não é precisa | Web | Atual |
| Livro "Computer Networks" (Tanenbaum) | Referência de redes | Estudo aprofundado | — | — | Atemporal |

## Receitas e comandos
- `ping 192.168.1.161` → testa o NAS; depois `arp -a` mostra o MAC aprendido. [A]
- `dig www.youtube.com` → seção ANSWER mostra CNAME e vários registros A. [A]
- `tracert 142.250.218.14` (Windows) / `traceroute` (Linux). [A]
- Pesquisar "what is my ip" para ver o IP público de saída (do CGNAT). [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "deixar o NAS sempre no mesmo endereço", ele reservaria IP no DHCP pelo MAC. [A]
- Se o PM pedir um app de chamada de vídeo entre usuários, ele lembraria do NAT e mandaria estudar ICE/STUN/TURN. [A]
- Se o PM pedir privacidade de navegação, ele trocaria DNS, ativaria DoH e consideraria Pi-hole. [A]
- Se o PM perguntar se precisa de IPv6, ele diria que é o futuro inevitável, mas a transição é caso a caso por provedor. [A/D]
- Se alguém da casa compartilha a rede, ele usaria switch e não confiaria nos outros aparelhos. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o modelo mental (ARP, DHCP, DNS, gateway, NAT) e a regra de desconfiança.
- **Concordo em parte:** pessimismo com IPv6. A adoção global chegou perto da metade do tráfego e as redes móveis brasileiras usam IPv6 em massa; ainda assim, o mundo segue em pilha dupla, então suporte aos dois.
- **Concordo em parte:** DoH resolve o DNS, mas o nome do site ainda vaza no SNI do TLS, exceto com ECH (Encrypted Client Hello), que ainda está em adoção. [C]
- **Complemento:** muitos roteadores e sistemas já randomizam MAC por rede Wi-Fi (iOS, Android, Windows); a previsão dele se cumpriu. [C]

## Correções
| No original | Correto |
|---|---|
| TCP = "Transport Control Protocol" | Transmission Control Protocol |
| Notação "192.168.15.255/24" | A rede se escreve 192.168.15.0/24 (endereço de rede, não o de broadcast) |
| /24 permite "até 256 dispositivos" | 256 endereços, 254 utilizáveis (rede e broadcast reservados) |
| Checksum Internet 16 bits fica na camada de enlace | Ethernet usa CRC-32 no enlace; o checksum de 16 bits fica no IP/TCP/UDP |
| IPv4 em IPv6 é "dois dois pontos antes do endereço" | A forma atual é `::ffff:192.168.1.1` (IPv4-mapped); `::a.b.c.d` foi descontinuada |

## Termos explicados para o PM
- **Endereço IP:** o "endereço postal" de um aparelho na rede.
- **Máscara de sub-rede:** diz que parte do IP é o "bairro" (rede) e que parte é a "casa" (aparelho).
- **MAC address:** número de fábrica da placa de rede; é o que a rede local usa de verdade.
- **ARP:** pergunta "quem tem o IP tal?" e guarda a resposta.
- **DHCP:** o síndico que distribui números de apartamento (IPs) sem repetir.
- **Default gateway:** o porteiro que leva para fora do prédio tudo que não é daqui.
- **DNS:** a lista telefônica que troca nome (youtube.com) por IP.
- **NAT / CGNAT:** como um PBX: um número público com ramais internos. CGNAT é o do provedor, gigante.
- **IPv6:** endereços de 128 bits, tantos que sobra para cada molécula da superfície da Terra.
- **Hub vs switch:** hub grita para todos; switch entrega só para o destinatário.
- **Round-robin:** revezar entre vários servidores para dividir a carga.

## Ligações
- [Akitando] #122 - Detecção e Correção de Erros: https://akitaonrails.com/2022/07/13/akitando-122-detecao-e-correcao-de-erros-introducao-a-redes-parte-2/
- [Akitando] #124 - Sockets, Cliente, Servidor e a Web: https://akitaonrails.com/2022/08/04/akitando-124-como-funciona-sockets-cliente-servidor-e-a-web-introducao-a-redes-parte-4/
- Acessando meu Home Server com Domínio de Verdade (2025): https://akitaonrails.com/2025/09/09/acessando-meu-home-server-com-dominio-de-verdade/
