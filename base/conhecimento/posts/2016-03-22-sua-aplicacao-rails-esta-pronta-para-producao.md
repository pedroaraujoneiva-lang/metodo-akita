# Sua aplicação Rails está pronta para Produção?

- **Fonte:** https://akitaonrails.com/2016/03/22/sua-aplicacao-rails-esta-pronta-para-producao/
- **Data:** 22/03/2016 · **Tipo:** checklist
- **Situação em 2026:** Datado nas versões e ferramentas (Rails 4.2/Ruby 2.3, `rails_12factor`, Rack-Cache, Attachinary/Cloudinary), mas **o checklist em si continua atual**: PaaS em vez de servidor barato sem manutenção, servidor de aplicação de verdade, monitoramento e logs, PostgreSQL, filas sem pesar no banco principal, processamento em lotes, CDN, upload direto, revogar acessos, otimizar por Pareto em vez de reescrever.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Produção é responsabilidade contínua: hospede em PaaS (a menos que tenha gente 24×7 para servidores), use Puma/Passenger, monitore (New Relic, logs), mantenha Rails/Ruby atualizados, use PostgreSQL e Sidekiq com cuidado, sirva assets por CDN, faça upload direto, controle os acessos da equipe e, ao crescer, otimize os 20% que causam 80% dos problemas em vez de reescrever.

## Quando a LLM deve consultar este cartão
- **Antes de colocar qualquer app no ar** (checklist de produção).
- Escolher hospedagem, servidor de aplicação, banco e fila.
- App lento ou instável em produção.
- Desligamento de um desenvolvedor ou fornecedor.

## Regras práticas
1. Não use VPS/EC2 barato se ninguém vai monitorar e atualizar o sistema (segurança: fail2ban, patches como o da glibc). Prefira PaaS; servidor próprio exige pelo menos 2 pessoas de infraestrutura 24×7. [A]
2. Mesmo em PaaS, atualize Rails, Ruby e gems quando saem correções de segurança; avise o cliente desse custo contínuo. [A]
3. Nunca rode `rails server` com WEBrick em produção; use Puma ou Passenger; Unicorn não protege contra clientes lentos. [A]
4. Calcule processos pela RAM: um app Rails usa 150–200 MB ou mais; 512 MB comporta no máximo 2 processos. [A]
5. Vazamento de memória (erros R14): reduza processos e, temporariamente, recicle workers (puma_worker_killer) enquanto investiga. [A]
6. Sempre monitore (métricas, APM como New Relic) e centralize logs (Papertrail, Logstash). [A]
7. Banco: PostgreSQL; MongoDB só com razão muito forte e alguém experiente para manter. [A]
8. Filas: Sidekiq com Redis; não ponha trabalhos pesados de leitura (relatórios, analytics) no banco principal; use uma réplica de leitura. [A]
9. Nunca `Model.all.each` em grandes volumes; use processamento em lotes (`find_each`). [A]
10. Use CDN para assets e helpers (`image_tag`, `asset_path`) para que seja automático. [A]
11. Uploads grandes: direto do navegador para um serviço de armazenamento (timeout de 30 s no Heroku). [A]
12. Proteções: limitação de requisições (Rack::Attack), CSRF/XSS. [A]
13. Ao desligar alguém: revogue acessos (chaves SSH, IAM, DNS, GitHub), troque senhas; tenha NDA; pelo menos uma pessoa-chave da empresa controla todas as credenciais. [A]
14. Ao crescer: aumente planos temporariamente, depois otimize pelos piores pontos medidos (N+1, integrações lentas); reescrever tudo é o último recurso. [A]
15. Monolito ou microsserviços mal feitos viram legado de qualquer jeito: não há bala de prata. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Onde fazer deploy? Heroku" | Segurança e manutenção básicas cuidadas | 2016 | Princípio sim; hoje há outros PaaS e Kamal para VPS [C] |
| Não use Rails < 4.0 nem Ruby < 2.2 | Fim de suporte de segurança | 2016 | Regra geral vale: use versões com suporte (em 2026, Rails 7.2/8.x, Ruby 3.3+) [C] |
| Não use MongoDB sem razão muito forte | Manutenção e confiabilidade | 2016 | Sim [C] |
| Reescrever tudo na linguagem da moda raramente é a resposta | Pareto | 2016 | Sim |
| Microsserviços "hipsters" sem controle viram espaguete | — | 2016 | Sim [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Heroku | PaaS | Sem equipe de infra | Custo alto em escala [C] | Linux | Ativo |
| AWS EC2, DigitalOcean | IaaS/VPS | Com equipe para manter | Sem manutenção | Linux | Ativos |
| Puma, Passenger, Unicorn, WEBrick | Servidores | Puma/Passenger | WEBrick e Unicorn | Linux | Puma padrão [C] |
| New Relic, Nagios, Zabbix, Papertrail, Logstash | Monitoramento e logs | Sempre | — | — | Ativos (também Sentry, Datadog, Grafana) [C] |
| rails_12factor, Rack-Cache, Dalli/Memcached | Logs/cache | — | rails_12factor (desnecessário no Rails 5+) [C] | — | — |
| Rack::Attack, Rack::Protection | Segurança | Sempre avaliar | — | Rack | Ativos (Rails 8 tem rate limiting nativo) [C] |
| PostgreSQL (+ réplica follower) | Banco | Padrão | — | — | Atual |
| Sidekiq, Sucker Punch, Redis | Filas | Sidekiq | Sucker Punch com filas grandes (RAM) | — | Solid Queue também [C] |
| CloudFront, Fastly | CDN | Sempre | — | — | Ativos (Cloudflare também) [C] |
| Attachinary + Cloudinary | Upload direto | — | — | — | Hoje Active Storage direct upload [C] |
| puma_worker_killer, Out-of-Band GC | Memória | Paliativo | OOBGC com Puma em modo threads | — | — |

## Receitas e comandos
```ruby
User.find_each(batch_size: 1000) { |u| processar(u) }   # em vez de User.all.each
```

## Como o Akita decidiria (heurísticas)
- PM quer economizar com VPS de 5 dólares e "um freelancer sobe": explique o risco de segurança e de abandono; prefira PaaS. [A]
- App lento: abra o APM, ataque os piores endpoints primeiro. [A]
- Alguém saiu da equipe: rodada imediata de revogação de acessos. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** praticamente todo o checklist.
- **Concordo em parte:** "Heroku sempre" — o Rails 8 com Kamal torna um VPS gerenciável, mas ainda exige alguém para patches do SO.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "requisições concorrentes possívei" | possíveis [C] |

## Termos explicados para o PM
- **Hardening:** endurecer a segurança de um servidor (fechar portas, atualizar, bloquear ataques).
- **APM:** ferramenta que mede o desempenho do app linha a linha em produção.
- **Réplica de leitura (follower):** cópia do banco usada só para consultas pesadas.
- **Pareto (80/20):** poucos problemas causam a maior parte do impacto.

## Ligações
- "[Heroku Tips] Enciclopédia do Heroku" (2012), "[Small Bites] Direct Upload para S3" (2014), "Checklist de Deploy do Rails 5.1 no Heroku" (2017), "Quick and Clean" (N+1), mesmo lote.
