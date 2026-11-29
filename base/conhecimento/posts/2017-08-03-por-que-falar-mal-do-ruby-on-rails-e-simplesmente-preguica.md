# Por que Falar Mal do Ruby on Rails é Simplesmente Preguiça

- **Fonte:** https://akitaonrails.com/2017/08/03/por-que-falar-mal-do-ruby-on-rails-e-simplesmente-preguica/
- **Data:** 03/08/2017 · **Tipo:** ensaio (história da web 2003–2011)
- **Situação em 2026:** Histórico · relato da era Rails e do surgimento de Git, nuvem, CI/CD; a previsão dele (Rails não morre, mas não lidera) se confirmou — Rails 8 segue ativo e popular para times pequenos.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Rails não morreu nem lidera mais, porque virou o status quo que ajudou a criar (Git, testes, CI/CD, nuvem, métricas); e a lição maior é não apostar sua carreira num único "cavalo" nem acreditar em manchetes de "morte" de tecnologia.

## Quando a LLM deve consultar este cartão
- O PM lê que "tecnologia X morreu" e pergunta se deve trocar.
- Escolher stack pensando em longevidade.
- Explicar ao PM de onde vieram práticas atuais (Git, CI, PaaS, DevOps).
- Decidir o que aprender (carreira de quem está começando).

## Regras práticas
1. Desconfie de quem anuncia a morte de qualquer tecnologia; costuma ser clique fácil, com falácia do tipo "aconteceu depois, logo foi causado por" e viés de confirmação. [A]
2. Não confie em opiniões, nem de "gurus"; opinião é barata. Olhe argumentos e dados. [A]
3. Diversifique seu conhecimento como um portfólio; não aposte tudo numa ferramenta (exemplo: quem apostou tudo no Google Web Toolkit em 2006). [A]
4. O trabalho do profissional é ser bom em aprender e praticar, não dominar uma única ferramenta. [A]
5. Não reescreva tudo a cada nova moda; a "sensação de precisar reescrever tudo a cada dois anos" é sintoma de impaciência. [A/D]
6. Valorize artesanato e paciência acima de métricas de vaidade e "síndrome do não inventado aqui". [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Rails não está morto, mas não é mais líder | Virou o padrão; outros copiaram o fluxo "On Rails" | 2017 | Sim [C: Rails 7/8 com Hotwire e "framework de uma pessoa só" reacenderam interesse] |
| O auge de influência do Rails foi ~2010 | Stack obrigatória das startups em Mac | Histórico | Plausível |
| O legado do Rails: Git, CI, CD, nuvem, métricas, estética | Startups Rails (GitHub, Heroku, Twitter, Engine Yard) | Histórico | Sim, como leitura histórica |
| Pós-2011: era de devs impacientes e reescritas constantes | Redes sociais, deploy fácil | 2017 | Opinião; a "fadiga de JavaScript" confirma em parte [C] |
| Ruby 3x3 pode manter Ruby relevante | Meta do core team | 2017 | Ruby 3.0 (2020) atingiu a meta num benchmark específico; YJIT trouxe ganhos reais [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby on Rails | Web | CRUD, produto web com time pequeno | — | Qualquer | Atual |
| Git / GitHub | Controle de versão | Sempre | — | Qualquer | Padrão |
| Heroku (PaaS) / AWS (IaaS) | Hospedagem | — | — | Nuvem | Atuais; Heroku perdeu espaço (Render, Fly.io, Kamal) [C] |
| Hudson/Jenkins | CI | — | — | — | Jenkins existe; GitHub Actions dominou [C] |
| Google Web Toolkit | Exemplo de aposta que morreu | — | Sempre | — | Obsoleto |
| MongoDB / NoSQL | Exemplo de onda de 2009 | Ver Akitando #49 | — | — | Atual em nicho |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "Rails (ou X) morreu, devo trocar?", ele mostraria que manchete não é dado e avaliaria se a ferramenta ainda resolve o problema, com comunidade ativa. [A/D]
- Se o PM perguntar o que estudar, ele diria: fundamentos e capacidade de aprender, várias linguagens, não uma só. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** desconfiar de previsões de morte; diversificar; Rails continua viável.
- **Concordo em parte:** a visão nostálgica de "artesanato perdido" é opinião; ferramentas modernas também trouxeram qualidade. [C]
- **Para o PM:** a escolha de stack hoje também depende de quão bem a LLM conhece a ferramenta; Rails, Django e Next.js são bem cobertos. [C]

## Correções
| No original | Correto |
|---|---|
| Em 2007 "Linus Torvalds decide resolver o problema e lança o Git" | O Git foi lançado em **2005**; em 2007 ele começava a ganhar adoção fora do kernel |

## Termos explicados para o PM
- **PaaS x IaaS:** PaaS (Heroku) você só envia o código e a plataforma roda; IaaS (AWS EC2) você recebe máquinas e cuida de tudo.
- **CI/CD:** integração contínua (testar a cada mudança) e entrega contínua (publicar automaticamente).
- **Ad hominem:** atacar a pessoa em vez do argumento.
- **Post hoc ergo propter hoc:** achar que, porque B veio depois de A, A causou B.
- **Not invented here:** recusar soluções prontas só porque foram feitas por outros.

## Ligações
- Guilda de Programadores - Religião e Esportes (2017): https://akitaonrails.com/2017/05/14/guilda-de-programadores-religiao-e-esportes/
- Rails venceu: o elefante na sala (2016): http://www.akitaonrails.com/2016/05/23/rails-venceu-o-elefante-na-sala
- A comunidade Ruby e a reputação (2016): http://www.akitaonrails.com/2016/08/19/a-comunidade-ruby-e-a-reputacao
- Akitando #24 e #25 - Sua Linguagem É Especial? (2018)
