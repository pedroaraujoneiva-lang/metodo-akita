# Ex Manga Downloadr - Parte 5: Deixando mais robusto!

- **Fonte:** https://akitaonrails.com/2015/12/06/ex-manga-downloadr-part-5-making-it-more-robust/
- **Data:** 06/12/2015 · **Tipo:** tutorial / relato honesto de dívida técnica
- **Situação em 2026:** Atemporal (lições) · limitar concorrência contra fontes externas, retry com limite e espera, supervisão e assumir dívida técnica conscientemente valem; HTTPotion e Poolboy perderam espaço (hoje Req com retry embutido, `Task.async_stream` com `max_concurrency`).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Ao raspar uma fonte que limita acessos, limite as conexões simultâneas, tente de novo com espera e teto de tentativas, e isole falhas com supervisão; quando o design não permite, registre a gambiarra como dívida técnica.

## Quando a LLM deve consultar este cartão
- Integrar com APIs/sites instáveis ou com limite de taxa.
- Processar listas grandes em paralelo sem derrubar tudo por uma falha.
- Decidir entre correção rápida e redesenho.

## Regras práticas
1. Limite a concorrência contra serviços externos (pool de workers); milhares de requisições de uma vez fazem a fonte falhar tudo. [A]
2. Faça retry só para erros transitórios (timeout, 5xx), com espera entre tentativas e número máximo; depois, falhe com mensagem clara. [A] (Hoje: backoff exponencial com jitter.) [C]
3. Em Elixir, `Task.async` liga a tarefa ao processo chamador: se ela quebra, o chamador cai; use `Task.Supervisor` ou `async_nolink`. [A]
4. Para processar lista grande de forma resiliente, mantenha o estado da lista num processo supervisionado que reinicia e continua do próximo item. [A]
5. Quando a solução rápida vai contra a boa prática ("não usar try/catch em Elixir"), assuma explicitamente como dívida técnica e planeje pagar. [A]
6. Tenha mecanismo de retomada (checkpoint) em processos longos. [A, parte 4]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Admitiu falha de design e usou try/catch que ele mesmo condenou | Domingo à tarde, pragmatismo | 2015 | Honestidade exemplar |
| Retry de 50 vezes com 1 s | Heurística | 2015 | Muitas tentativas; prefira backoff exponencial com menos tentativas [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Poolboy | Pool de workers | Limitar concorrência | Hoje `Task.async_stream(max_concurrency:)` cobre muitos casos [C] | Erlang/Elixir | Ativo, menos usado |
| Task.Supervisor | Supervisionar tarefas | Tarefas que podem falhar | — | Elixir | Atual |
| GenServer / Agent | Estado em processo | Fluxos com estado | — | Elixir | Atuais |
| HTTPotion | HTTP | — | Abandonado; Req tem retry nativo [C] | Elixir | Obsoleto |

## Receitas e comandos
```elixir
# 2026 [C]
urls
|> Task.async_stream(&download/1, max_concurrency: 10, timeout: 30_000, on_timeout: :kill_task)
|> Enum.to_list()
Req.get!(url, retry: :transient, max_retries: 5)
```

## Como o Akita decidiria (heurísticas)
- Se o PM precisar baixar dados de um site/API que limita acessos, a LLM limita concorrência, implementa retry com teto e documenta qualquer atalho como dívida. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** integralmente; o relato da dívida é didático.
- **Complemento:** ao fazer scraping, respeite termos de uso e robots.txt dos sites. [C]

## Correções
| No original | Correto |
|---|---|
| "scrapping" | scraping |
| Retry só testa `status > 499` | 429 (Too Many Requests) também deveria disparar retry com espera [C] |

## Termos explicados para o PM
- **Retry:** tentar de novo depois de uma falha temporária.
- **Backoff:** aumentar a espera entre tentativas.
- **Supervisor:** processo que vigia outros e os reinicia se caírem.
- **Pool de workers:** número fixo de "trabalhadores" que atendem a fila.

## Ligações
- Ex Manga Downloadr - Parte 4: Aprendendo Através do Refactoring — https://akitaonrails.com/2015/12/03/ex-manga-downloadr-part-4-learning-through-refactoring/
- Tradução: Dívida Técnica — https://akitaonrails.com/2008/12/18/tradu-o-d-vida-t-cnica/
