# Eu Fiz um Sistema de Data Mining pra Minha Namorada Influencer — Dicas e Truques

- **Fonte:** https://akitaonrails.com/2026/03/04/eu-fiz-um-sistema-de-data-mining-pra-minha-namorada-influencer-dicas-e-truques/
- **Data:** 04/03/2026 · **Tipo:** post (relato de projeto com vibe coding + dicas técnicas)
- **Situação em 2026:** Atual · as lições (começar pelo desejo do usuário, idempotência, nil vs zero, prompts compostos, tool calling) são de projeto real de 2026 e seguem válidas.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Em 3 dias e 58 commits (com Claude escrevendo boa parte do código), ele fez um Rails 8 headless que coleta dados de redes sociais e eventos e entrega tudo por um bot de Discord; o que salvou o projeto foi partir do desejo da usuária, jobs idempotentes e prompts disciplinados.

## Quando a LLM deve consultar este cartão
- O PM descreve um sistema "para alguém usar" e a LLM precisa decidir se faz dashboard, relatório ou chatbot.
- Construir coletores/scrapers e jobs agendados (cron, filas).
- Integrar um LLM que consulta banco de dados via tool calling.
- Organizar prompts de um sistema que usa LLM em vários lugares.
- Decidir entre SQLite e Postgres para app pequeno.
- Tratar dado ausente vs dado zero em relatórios.

## Regras práticas
1. Antes de projetar, peça ao usuário final que descreva com as próprias palavras o que quer e grave num `IDEA.md`; esse documento vira o norte do projeto. Não comece por spec técnica nem por dashboard. [A]
2. Entregue a funcionalidade onde o usuário já está (aqui, Discord). Interface web só se for necessária. [A]
3. Todo job em segundo plano deve ser idempotente: rodar duas vezes não pode duplicar nem corromper dados. Use upsert por chave natural (`find_or_initialize_by(platform_post_id)`) e janela de deduplicação para snapshots. [A]
4. Separe erros esperados de erros reais: bloqueio e rate limit de scraping são engolidos e registrados (retry não ajuda); erro de banco, rede ou bug sobe para retry com backoff. [A] Não vale se o erro "esperado" for na verdade raro e importante; aí logue e alerte. [C]
5. Distinga `nil` ("não temos o dado") de `0` ("o dado é zero"). Diga isso explicitamente ao LLM em todo prompt com números, senão ele conclui coisas falsas. [A]
6. Guarde prompts em arquivos (YAML), com contexto base comum e trechos reutilizáveis (`never_invent`, `json_only`, `null_vs_zero`) incluídos por referência. Prompts duplicados acabam se contradizendo. [A]
7. Ferramentas (tools) do LLM devem devolver dados estruturados (hash/array), não texto formatado; o LLM formata melhor do que interpreta texto semiestruturado. [A]
8. LLM erra parâmetros de tool com frequência: faça clamp silencioso de limites e normalize entradas (`strip`, remover `@`) em vez de devolver erro, para evitar ida e volta que gasta tokens. [A]
9. LLM alucina datas: injete `current_datetime` em todo prompt que lida com tempo e peça ISO 8601 com fuso. [A]
10. Para extração estruturada de páginas (datas, preços), use LLM com temperatura baixa (0.1) e tenha fallback com regex. [A]
11. Respeite limites da plataforma de saída (Discord: 2000 caracteres), quebrando mensagens no último `\n`. [A]
12. Para scraping de sites que bloqueiam (Instagram), use API paga como fonte primária (Apify) e scraping próprio como fallback. [A]
13. Distribua os horários dos jobs para que nada pesado concorra com a entrega principal (digests às 9h). [A]
14. Feche o ciclo com o usuário: botões de feedback em cada item entregue alimentam análises futuras. [A]
15. App que serve uma pessoa: SQLite em produção com WAL basta; backup é copiar o arquivo. [A] Não vale com muitos escritores concorrentes. [D]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Documento de desejos vale mais que spec funcional | Spec o levaria a um dashboard que ela não abriria | mar/2026, usuária única | Sim |
| Mérito do código é do Claude; direção e validação são humanas | Claude não sabe o que a usuária precisa | mar/2026 | Sim |
| Idempotência é o conceito central de jobs | Rate limit, falha e reinício vão acontecer | atemporal | Sim |
| SQLite em produção funciona | Rails 8 trata SQLite como cidadão de primeira classe; escrita previsível | Rails 8.1 | Sim, para baixa concorrência |
| Sem interface web | Usuária já vive no Discord | caso específico | Sim, como heurística |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Rails 8.1 + Solid Queue/Solid Cache | App headless com jobs e cache sem Redis | Apps pequenos/médios | — | Docker/Linux | Atual |
| SQLite3 (WAL) | Banco em produção | Poucos escritores | Muitos escritores simultâneos | Bind mount Docker | Atual |
| RubyLLM | Integração com LLMs e tool calling em Ruby | Rails + LLM | — | Qualquer | Atual |
| Claude Sonnet via OpenRouter, Grok | LLMs do bot | — | — | API | Modelos mudam; conferir versão |
| Ferrum + chromedp/headless-shell | Scraping com Chrome headless | Sites sem API | Sites que bloqueiam muito | Container separado | Atual |
| Discordrb | Bot de Discord | Interface conversacional | — | — | Atual |
| Apify | Scraping pago de Instagram | Fonte primária confiável | — | API | Atual |
| Gemini (Nano Banana 2) | Geração de imagens | — | — | API | Atual |
| TMDB, IGDB, AniList, SteamSpy | Dados de filmes, jogos, animes | Contexto externo | — | APIs | Atual |
| Docker Compose (4 serviços) | Deploy | — | — | Linux | Atual |

