# Protegendo seu Home Server com Cloudflare Zero Trust

- **Fonte:** https://akitaonrails.com/2025/09/10/protegendo-seu-home-server-com-cloudflare-zero-trust/
- **Data:** 10/09/2025 · **Tipo:** post (tutorial)
- **Situação em 2026:** Atual · Cloudflare Tunnel + Access (Zero Trust) com login via provedor de identidade é prática comum para proteger serviços caseiros e internos; telas e limites do plano grátis mudam com o tempo.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Não basta esconder serviços atrás de um túnel e confiar na senha de cada aplicação: ponha uma camada de login única na frente de todos (Cloudflare Access com Google OAuth, liberando só o seu e-mail), para que uma falha desconhecida numa tela de login não exponha o servidor.

## Quando a LLM deve consultar este cartão
- Expor painéis internos (admin, Portainer, ferramentas) para acesso remoto.
- Proteger um protótipo ou ambiente de staging na internet.
- Decidir entre VPN, túnel e login extra.
- Explicar ao PM "defesa em camadas" para aplicações web.

## Regras práticas
1. Use túnel (cloudflared) para expor serviços sem abrir portas no roteador; o tráfego passa pela proteção da Cloudflare (DDoS, WAF, bots, rate limiting). [A]
2. Mesmo com senha forte em cada serviço, há risco de falha "dia zero" no login ou na API de qualquer aplicação; adicione um login na frente de tudo (Access). [A]
3. Configure um provedor de identidade (ex.: Google OAuth: origem `https://<time>.cloudflareaccess.com` e callback `/cdn-cgi/access/callback`) e guarde o Client Secret no gerenciador de senhas. [A]
4. Crie uma política "Allow" restrita aos e-mails autorizados (no caso, só o dele) e aplique a todas as aplicações. [A]
5. Uma sessão de 24 h vale para todas as aplicações protegidas; revogue sessões no painel para forçar logout. [A]
6. Mantenha três barreiras: Cloudflare (rede), Access (identidade) e o login da própria aplicação. [A]
7. Deixe seus domínios sob a Cloudflare para ganhar essas proteções mesmo sem saber se proteger de tudo na aplicação. [A]
8. Não exponha domínios e IPs reais em posts e capturas. [A]
9. Em caso de dúvida na configuração, admita e leia a documentação. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Zero Trust vale a pena até para uso pessoal | Plano grátis, camada extra | 2025 | Sim |
| Recomenda deixar domínios sob a Cloudflare | Proteções automáticas contínuas | 2025 | Sim, com a ressalva de concentrar dependência num fornecedor [C] |
| Ninguém vai se dedicar a invadir um servidor de vídeos | Custo × benefício do atacante | 2025 | Em parte: bots automatizados atacam qualquer coisa exposta; a camada extra existe por isso [C] |
| Não tem certeza da política "Service Auth" | Admite não entender service tokens | 2025 | Ver Leitura crítica |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Cloudflare Tunnel (cloudflared) | Publicar serviço sem abrir porta | Homelab, staging | — | Linux | Atual |
| Cloudflare Zero Trust / Access | Login único na frente de apps | Painéis internos | Quando o cliente é app que não suporta login no navegador (precisa de service token/bypass) [C] | Nuvem | Atual |
| Google OAuth (Google Cloud Console) | Provedor de identidade | Quem tem conta Google/Workspace | — | Nuvem | Atual |
| Portainer, Immich, Prowlarr, Sonarr | Serviços do homelab dele | — | — | Docker | Atuais |

## Receitas e comandos
- Passos: (1) ativar plano grátis do Zero Trust; (2) criar OAuth Client no Google com origem `https://<time>.cloudflareaccess.com` e redirect `https://<time>.cloudflareaccess.com/cdn-cgi/access/callback`; (3) em Settings → Authentication, adicionar método Google com Client ID e Secret; (4) criar política Allow → Emails → seu e-mail; (5) criar Application "Self-Hosted" com os subdomínios, anexar a política e o método de login; (6) testar abrindo um subdomínio; (7) revogar sessão em My Team → Users. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM quiser acessar um painel interno de fora, ele usaria túnel + Access com login Google restrito ao e-mail do PM, nunca porta aberta. [A/D]
- Se o PM perguntar "a senha do painel não basta?", ele diria que não: falhas desconhecidas existem, então se põe uma camada antes. [A]
- Se o PM quiser mostrar um protótipo a um cliente, ele liberaria só os e-mails necessários na política. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** defesa em camadas, identidade na frente, nada de portas abertas, segredos no gerenciador.
- **Concordo em parte:** a política "Service Auth → Any Access Service Token" que ele criou sem entender. Ela permite qualquer token de serviço da conta; se não houver tokens, é inócua, mas é desnecessária. Melhor removê-la ou restringir a tokens específicos, criados só para clientes que não fazem login no navegador (ex.: apps móveis, scripts). [C]
- **Discordo / alternativa:** para acesso só pessoal, uma VPN mesh (Tailscale, WireGuard) evita expor qualquer coisa na internet; perde-se o acesso por navegador de qualquer lugar sem instalar cliente.

## Correções
| No original | Correto |
|---|---|
| Plano grátis do Zero Trust "até 10 usuários" | Até onde sei, o plano grátis permite até 50 usuários. Conferir na página da Cloudflare |
| Seções numeradas 1, 2, 4, 5... | Falta a seção 3 (só numeração) |

## Termos explicados para o PM
- **Zero Trust:** não confiar em ninguém por estar "dentro da rede"; todo acesso precisa provar identidade.
- **OAuth:** "entrar com Google": outro serviço confirma quem você é.
- **Política (policy):** regra de quem pode entrar (ex.: só tal e-mail).
- **WAF:** firewall de aplicação web que bloqueia ataques conhecidos.
- **Falha dia zero (zero-day):** vulnerabilidade ainda desconhecida, sem correção.
- **Service token:** credencial para máquinas e scripts entrarem sem tela de login.

## Ligações
- Omarchy 2.0 - Bitwarden Self-Hosted / VaultWarden (serviço exposto pelo túnel): https://akitaonrails.com/2025/09/10/omarchy-2-0-bitwarden-self-hosted-vaultwarden/
- [Akitando] #131 - Sua Segurança é uma DROGA: https://akitaonrails.com/2022/11/08/akitando-131-sua-seguranca-e-uma-droga-gerenciadores-de-senhas-2fa-encriptacao/
