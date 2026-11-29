# Jobs Assíncronos que sobrevivem ao Caos | Bastidores do The M.Akita Chronicles

- **Fonte:** https://akitaonrails.com/2026/02/19/jobs-asssincronos-que-sobrevivem-ao-caos-bastidores-do-the-m-akita-chronicles/
- **Data:** 19/02/2026 · **Tipo:** tutorial técnico (série, parte 5)
- **Situação em 2026:** Atual · padrões de jobs resilientes com Rails 8, ActiveJob e Solid Queue.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Job importante é cidadão de primeira classe: retry só em exceções específicas com limite, degradação graciosa ao estourar, locks com TTL, claiming atômico, orquestrador que delega a jobs pequenos, cron idempotente como rede de segurança e notificação de status.

## Quando a LLM deve consultar este cartão
- Qualquer processamento em segundo plano (envio, publicação, integração com APIs).
- Escolher fila em Rails 8.

## Regras práticas
1. Nunca `retry_on StandardError`; crie exceções para estados transitórios (ex.: `PodcastNotReady`) e use `retry_on` com espera e número de tentativas definidos. [A]
2. Ao esgotar as tentativas, degrade com elegância (publicar sem o componente atrasado) e avise a equipe. [A]
3. Garanta uma execução por vez com lock que expira (TTL) e é liberado em `ensure`. [A]
4. Para operações que não podem duplicar, um registro por item e claim atômico; itens ambíguos vão para `unknown`, nunca reenviados automaticamente. [A]
5. Separe orquestrador (sequência) de jobs especializados (uma coisa cada), re-executáveis isoladamente. [A]
6. Cron de segurança como fallback, com jobs idempotentes (se já fez, não faz nada). [A]
7. Job que não encontra trabalho deve só retornar, não se reagendar infinitamente. [A]
8. Notifique início, fim e erro (ex.: Discord) para saber onde parou sem cavar logs. [A]
9. Em Rails 8, Solid Queue no próprio banco (SQLite) dispensa Redis e preserva jobs e estado de retry em reinícios; basta para a maioria dos casos. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Solid Queue é "absurdamente mais simples" que Redis/Sidekiq para 99% dos casos | Persistência no banco | 2026 | Sim para volume moderado [C] |
| Rails 8 tornou fáceis padrões que exigiam infraestrutura pesada | — | 2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ActiveJob + Solid Queue (`config/recurring.yml`) | Jobs e cron | Rails 8 | Volume altíssimo | SQLite/Postgres | Atual |
| Sidekiq + Redis | Fila tradicional | Alto volume | Projetos simples | Redis | Atual |

## Receitas e comandos
```ruby
class PodcastNotReady < StandardError; end
retry_on PodcastNotReady, wait: 15.minutes, attempts: 16   # até 4 h de espera
```
```yaml
send_newsletter:
  class: SendNewsletterJob
  schedule: "0 12 * * 1"
```

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "e se o servidor cair no meio?", ele desenharia estados, claim atômico e recuperação, não "tenta de novo". [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** todos os padrões.
- **Atenção [C]:** o exemplo do post com `.lock.first` + `update!` é mais fraco que o `update_all` condicional do post de e-mails; prefira o UPDATE condicional.

## Termos explicados para o PM
- **Idempotente:** rodar duas vezes dá o mesmo resultado que rodar uma.
- **Degradação graciosa:** o sistema continua com menos recursos em vez de parar.
- **TTL:** tempo de vida; o lock some sozinho se o processo morrer.

## Ligações
- [Akitando] #135 - Jobs Assíncronos (2023) · https://akitaonrails.com/2023/01/05/akitando-135-chatgpt-consegue-te-substituir-entendendo-jobs-assincronos/
- Enviando Emails sem Spammar · https://akitaonrails.com/2026/02/17/enviando-emails-sem-spammar-bastidores-do-the-m-akita-chronicles/
- SQLite + Kamal · https://akitaonrails.com/2026/02/20/sqlite-kamal-deploy-de-rails-sem-drama-bastidores-do-the-m-akita-chronicles/