## Receitas e comandos
- Compose com âncora YAML `x-app: &app` reaproveitada em `app`, `jobs` (`rake solid_queue:start`), `discord` (`rake discord:start`) e `chrome`; limites de memória por serviço; `depends_on: condition: service_healthy` com healthcheck em `/up`. [A]
- Bypass do socat do `chromedp/headless-shell`: GET em `/json/version` com header `Host: localhost`, pegar `webSocketDebuggerUrl` e trocar o host `127.0.0.1` pelo nome do serviço (`chrome:9222`), passando o ws_url direto ao Ferrum. [A]
- Clamp: `[[val.to_i, 1].max, 50].min`. [A]
- Jobs em `config/recurring.yml` com `schedule: every day at 3am` etc. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "um painel de dados para a equipe", ele perguntaria antes o que a pessoa quer responder no dia a dia e talvez entregasse um bot no canal que ela já usa. [D]
- Se o PM pedir um coletor que roda todo dia, ele exigiria idempotência e testes antes de qualquer outra coisa. [A]
- Se o PM perguntar "Postgres ou SQLite?" para app de um usuário, SQLite. [A]
- Se um LLM for usado em produção, ele trataria o LLM como componente falível: entradas normalizadas, prompts centralizados, data atual injetada. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** começar pelo desejo, idempotência, nil vs zero, prompts em arquivos.
- **Concordo em parte:** engolir erros de scraping em silêncio. Melhor registrar contagem e alertar se a taxa de bloqueio subir muito; senão o sistema pode parar de coletar sem ninguém notar. [C]
- **Discordo / alternativa:** scraping de redes sociais tem risco de violar termos de uso; para uso comercial, prefira APIs oficiais ou serviços pagos (como ele fez com Apify). [C]

## Termos explicados para o PM
- **Idempotente:** fazer a mesma operação duas vezes dá o mesmo resultado que fazer uma; como apertar o botão do elevador duas vezes.
- **Tool calling:** o LLM escolhe "ferramentas" (funções do sistema) para consultar dados e depois responde com base no resultado.
- **Headless:** sem tela/interface; o programa roda em segundo plano.
- **Backoff:** esperar cada vez mais entre tentativas após falha.
- **WAL (SQLite):** modo de gravação que permite ler enquanto escreve.

## Ligações
- 37 dias de imersão em vibe coding (índice da série): https://akitaonrails.com/2026/03/05/37-dias-de-imersão-em-vibe-coding-conclusão-quanto-a-modelos-de-negócio/
