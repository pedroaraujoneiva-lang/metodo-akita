# [Small Bites] Brincando com o Jelastic Cloud da Locaweb

- **Fonte:** https://akitaonrails.com/2015/04/28/small-bites-brincando-com-o-jelastic-cloud-da-locaweb/
- **Data:** 28/04/2015 · **Tipo:** tutorial / avaliação
- **Situação em 2026:** Datado · produto e preços de 2015 (Jelastic, servidor Raptor, que nem chegou a vingar); continuam úteis os critérios para avaliar um PaaS e as boas práticas de configuração e deploy.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
O Akita testa um PaaS brasileiro e mostra o que um bom PaaS precisa ter (buildpacks, Procfile, pipeline que rode migrations e assets automaticamente, variáveis de ambiente, auto scaling) e lembra que PaaS é o meio-termo entre hospedagem compartilhada e manter um sysadmin.

## Quando a LLM deve consultar este cartão
- Avaliar uma plataforma de hospedagem para app Rails.
- Configurar banco por `DATABASE_URL` e variáveis de ambiente.

## Regras práticas
1. Configure produção por variáveis de ambiente (`.env`/dotenv ou painel da plataforma), não no código. [A]
2. Use `DATABASE_URL` para conectar ao banco por TCP e evitar diferenças de configuração. [A]
3. O deploy deve rodar automaticamente `bundle install`, migrations e pré-compilação de assets; se precisar entrar por SSH para isso, a plataforma está incompleta. [A]
4. Dimensione o banco maior que o servidor web. [A]
5. Avalie PaaS por: buildpacks, Procfile, pipeline de deploy, escalabilidade horizontal automática, SSL, domínio próprio. [A]
6. Deploy por FTP e edição direta em produção é inaceitável. [A]
7. Hospedagem compartilhada só para sites pequenos/estáticos (WordPress simples); qualquer coisa maior pede PaaS ou VPS. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| ~R$ 280/mês por configuração média é competitivo | Comparado a alternativas internacionais | 2015 | Preços mudaram [C] |
| Escalabilidade vertical ajuda pouco se exige reconfiguração manual | Precisa reiniciar/ajustar processos | 2015 | Sim |
| Algumas horas do dev aprendendo a plataforma custam menos que um sysadmin | Custo-benefício | 2015 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Jelastic | PaaS | — | — | Linux | Existe como Virtuozzo Application Platform; nicho [C] |
| Raptor | Servidor Ruby | — | Sempre | — | Abandonado (virou Passenger 5) [C] |
| dotenv-rails | Variáveis de ambiente | Dev | — | Qualquer | Ativo |
| Memcached + Rack::Cache | Cache | — | — | — | Rails 8: Solid Cache [C] |

## Como o Akita decidiria (heurísticas)
- PM sem sysadmin: PaaS que automatize deploy; evitar VPS que exija manutenção manual. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** critérios de avaliação e boas práticas de deploy.
- **Concordo em parte:** —
- **Discordo / alternativa:** hoje, Kamal (Rails 8) aproxima a experiência de PaaS num VPS barato. [C]

## Termos explicados para o PM
- **Buildpack:** receita que a plataforma usa para preparar o app (instalar dependências, compilar).
- **Procfile:** arquivo que diz quais processos o app roda (web, worker).
- **Escalabilidade horizontal × vertical:** mais servidores × servidor maior.

## Ligações
- "[Heroku Tips] Enciclopédia do Heroku" (2012), "Conversando com Hongli Lai e Ninh Bui (Phusion)" (mesmo lote).
