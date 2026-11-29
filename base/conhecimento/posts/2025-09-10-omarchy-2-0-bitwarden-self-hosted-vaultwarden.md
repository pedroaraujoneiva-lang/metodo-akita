# Omarchy 2.0 - Bitwarden Self-Hosted / VaultWarden

- **Fonte:** https://akitaonrails.com/2025/09/10/omarchy-2-0-bitwarden-self-hosted-vaultwarden/
- **Data:** 10/09/2025 · **Tipo:** post (tutorial)
- **Situação em 2026:** Atual · Vaultwarden + Docker Compose + túnel Cloudflare continua sendo um arranjo comum de homelab; algumas escolhas do post contrariam conselhos do próprio Akita (ver Leitura crítica).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Use gerenciador de senhas sem desculpa; ele migrou do Bitwarden na nuvem para o Vaultwarden no próprio servidor caseiro (Docker Compose), exposto por túnel da Cloudflare, com cadastro fechado, e-mail de notificação de login e 2FA da conta principal num app separado (Aegis).

## Quando a LLM deve consultar este cartão
- Escolher gerenciador de senhas e 2FA para o PM ou a equipe.
- Avaliar hospedar serviços próprios (self-hosting) × usar SaaS.
- Subir um serviço com Docker Compose e publicá-lo via Cloudflare Tunnel.
- Migrar dados entre serviços sem aprisionamento.

## Regras práticas
1. Senha forte, aleatória e diferente para cada site; preguiça de gerenciador de senhas não é desculpa, menos ainda para programador. [A]
2. Prefira ferramentas que deixam exportar tudo (Bitwarden) às que aprisionam (Authy). [A]
3. No Vaultwarden: `SIGNUPS_ALLOWED=true` só para criar sua conta, depois `false`; `ADMIN_TOKEN` longo e aleatório; SMTP configurado para avisar a cada login. [A]
4. Para SMTP do Gmail, use uma "senha de app" exclusiva, não a senha da conta. [A]
5. Publique por túnel (cloudflared) em vez de abrir portas do roteador. [A] (Proteja ainda com Cloudflare Access/Zero Trust; ver o cartão seguinte. [C])
6. Migração: exporte o cofre (JSON criptografado), importe no novo servidor, troque o servidor nos apps, e só então apague a conta antiga. [A]
7. Ative 2FA na conta do próprio gerenciador, mas guarde esse 2FA num app separado (ex.: Aegis); não dá para o cofre guardar o segundo fator de si mesmo. [A]
8. Faça backup automático dos dados do servidor caseiro (no caso dele, para o NAS). [A]
9. Em lugares de risco, leve um celular "descartável" sem contas importantes. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Bitwarden é o que ele prefere | Bonito no Android e no navegador, aberto, autohospedável | 2025 | Sim |
| LastPass não é recomendado; Authy prende os dados | Experiência e vazamentos | 2025 | Sim |
| "Meus dados são somente meus": tirar da nuvem reduz o risco | Ninguém mais tem acesso | 2025 | Em parte (ver Leitura crítica) |
| Guarda senhas e TOTP de outras contas no mesmo cofre | Conveniência; saiu do Authy | 2025 | Troca consciente: mais prático, mas junta os dois fatores num lugar só [C] |
| Usa Samsung Knox Vault como segunda camada | Hardware seguro do celular | 2025 | Pessoal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Bitwarden (nuvem) | Gerenciador de senhas | Maioria das pessoas | — | Todos | Atual |
| Vaultwarden | Servidor compatível com Bitwarden, em Rust | Quem mantém servidor próprio com backup | Quem não cuida de servidor | Docker | Atual |
| Aegis Authenticator | App TOTP aberto | 2FA do próprio cofre | — | Android | Atual |
| Cloudflare Tunnel (cloudflared) | Expor serviço sem abrir portas | Homelab | — | Linux | Atual |
| Docker Compose | Subir o serviço | Homelab | — | Linux | Atual |
| Have I Been Pwned | Ver vazamentos | Sempre | — | Web | Atual |
| 1Password, LastPass, Authy | Alternativas | — | LastPass, Authy (na visão dele) | — | — |

## Receitas e comandos
```yaml
vaultwarden:
  image: vaultwarden/server:latest     # prefira fixar a versão [C]
  restart: unless-stopped
  environment:
    DOMAIN: "https://bitwarden.seudominio.dev"
    SIGNUPS_ALLOWED: "false"
    ADMIN_TOKEN: "<longo e aleatório>"  # melhor num .env fora do Git [C]
    SMTP_HOST: "smtp.gmail.com"
    SMTP_PORT: "587"
    SMTP_SECURITY: "starttls"
  volumes:
    - /home/usuario/vaultwarden/data:/data
  ports:
    - "9999:80"
```
```sh
docker compose -f utils-docker-compose.yml up -d
sudo cloudflared tunnel route dns homelab bitwarden.seudominio.dev
sudo systemctl restart cloudflared
```

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "qual gerenciador?", ele indicaria Bitwarden e reforçaria senha única por site com 2FA. [A]
- Se o PM quiser autohospedar, ele usaria Docker Compose, túnel e backup automático, e fecharia o cadastro. [A]
- Se for trocar de serviço, ele exportaria e importaria antes de apagar o antigo. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** gerenciador obrigatório, 2FA da conta mestra fora do cofre, cadastro fechado, notificação de login, túnel em vez de porta aberta.
- **Concordo em parte:** "ninguém tem chance de acessar porque não está na nuvem". O serviço continua acessível pela internet via túnel; o risco passa a depender de você manter o servidor atualizado, com backup e com uma camada de acesso (Cloudflare Access). Para a maioria, o Bitwarden hospedado é mais seguro, como o próprio Akita disse em 2022 (#131).
- **Discordo / alternativa:** contradições com conselhos dele mesmo: imagem `latest` (no #149 ele manda fixar versão) e segredos (senha SMTP, token) escritos no arquivo do Compose (os 12 fatores, #113, pedem variáveis de ambiente/`.env` fora do Git). Para o PM: use Bitwarden na nuvem; autohospede só se alguém cuidar do servidor.

## Termos explicados para o PM
- **Self-hosting:** rodar o serviço no seu próprio servidor em vez de usar o da empresa.
- **Vaultwarden:** versão leve e aberta do servidor do Bitwarden.
- **Túnel Cloudflare:** conexão de saída do seu servidor até a Cloudflare, que publica o site sem abrir portas no roteador.
- **Senha de app:** senha exclusiva que o Google gera para um programa, revogável sem trocar a senha principal.
- **TOTP:** código de 6 dígitos que muda a cada 30 segundos (segundo fator).

## Ligações
- [Akitando] #131 - Sua Segurança é uma DROGA (gerenciadores, 2FA): https://akitaonrails.com/2022/11/08/akitando-131-sua-seguranca-e-uma-droga-gerenciadores-de-senhas-2fa-encriptacao/
- Protegendo seu Home Server com Cloudflare Zero Trust: https://akitaonrails.com/2025/09/10/protegendo-seu-home-server-com-cloudflare-zero-trust/
- Omarchy 2.0 - Entendendo SSH e Yubikeys: https://akitaonrails.com/2025/09/09/omarchy-2-0-entendendo-ssh-e-yubikeys/
