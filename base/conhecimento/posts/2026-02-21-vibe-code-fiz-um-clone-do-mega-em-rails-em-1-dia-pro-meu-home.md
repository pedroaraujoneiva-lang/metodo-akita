# Vibe Code: Fiz um clone do Mega em Rails em 1 dia pro meu Home Server

- **Fonte:** https://akitaonrails.com/2026/02/21/vibe-code-fiz-um-clone-do-mega-em-rails-em-1-dia-pro-meu-home-server/
- **Data:** 21/02/2026 · **Tipo:** tutorial + relato de projeto (FrankMega)
- **Situação em 2026:** Atual · checklist de segurança web e deploy em home server continua válido; versões (Rails 8.1, Ruby 3.4.8, limites do Cloudflare) devem ser conferidas.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Com uma spec curta (IDEA.md) e Claude Code ele fez um clone do Mega em 3 horas, mas o primeiro commit "funcionando" tinha 22 falhas de segurança; o valor do programador é saber o que pedir e revisar.

## Quando a LLM deve consultar este cartão
- Qualquer app com login, upload de arquivo, links compartilháveis, convites ou painel admin.
- Fazer auditoria de segurança de código gerado por IA.
- Implementar 2FA (TOTP), passkeys, rate limiting, contadores concorrentes.
- Deploy de app Rails em home server com Docker + Cloudflare Tunnel.
- Escrever o documento inicial de um projeto (IDEA.md / spec).

## Regras práticas
1. Comece todo projeto com um documento curto de ideia (o dele: 56 linhas) com funcionalidades, autenticação, limites, deploy e stack; termine pedindo ao agente "sugira features importantes" que faltam. [A]
2. O primeiro commit de um projeto gerado por IA é grande e NÃO está pronto para produção; trate como rascunho a ser endurecido. [A]
3. Depois do primeiro commit funcional, peça uma auditoria de segurança com perguntas específicas, não "revise a segurança". Ex.: "tem race condition no incremento do contador?". [A] → A LLM do PM deve fazer essa auditoria por conta própria, pois o PM não sabe as perguntas. [D]
4. Nunca use fallback hardcoded para segredos (`ENV.fetch("KEY", "valor-teste")`); em produção, falte a variável e a app deve falhar no boot (fail-fast). [A]
5. TOTP: guarde o timestamp do último código usado (`last_otp_at`) e rejeite reuso, para impedir replay na janela de 30 s. [A]
6. Contadores com limite (downloads, convites, estoque): use `UPDATE ... WHERE condição` atômico no banco e cheque se afetou 1 linha; nunca ler-somar-gravar em Ruby (bug TOCTOU). [A]
7. Redirecionamento após login: só aceite URL do mesmo host (evita open redirect). [A]
8. Nonce de CSP deve ser aleatório por requisição, nunca o ID da sessão. [A]
9. Upload: detecte o tipo pelo conteúdo (magic bytes, gem Marcel), pegue o tamanho do arquivo no disco e não do header; sanitize o nome (basename, caracteres de controle, nomes reservados do Windows, limite de 255 bytes). [A]
10. Serviços de arquivo precisam de quota por usuário, limpeza automática de expirados e banimento de IP após tentativas inválidas; senão o disco enche ou há enumeração. [A]
11. Rate limiting em camadas: middleware (Rack::Attack) por IP e por email, mais `rate_limit` do Rails 8 nos controllers; limites centralizados num initializer e relaxados em desenvolvimento. [A]
12. Prefira o que o framework já dá (CSRF, `has_secure_password`, `encrypts`, strong params, gerador de autenticação do Rails 8) a implementar segurança do zero. [A]
13. Rota de setup inicial só pode existir enquanto não há usuários. [A]
14. Bugs de integração de navegador (ex.: Turbo Drive quebrando downloads) não se resolvem só com o LLM: teste no navegador real e itere. [A]
15. Chaves de criptografia são permanentes; trocá-las depois tranca usuários fora do 2FA. Avise o PM antes de qualquer rotação. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Vibe coding não é "só prompt engineering" | Segurança e testes vieram de saber o que pedir | fev/2026 | Sim |
| LLM não sugere espontaneamente as proteções certas | Iniciante teria um app bonito e inseguro | fev/2026 | Sim, com melhora parcial dos modelos [D] |
| Rails facilita segurança | Tabela de recursos nativos vs fazer do zero | fev/2026 | Sim |
| SQLite + Solid Queue/Cache/Cable bastam para app pessoal | Zero Redis/Postgres | fev/2026 | Sim |
| Primeiro commit grande é aceitável com IA | Construção do zero | fev/2026 | Sim, desde que seguido de endurecimento |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code (Opus 4.6) | Agente de código | Construção e auditoria | — | Linux | Atual |
| Rails 8 / 8.1, SQLite, Solid Queue/Cache/Cable | App completo sem serviços externos | App pessoal/pequeno | Alta escala com muitos escritores concorrentes [C] | Linux/Docker | Atual |
| Tailwind, Hotwire/Stimulus, Turbo | Interface | Apps Rails | Cuidado com Turbo em downloads | Navegador | Atual |
| rotp, webauthn, bcrypt | 2FA TOTP, passkeys, senha | Autenticação | — | Ruby | Atual |
| Rack::Attack | Rate limit e blocklist no middleware | Endpoints públicos | — | Ruby | Atual |
| Marcel | Detectar MIME pelo conteúdo | Upload | — | Ruby | Atual |
| secure_headers | Headers de segurança | — | Conflitou com nonce do importmap; usar CSP nativo do Rails | Ruby | Conferir |
| administrate, cloudflare-rails | Admin, IPs do Cloudflare | — | Incompatíveis com Rails 8.1 em fev/2026 | Ruby | Conferir |
| Docker multi-stage, Thruster, Puma, jemalloc | Imagem de produção | Deploy | — | Linux | Atual |
| Cloudflare Tunnel (cloudflared) | Expor home server sem abrir portas | Self-hosting | Uploads > 100 MB no plano grátis | Linux/Docker | Atual (conferir limite) |
| Minitest + FactoryBot, SimpleCov, RuboCop, Brakeman, bundler-audit | Testes e CI | Sempre | — | Ruby | Atual |

