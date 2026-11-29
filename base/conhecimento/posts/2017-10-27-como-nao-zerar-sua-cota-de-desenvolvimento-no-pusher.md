# Como Não Zerar sua Cota de Desenvolvimento no Pusher

- **Fonte:** https://akitaonrails.com/2017/10/27/como-nao-zerar-sua-cota-de-desenvolvimento-no-pusher/
- **Data:** 27/10/2017 · **Tipo:** tutorial
- **Situação em 2026:** Datado nos detalhes (Webpacker, pusher-js 4.2, Figaro) · o princípio "desenvolvimento e testes não falam com serviços externos reais; use um falso local" é atemporal.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Testes e desenvolvimento não devem chamar serviços externos de verdade: além de falhar ao acaso, consomem cota e bloqueiam o time; rode um clone local do serviço (Pusher Fake) e mantenha toda a configuração em variáveis de ambiente coerentes.

## Quando a LLM deve consultar este cartão
- Integrar com serviço externo pago ou com limite (notificações em tempo real, e-mail, pagamento, APIs de IA).
- Testes que falham "às vezes" por depender da internet.
- Organizar os processos de desenvolvimento local (Procfile, foreman).

## Regras práticas
1. Nunca faça conexões reais a sistemas externos em testes: falham aleatoriamente e gastam cota. Use mock ou servidor falso. [A]
2. Cuidado com chave compartilhada: o time inteiro e o CI usando a mesma chave de desenvolvimento esgotam a cota gratuita e travam todos. [A]
3. Guarde chaves e endereços em variáveis de ambiente (dotenv/Figaro), nunca no código. [A]
4. Prefira subir o servidor falso como processo separado (via `Procfile.dev` + foreman) em vez de dentro do servidor web, porque servidores que fazem fork (Puma com vários workers) quebram. [A]
5. Use valores padrão no shell (`${VAR:-padrão}`) e garanta que servidor falso, backend e JavaScript leiam exatamente as mesmas variáveis; porta diferente = erro de conexão. [A]
6. Nos testes, deixe a própria biblioteca subir o falso e limpar o estado a cada teste (comportamento determinístico). [A]
7. Para depurar a configuração no navegador, inspecione a instância (`Pusher.instances[0]` no console). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Pusher é uma das melhores opções SaaS de WebSockets | Sempre foi confiável | 2017 | Existe; alternativas: Ably, Soketi, Action Cable / Solid Cable no Rails [C] |
| Mockar sistema complexo (HTTP + WebSocket) não é trivial; use um clone pronto | Pusher Fake implementa as APIs | 2017 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Pusher | WebSockets como serviço | Tempo real sem servidor próprio | Quando o framework já resolve (Action Cable) [C] | SaaS | Atual |
| pusher-fake | Clone local do Pusher | Dev e testes | Produção | Ruby | Existe (conferir manutenção) [C] |
| foreman + Procfile.dev | Subir vários processos locais | Dev | — | Linux/macOS | Atual; Rails gera `bin/dev` com foreman [C] |
| Figaro / dotenv-rails | Variáveis de ambiente | Config | — | Ruby | dotenv ativo; Rails também tem `credentials` [C] |
| mailcatcher | Capturar e-mails em dev | Dev | — | Ruby | Existe; letter_opener também |
| Webpacker | JS no Rails | — | Hoje | Rails 5–6 | Descontinuado; Rails 7+ usa importmap/jsbundling [C] |

## Receitas e comandos
```
pusherfake: pusher-fake -i ${PUSHER_APP:-xpto} --socket-host 0.0.0.0 --socket-port ${PUSHER_WS_PORT:-45449} --web-host 0.0.0.0 --web-port ${PUSHER_PORT:-8888} -k ${PUSHER_KEY:-abcd1234} -s ${PUSHER_SECRET:-abcd1234}
```
- Iniciar tudo: `foreman start -f Procfile.dev -p 3000`. [A]
- Em dev: `Pusher.host = ENV['PUSHER_HOST']` e `Pusher.port = ENV['PUSHER_PORT']`; no JS, `wsHost`/`wsPort` das mesmas variáveis. Nos testes: `require "pusher-fake/support/rspec"` em `spec/support`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM integrar um serviço externo com cota (ex.: API de IA paga), ele faria testes com um falso local e chaves separadas por ambiente e por pessoa. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** isolamento de testes; variáveis de ambiente coerentes; processos separados.
- **Complemento:** para APIs HTTP comuns, gravar e reproduzir respostas (VCR, WebMock em Ruby; `responses`/`respx` em Python) é o caminho mais simples. [C]
- **Alternativa:** em Rails 8, Action Cable com Solid Cable dispensa serviço externo para tempo real em apps pequenos. [C]

## Correções
| No original | Correto |
|---|---|
| Primeiro exemplo JS: `new Pusher(<%= ENV['PUSHER_APP] %>, { cluster: <%= ENV['PUSHER_KEY'] %> ...` | O primeiro argumento é a **chave** (`PUSHER_KEY`), o `cluster` é `PUSHER_CLUSTER`, e falta fechar a aspa em `'PUSHER_APP'`; valores de texto precisam de aspas no JS gerado |

## Termos explicados para o PM
- **WebSocket:** conexão que fica aberta entre navegador e servidor para mensagens instantâneas (chat, notificações).
- **Cota:** limite de uso de um plano (ex.: 200 mil mensagens por dia).
- **Mock / fake:** imitação de um serviço usada em testes.
- **Determinístico:** sempre dá o mesmo resultado nas mesmas condições.

## Ligações
- Iniciante: Longa Vida ao PhantomJS (2017): https://akitaonrails.com/2017/10/31/iniciante-longa-vida-ao-phantomjs-vamos-usar-chrome-headless-agora/
