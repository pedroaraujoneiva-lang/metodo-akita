# [Akitando] #59 - A História de Ruby on Rails | Por que deu certo?

- **Fonte:** https://akitaonrails.com/2019/08/21/akitando-59-a-historia-de-ruby-on-rails-por-que-deu-certo/ · vídeo https://www.youtube.com/watch?v=oEorhw5r2Do
- **Data:** 21/08/2019 · **Tipo:** transcrição Akitando #59
- **Situação em 2026:** Atemporal · história e princípios do Rails (convenção sobre configuração, DRY, framework opinativo, testes e segurança por padrão) seguem atuais; Rails 7/8 manteve essa filosofia. O fluxo de trabalho descrito (Heroku, Travis) mudou de ferramentas.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Rails deu certo por um conjunto improvável: framework extraído de um produto real (Basecamp), convenção sobre configuração e DRY contra o boilerplate do J2EE, opinião forte de um dono (sem comitê), segurança e testes ligados por padrão, numa linguagem nova (Ruby) cuja comunidade nasceu ágil; o fluxo moderno de desenvolvimento web (git, PR, CI, deploy contínuo, PaaS) foi popularizado por essa comunidade.

## Quando a LLM deve consultar este cartão
- Escolher framework web para um produto novo.
- Decidir entre framework "opinativo" completo e montar peças soltas.
- Definir o fluxo de trabalho de um time (repositório, PR, testes, CI, deploy).
- Decidir quanto se afastar das convenções do framework.

## Regras práticas
1. Para a maioria dos produtos web, um framework completo e opinativo (Rails) é o pacote mais pragmático; outras opções funcionam se você souber o que está fazendo. [A]
2. Prefira convenção sobre configuração: o que todo projeto repete, o framework deve inferir; gere só o necessário, pela linha de comando. [A]
3. Siga as convenções; quanto mais você desvia do Rails padrão, mais caro fica manter. [A]
4. Frameworks bons são extraídos de produtos que funcionam, não desenhados por comitê no abstrato. [A]
5. Segurança deve vir ligada por padrão (CSRF, XSS, SQL injection, sessão); desligar é decisão explícita sua. [A]
6. Todo código sobe com testes (test-first ou test-after); sem teste, não entra. [A]
7. Fluxo padrão: repositório git → backlog → uma feature por PR → testes → revisão de colegas → CI → staging/preview por PR → deploy contínuo → análise de qualidade e segurança de dependências → monitoramento. [A]
8. Para tempo real em app comum, use serviço (Pusher) antes de Node/Go. [A, 2019] Hoje, Action Cable/Turbo resolvem dentro do Rails. [C]
9. Um framework padrão por comunidade é vantagem, não defeito: concentra esforço e evita fragmentação. [A]
10. Para aprender Ruby/TDD: Ruby Koans, Ruby Quiz, dojos. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Rails ainda é o melhor framework de ponta a ponta para a maioria dos casos | Ecossistema completo | 2019 | Defensável em 2026 (Rails 8, "One Person Framework") [C] |
| Consenso técnico é o mínimo denominador comum; Rails não é democracia | Integridade conceitual | — | Opinião; funciona para Rails |
| Escolher Ruby e não Python foi acerto (sorte) | Linguagem sem ecossistema → comunidade criou do zero com práticas ágeis | — | Interpretação histórica |
| A influência do Rails foi forte até ~2012; depois todos copiaram e surgiram problemas novos (tempo real) | Outras comunidades alcançaram | 2019 | Sim |
| JSF era "lixo", um WebForms piorado | Componentes/eventos server-side | 2004 | Opinião histórica |
| Desenvolvimento se divide em antes e depois de 2004 | CoC, testes, git/GitHub, CI | — | Exagero retórico com fundo verdadeiro [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby on Rails | Framework web completo | Produtos web, SaaS, CRUD | Tempo real massivo, CPU pesado | Linux/macOS (Windows via WSL) [C] | Atual (8.x) |
| GitHub/GitLab + PR/MR | Versionamento e revisão | Sempre | — | Web | Atuais |
| Travis-CI, CircleCI, GitLab CI | Integração contínua | Sempre | — | SaaS | Travis perdeu espaço; GitHub Actions domina [C] |
| Heroku | PaaS | Deploy simples | Custo em escala | SaaS | Pago desde 2022; Kamal/Render/Fly como alternativas [C] |
| CodeClimate, Rubocop, Brakeman | Qualidade e segurança | Sempre | — | Ruby | Atuais (Rubocop/Brakeman vêm no Rails 8) [C] |
| New Relic | Monitoramento | Produção | — | SaaS | Atual |
| Sinatra | Microframework | APIs pequenas | App completo | Ruby | Atual |
| Django, Laravel, Phoenix | Equivalentes "padrão" de outras linguagens | Times dessas linguagens | — | — | Atuais |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um produto web novo, ele tenderia a Rails seguindo as convenções, com testes, CI e deploy contínuo desde o primeiro dia. [A]
- Se o PM quiser customizar o framework "do nosso jeito", ele avisaria do custo de manutenção. [A]
- Se a LLM propuser montar o stack peça por peça sem motivo, ele preferiria o pacote completo. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** convenção, opinião forte, segurança e testes por padrão, fluxo moderno.
- **Concordo em parte:** "Rails para a maioria" depende do time: um time que já domina Django/Laravel/Phoenix ganha mais ficando no seu framework padrão, pelo mesmo princípio. [C]
- **Discordo / alternativa:** nada central.

## Correções
| No original | Correto |
|---|---|
| Rails 3.0 lançado "em 1º de agosto de 2010" | 29/08/2010 [C] |
| "J2EE introduziu o MVC ao mundo" | O MVC é de 1978 (Smalltalk, Reenskaug); o J2EE popularizou o "Model 2" para web, como ele mesmo qualifica [C] |
| "Gerry Weinberg fez testes pela primeira vez em cartões perfurados em 1989" | Weinberg relata práticas de teste desde os anos 1950–60; "1989" parece erro de data (conferir) [C] |

## Termos explicados para o PM
- **Convenção sobre configuração:** se você seguir os nomes e pastas padrão, o framework entende sozinho, sem arquivos de configuração.
- **DRY:** não se repita; cada informação num lugar só.
- **Framework opinativo:** vem com escolhas prontas do autor; menos liberdade, mais velocidade.
- **Boilerplate:** código repetitivo obrigatório que não agrega regra de negócio.
- **Pull Request:** pedido para juntar uma mudança ao código principal, com revisão.
- **CI / deploy contínuo:** testes rodando a cada envio / publicar automaticamente quando os testes passam.

## Ligações
- Retrospectiva on Rails - 10 Anos e Muito Mais!: https://akitaonrails.com/2014/08/26/retrospectiva-on-rails-10-anos-e-muito-mais/
- Por que Testar?: https://akitaonrails.com/2007/08/25/por-que-testar/
- Conversando com Blaine Cook (Twitter): https://akitaonrails.com/2008/06/17/conversando-com-blaine-cook-twitter/
- AkitaOnRails, Retrospectiva 1985-2007: https://akitaonrails.com/2007/08/12/akitaonrails-retrospectiva-1984-2007/