## Receitas e comandos
```ruby
# contador atômico (retorna true se conseguiu)
self.class.where(id: id).where("download_count < max_downloads")
  .where("expires_at > ?", Time.current)
  .update_all("download_count = download_count + 1") == 1
```
```ruby
# nonce de CSP por requisição
config.content_security_policy_nonce_generator = ->(_r) { SecureRandom.base64(16) }
```
```bash
openssl rand -hex 64   # SECRET_KEY_BASE
openssl rand -hex 32   # cada chave do Active Record Encryption (3 valores)
docker compose pull && docker compose up -d
```
- Cuidados de deploy: `FORCE_SSL=false` para testar em localhost; `WEBAUTHN_ORIGIN` tem que bater exatamente com `https://`; container roda como UID 1000; 4 bancos SQLite no mesmo volume (backup = copiar o volume). [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "um sistema de compartilhar arquivos", ele já incluiria convites, quotas, expiração, rate limit, ban de IP e auditoria de segurança. [A]
- Se o PM pedir um app pessoal, ele usaria Rails 8 + SQLite sem Redis/Postgres. [A]
- Se uma gem não for compatível com a versão do framework, ele faria a versão simples à mão (admin custom com Tailwind). [A]
- Se precisar expor um serviço de casa para a internet, Cloudflare Tunnel em sidecar no docker-compose. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o checklist de segurança é excelente e serve de modelo de auditoria para qualquer app web gerado por IA.
- **Concordo em parte:** "3 horas" é tempo de quem sabe exatamente o que pedir; para o PM, conte com bem mais iterações e revisão. [D]
- **Discordo / alternativa:** o ideal é a LLM rodar a auditoria de segurança como etapa fixa do fluxo (checklist no AGENTS.md), em vez de depender do humano lembrar de pedir. [C]

## Termos explicados para o PM
- **TOCTOU / race condition:** duas ações simultâneas leem o mesmo valor antes de qualquer uma gravar; o resultado fica errado.
- **Replay attack:** reaproveitar um código válido interceptado.
- **Open redirect:** link do seu site que leva a vítima para um site malicioso.
- **CSP / nonce:** regra do navegador que só executa scripts autorizados; o nonce é a "senha" de cada script.
- **Fail-fast:** falhar logo e com barulho em vez de rodar num estado inseguro.
- **Cloudflare Tunnel:** túnel que leva tráfego da internet ao seu servidor de casa sem abrir portas no roteador.
- **Passkey / WebAuthn:** login com chave criptográfica do aparelho (digital, Face ID) no lugar de senha.

## Ligações
- Do Zero à Pós-Produção em 1 Semana (20/02/2026): https://akitaonrails.com/2026/02/20/do-zero-a-pos-producao-em-1-semana-como-usar-ia-em-projetos-de-verdade-bastidores-do-the-m-akita-chronicles/
- Software Nunca Está 'Pronto' (01/03/2026): https://akitaonrails.com/2026/03/01/software-nunca-esta-pronto-4-projetos-a-vida-pos-deploy-e-por-que-one-shot-prompt-e-mito/
