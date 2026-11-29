# Ensinando a questionar notícias | Frank Investigator

- **Fonte:** https://akitaonrails.com/2026/03/27/ensinando-a-questionar-noticias-frank-investigator/
- **Data:** 27/03/2026 · **Tipo:** post (projeto com LLMs + opinião sobre mídia)
- **Situação em 2026:** Atual · as técnicas para usar LLM sem viés de confirmação e alucinação valem; os exemplos políticos são opinião dele e de época.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Um pipeline de 15 etapas analisa uma notícia (omissões, falácias, reenquadramento, narrativa coordenada) com prompts estruturados e consenso de 3 LLMs; a lição técnica é que não se usa LLM para julgar perguntando "o que você acha?", porque ele confirma o que você sugere e inventa evidência.

## Quando a LLM deve consultar este cartão
- Projetar sistema em que um LLM avalia, classifica ou dá parecer (análise de documentos, contratos, normas, notícias).
- Reduzir alucinação e bajulação (sycophancy) do LLM.
- Combinar vários modelos e fontes com pesos.
- Acelerar uma suíte de testes que chama APIs de LLM.

## Regras práticas
1. Não use prompt aberto de opinião ("analise este artigo"). Divida em perguntas específicas e estruturadas ("liste as falácias neste trecho", "o que falta de contexto?", "a manchete bate com o corpo?"), sem revelar a opinião de quem pergunta. Isso corta o viés de confirmação. [A]
2. Em todo prompt analítico, inclua instrução explícita: use só URLs, fontes, números e citações presentes na entrada; o que não puder verificar, marque como "não verificável". [A]
3. Use modelos de empresas diferentes (Anthropic, OpenAI, Google) em paralelo; consenso ponderado por confiança, não maioria simples; quanto maior a discordância, menor a confiança final; modelo inconsistente vai para quarentena. [A]
4. Fonte primária (dado oficial, decisão judicial, estudo original) tem veto: se contradiz a afirmação, a confiança é limitada (60%) e o veredito vira "misto", mesmo que os 3 LLMs digam o contrário. [A]
5. Volume não é independência: várias matérias do mesmo grupo editorial contam como uma voz; citações circulares valem zero. [A]
6. O sinal mais forte de manipulação é a omissão: busque as perguntas que o texto deveria responder e não respondeu. [A]
7. O resultado deve ser relatório com pontos fortes e fracos, não selo de verdadeiro/falso; declare as limitações. [A]
8. A maior parte do esforço vai para filtrar ruído e falso positivo antes do LLM (filtro de URL, circuit breaker, detecção de paywall, filtro de duplicata). [A]
9. Agrupe vários analisadores numa única chamada de LLM quando possível (ele juntou 5), economizando custo. [A]
10. Nos testes, substitua chamadas de LLM e busca web por stubs (WebMock): a suíte caiu de 540 s para 1,4 s, o que acelera muito a iteração com agentes. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Colar notícia no ChatGPT não serve para checar | Ele confirma o enquadramento da pergunta, bajula (RLHF) e alucina | 2026 | Sim |
| Omissão é a principal forma de manipulação na mídia | Exemplos de coberturas que omitem fatos | mar/2026 | Opinião (forte), técnica é útil |
| Mídia brasileira manipula com pauta coordenada | Análise dele de 5 casos | Opinião política, mar/2026 | Opinião pessoal; tratar como tal [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby 4.0.1, Rails 8.1.2, SQLite WAL, Solid Queue/Cable | Base do app | — | — | Docker | Atual |
| Tailwind CSS v4, Turbo Streams | Interface com atualizações ao vivo | — | — | — | Atual |
| Ferrum (CDP) + Chromium headless | Buscar artigos (paywall, anti-bot) | — | — | — | Atual |
| Kamal + GHCR | Deploy | — | — | — | Atual |
| RubyLLM via OpenRouter | Consenso de 3 modelos | — | — | — | Atual |
| Claude Sonnet 4.6, GPT-5.4, Gemini 3.1 Pro | Modelos do consenso (segundo o texto) | — | — | — | Versões de mar/2026 |
| WebMock | Stubs de HTTP em testes | Sempre que testes chamam API externa | — | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser um LLM que "analise e diga se está certo" (ex.: um contrato ou documento normativo), ele quebraria em perguntas objetivas, exigiria citação do trecho, usaria mais de um modelo e daria peso maior à fonte primária (lei, decisão judicial, dado oficial). [D]
- Se os testes estão lentos por chamarem APIs, ele faria stub de tudo. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** toda a parte de engenharia contra viés e alucinação; é aplicável a qualquer análise de documentos.
- **Concordo em parte:** o próprio projeto embute escolhas de quem o desenhou (quais perguntas fazer, que fontes buscar); "o operador não opina" vale por análise, não pelo desenho do sistema. [C]
- **Discordo / alternativa:** a LLM que segue este cartão não deve reproduzir as opiniões políticas dos exemplos como fatos. [C]

## Correções
| No original | Correto |
|---|---|
| Consenso com "Claude Sonnet 4.6, GPT-5.4, Gemini 3.1 Pro" | O commit citado no mesmo post diz "Sonnet 4.6, GPT-4.1 Mini, Gemini 2.5 Pro"; os modelos podem ter sido trocados depois. Conferir no repositório. |

## Termos explicados para o PM
- **Sycophancy (bajulação):** tendência do LLM de concordar com você.
- **RLHF:** treino em que humanos avaliam respostas; o modelo aprende a agradar.
- **Fonte primária:** o documento original (lei, dado, decisão), não alguém falando sobre ele.
- **Stub:** resposta falsa e fixa usada em teste no lugar de um serviço real.

## Ligações
- Frank FBI (mesma arquitetura de consenso): https://akitaonrails.com/2026/03/09/atacando-fraudes-via-email-frank-fbi/
