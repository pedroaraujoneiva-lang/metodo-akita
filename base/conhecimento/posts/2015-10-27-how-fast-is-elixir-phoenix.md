# How Fast is Elixir/Phoenix?

- **Fonte:** https://akitaonrails.com/2015/10/27/how-fast-is-elixir-phoenix/
- **Data:** 27/10/2015 · **Tipo:** benchmark (em inglês)
- **Situação em 2026:** Datado · Phoenix segue rápido e maduro (LiveView, 1.7+); o teste em plano gratuito do Heroku é de época. A lição de separar gargalo do banco e do framework permanece.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Phoenix responde páginas simples em microssegundos e aguenta carga sem derrubar requisições; quando a página carrega mil linhas do banco grátis, o gargalo é o banco, não o framework.

## Quando a LLM deve consultar este cartão
- Avaliar Elixir/Phoenix para um serviço com muita concorrência.
- Interpretar testes de carga.

## Regras práticas
1. Em teste de carga, isole variáveis: compare uma página sem banco com uma pesada para saber onde está o gargalo. [A]
2. Ambientes gratuitos/compartilhados sujam medições (vizinhos barulhentos); trate resultados como indicativos. [A]
3. Nunca crie endpoint que devolve centenas de KB de HTML e centenas de linhas; pagine e use cache. [A]
4. Não julgue linguagem por número de linhas de código. [A]
5. Teste em produção o quanto antes para ver a produtividade real. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Recomenda Phoenix facilmente para microsserviços | Velocidade + OTP | 2015 | Sim; hoje também para apps completos [C] |
| Elixir lembra a alegria de programar em Ruby pela primeira vez | — | 2015 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Elixir / Phoenix / Ecto | Web concorrente na BEAM | Tempo real, alta concorrência | Time sem tempo de aprender FP | — | Atual |
| Blitz.io | Teste de carga | — | Extinto; hoje k6, wrk, Locust [C] | Web | Obsoleto |
| Heroku free | Hospedagem | — | Plano gratuito extinto (2022) [C] | — | Obsoleto |

## Como o Akita decidiria (heurísticas)
- Se o PM precisar de muitas conexões simultâneas (chat, notificações em tempo real), Elixir/Phoenix é candidato forte. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** metodologia de isolar gargalos.

## Correções
| No original | Correto |
|---|---|
| "endpoins", "somemore", "miliseconds" | endpoints, some more, milliseconds |

## Termos explicados para o PM
- **Teste de carga:** simular muitos usuários ao mesmo tempo.
- **µs (microssegundo):** milésimo de milissegundo.
- **BEAM:** máquina virtual do Erlang/Elixir.

## Ligações
- Minha primeira semana aprendendo Elixir — https://akitaonrails.com/2015/11/03/my-first-week-learning-elixir/
- A Obrigatória "Flame War": Phoenix vs Node.js — https://akitaonrails.com/2015/12/03/the-obligatory-flame-war-phoenix-vs-node-js/
