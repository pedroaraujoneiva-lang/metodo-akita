# Conversando com Joshua Peek

- **Fonte:** https://akitaonrails.com/2008/09/27/conversando-com-joshua-peek/
- **Data:** 27/09/2008 · **Tipo:** entrevista (Josh Peek, Rails Core)
- **Situação em 2026:** Histórico · trata do Rails 2.2 ficando thread-safe e da adoção do Rack; ambos consolidados há muito. Conceitos de thread, mutex e pool de conexões seguem úteis.
- **Marcação:** [A] o Akita diz · [J] Josh Peek diz · [D] deduzido · [C] complemento seu

## Em uma frase
Tornar um framework seguro para threads é difícil e nunca se prova por completo; pré-carregar caches no boot evita travas e ajuda até quem não usa threads.

## Quando a LLM deve consultar este cartão
- Explicar ao PM concorrência, threads, mutex e pool de conexões.
- Configurar o pool de conexões do banco num app Rails.
- Incentivar alguém iniciante (de zero a contribuidor em poucos anos).

## Regras práticas
1. Prefira construir caches na inicialização (boot) a modificá-los durante as requisições: dispensa travas (mutex) e permite compartilhar memória entre processos (copy-on-write). [J]
2. Mutex resolve acesso concorrente à memória compartilhada, mas faz outras threads esperarem; use com parcimônia. [J]
3. Use pool de conexões para não estourar o limite do banco sob carga; configure o tamanho (`pool` no `database.yml`). [J]
4. Testes não provam que código é thread-safe; trate problemas novos como bugs normais e teste com aplicações reais. [J]
5. Padronize interfaces (Rack) para que extensões funcionem em vários frameworks. [J]
6. Ruby se aprende do zero: comece com "Learn to Program" (Chris Pine); o mais difícil é orientação a objetos, que exige prática. [J]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Rails não é thread-safe" deixou de ser argumento | Rails 2.2 | 2008 | Sim |
| Rails 2.2 derruba críticas (threads, i18n) | — | 2008 | Histórico |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Rack | Interface padrão entre servidor e app Ruby | Sempre (base do Rails) | — | Ruby | Atual |
| JRuby | Threads paralelas reais | Paralelismo pesado em Ruby | — | JVM | Atual, nicho |
| MRI (Ruby padrão) | Interpretador oficial | Padrão | — | — | Atual; ainda tem GVL, com Ractors como opção [C] |
| Pool de conexões ActiveRecord | Reusar conexões | Sempre | — | Rails | Atual (padrão hoje 5) [C] |
| Passenger (copy-on-write) | Servidor de app | — | — | Linux | Atual, menos usado |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar se um iniciante pode contribuir em projetos grandes, ele usaria o caso de Josh Peek como exemplo: sim, com estudo e projetos reais. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** caches no boot, pool de conexões.
- **Correção:** o padrão do pool citado ("acho que 3") mudou; hoje é 5 e costuma acompanhar o número de threads do Puma. [C]

## Termos explicados para o PM
- **Thread:** linha de execução; várias threads permitem fazer coisas ao mesmo tempo.
- **Mutex:** cadeado que deixa só uma thread mexer num dado por vez.
- **Pool de conexões:** "frota" fixa de conexões com o banco, reutilizadas em vez de abrir uma nova a cada pedido.
- **Copy-on-write:** processos compartilham a mesma memória até alguém alterar; economiza RAM.

## Ligações
- [Heroku] ActiveRecord::ConnectionTimeoutError: Problemas de Max Pool Size, Sidekiq e Octopus — https://akitaonrails.com/2015/10/08/heroku-activerecord-connectiontimeouterror-problemas-de-max-pool-size-sidekiq-e-octopus/
