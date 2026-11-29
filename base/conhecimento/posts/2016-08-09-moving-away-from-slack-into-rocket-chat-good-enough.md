# Moving away from Slack into Rocket.chat. Good Enough.

- **Fonte:** https://akitaonrails.com/2016/08/09/moving-away-from-slack-into-rocket-chat-good-enough/
- **Data:** 09/08/2016 · **Tipo:** tutorial + análise de custo (post em inglês)
- **Situação em 2026:** Datado nas versões (Ubuntu 14.04, Node 0.10, forever, Upstart, MongoDB 3.2, Let's Encrypt via script) e Atual nos princípios: auto-hospedar só com escala e competência de ops; MongoDB em produção exige replica set de 3; várias instâncias atrás de NGINX; TLS, firewall, monitoramento. O catálogo marcou "Pessoal"; é técnico.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Trocar SaaS (Slack) por solução auto-hospedada (Rocket.chat) só compensa com muita gente (~150+ pessoas, ou 50+ com clientes externos) e alguém que saiba operar; e, se fizer, faça direito: MongoDB com 3 réplicas, várias instâncias Node atrás de NGINX com TLS, firewall e monitoramento.

## Quando a LLM deve consultar este cartão
- O PM quer economizar trocando um SaaS por algo auto-hospedado.
- Colocar MongoDB ou um app Node em produção.
- Configurar NGINX com HTTPS (Let's Encrypt) e balanceamento entre instâncias.
- Avaliar qualidade de um projeto open source antes de adotar.

## Regras práticas
1. Time pequeno (~uma dúzia): pague o SaaS e pronto. Auto-hospedar só faz sentido com escala (o Akita estima 150+ pessoas) e com alguém de devops para manter; economia sozinha não justifica. [A]
2. Considere também o controle dos dados: histórico de conversa é conhecimento da empresa. [A]
3. Antes de adotar open source, leia os testes: projeto sem suíte de testes é mais frágil e atrai menos contribuidores. [A]
4. Teste primeiro no demo e numa máquina descartável; destrua depois. Instalação tudo-em-uma-máquina é "o pior ambiente de produção possível". [A]
5. MongoDB não foi feito para rodar com uma instância só; mínimo em produção é replica set de 3 membros; nunca número par sem árbitro. [A]
6. Desligue Transparent Huge Pages nas máquinas de MongoDB. [A]
7. Rode pelo menos uma instância Node por núcleo (ou 2 em máquina pequena) atrás de NGINX balanceando. [A]
8. Firewall com negação por padrão: só HTTPS e SSH públicos; porta do banco só na rede privada. Considere fail2ban. [A]
9. HTTPS com Let's Encrypt e renovação automática (certificados de 90 dias); redirecione HTTP→HTTPS e ative HSTS. [A]
10. Use usuário sudo restrito, swap, locale, atualizações automáticas de segurança. [A]
11. Monitore o banco (na época MongoDB Cloud Manager). [A]
12. Chat em grupo não exige resposta em tempo real; desligue notificações dos canais movimentados; comunicados importantes vão por e-mail. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Rocket.chat é "bom o suficiente" apesar do código ruim | Funcionalidades completas, código editável | 2016 | Rocket.chat evoluiu; avalie de novo [C] |
| Preferiria Mattermost (Go, PostgreSQL, testes) | Qualidade | 2016 | Mattermost amadureceu [C] |
| Para instalações pequenas prefere PostgreSQL a MongoDB | Simplicidade | 2016 | Sim, conselho recorrente dele [D] |
| Empresas devem retomar controle dos próprios dados | Conhecimento acumulado | 2016 | Válido |
| Economiza ~12x (US$ 960/ano vs US$ 12 mil) | Digital Ocean vs Slack | 2016 | Números da época |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Slack | Chat de equipe (SaaS) | Times pequenos e médios | Quando custo/controle pesam muito | Web | Atual |
| Rocket.chat | Clone open source do Slack (Meteor + MongoDB) | Auto-hospedar com escala | Sem equipe de ops | Linux | Atual |
| Mattermost | Clone em Go + PostgreSQL | Preferido tecnicamente | Precisava de permissões pagas (2016) | Linux | Atual |
| Gitter | Chat de comunidades open source | Comunidades | — | Web | Integrado ao Matrix/Element [C] |
| MongoDB (replica set) | Banco do Rocket.chat | Sempre com 3 réplicas | Instância única em produção | Linux | Atual; Atlas gerenciado é o mais simples [C] |
| Node.js + forever | Rodar app e reiniciar | 2016 | — | Linux | Use systemd, PM2 ou containers [C] |
| NGINX | Proxy/balanceador/TLS | Sempre na frente | — | Linux | Atual (Caddy automatiza TLS) [C] |
| Let's Encrypt | TLS gratuito | Sempre | — | Linux | Atual, via certbot [C] |
| ufw, fail2ban | Firewall, bloqueio de força bruta | Todo servidor | — | Ubuntu | Atuais |
| Digital Ocean | VPS barata | Infra própria pequena | — | Nuvem | Atual (Hetzner também) [C] |
| Franz | Vários mensageiros num app | — | — | Desktop | Ainda existe (Ferdium é fork aberto) [C] |

## Receitas e comandos
```bash
sudo ufw default deny incoming && sudo ufw default allow outgoing
sudo ufw allow https && sudo ufw allow ssh
sudo ufw allow in on eth1 to any port 27017   # Mongo só na rede privada
sudo ufw enable
# mongo shell no primário
rs.initiate(); rs.add('mongo2.dominio'); rs.add('mongo3.dominio')
```
NGINX: bloco `upstream` com as instâncias, `listen 443 ssl`, `proxy_set_header Upgrade/Connection` para WebSocket, e servidor na porta 80 com `return 301 https://...`. [A] Em 2026, a lista de ciphers/protocolos dele (TLSv1, TLSv1.1) está velha: use só TLS 1.2/1.3 (gerador da Mozilla). [C]

## Como o Akita decidiria (heurísticas)
- Se o PM de um time pequeno quiser auto-hospedar para economizar, ele diria para pagar o SaaS. [A]
- Se alguém propuser MongoDB numa máquina só em produção, ele vetaria. [A]
- Ao escolher entre dois projetos abertos, ele olharia testes e atividade de contribuição. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a análise custo × manutenção, replica set, TLS, firewall, monitoramento.
- **Concordo em parte:** forever/Upstart: hoje use Docker Compose ou systemd; banco gerenciado (Atlas, RDS) elimina boa parte do trabalho.
- **Alternativa:** para o PM, quase sempre SaaS > auto-hospedagem, a não ser que haja exigência de dados (LGPD, sigilo). [C]

## Termos explicados para o PM
- **Auto-hospedar (self-host):** rodar o software nos seus servidores em vez de pagar o serviço pronto.
- **Replica set:** cópias do banco em várias máquinas; se uma cai, outra assume.
- **TLS/HTTPS:** criptografia entre navegador e servidor (o cadeado).
- **Balanceamento:** distribuir requisições entre várias cópias do app.

## Ligações
- Hackeando o Mattermost Team Edition · https://akitaonrails.com/2016/08/12/hackeando-o-mattermost-team-edition/
- Escolhendo MatterMost no lugar de Rocket.chat e Slack · https://akitaonrails.com/2016/08/13/escolhendo-mattermost-no-lugar-de-rocket-chat-e-slack/
