# Benchmark de LLMs pra Coding (Maio 2026): DeepSeek v4, Kimi v2.6, Grok 4.3, GPT 5.5

- **Fonte:** https://akitaonrails.com/2026/04/24/llm-benchmarks-parte-3-deepseek-kimi-mimo/
- **Data:** 24/04/2026 (atualizado 06/05/2026) · **Tipo:** benchmark (versão canônica de abr–mai/2026)
- **Situação em 2026:** Superado · era a versão canônica em maio/2026, mas o próprio autor refez os testes depois (benchmarks v4 e v5, jul–nov/2026, em outros lotes). Vale pela rubrica de 8 dimensões, pela lição de auditar contra o código-fonte e como retrato datado de modelos.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Reauditando 24 modelos contra o código-fonte da biblioteca (e não de memória) e com uma rubrica de 8 dimensões, ele descobriu que várias "alucinações" eram API válida; Opus 4.7 e GPT 5.4 empataram no topo (97), GPT 5.5 veio em 3º (96, 40% mais barato que o 5.4), Kimi K2.6 e Gemini 3.1 Pro viraram opções Tier A baratas, e nenhum modelo local chegou a Tier A.

## Quando a LLM deve consultar este cartão
- Avaliar código gerado por qualquer modelo/agente (a rubrica serve como checklist de revisão).
- Escolher modelo para agente de código, sabendo que o retrato é de mai/2026.
- Decidir entre multi-modelo e modelo único.
- Saber o que separa um projeto "pronto para produção" de um protótipo.

## Regras práticas
1. Antes de acusar um modelo de inventar API, confira no código-fonte da biblioteca instalada. Ele errou isso e precisou refazer o ranking. [A]
2. Avalie código gerado em várias dimensões, não só "a chamada está certa": entregas completas (Dockerfile, compose, README real, Gemfile) 25%, uso correto da biblioteca 20%, qualidade dos testes 15%, tratamento de erro 10%, persistência/multi-turn 10%, front (Turbo/Stimulus) 10%, arquitetura 5%, prontidão para produção 5%. [A]
3. O que os projetos Tier A têm em comum: (a) testes com um fake da dependência externa com a assinatura real, cobrindo caminho feliz e de erro, e bloqueio de chamadas reais (WebMock); (b) `rescue` em volta da chamada externa com erro tipado e UI degradada; (c) persistência que sobrevive a reinício e funciona com vários workers (cookie de sessão ou cache com TTL), nunca singleton/variável de classe; (d) prompt de sistema explícito. [A]
4. Padrões defensivos do melhor código: checagem prévia de chave de API, status HTTP diferentes para erro de configuração (503) e de execução (502), objeto de formulário separado do modelo de domínio, fábrica de cliente injetada para testes. [A]
5. Muitos testes sem mockar a dependência é "teatro de cobertura". [A]
6. Escolha um modelo Tier A e use-o sozinho; otimize o prompt, não a orquestração. Os bons já planejam e executam internamente; subagente mais barato costuma ser pior. Multi-modelo é para pipelines com escopos separados (classificador barato filtrando, modelo grande processando o resto). [A]
7. O harness muda o resultado (Claude Code vs opencode; DeepSeek V4 Pro só funcionou via DeepClaude). [A]
8. Comportamento importa além do score: ele preferia Opus 4.6 no dia a dia porque o 4.7 gasta mais tokens (novo tokenizer, 1–1,35x) e "otimiza" pulando etapas. [A]
9. Preço por execução muda com assinatura: no plano Pro do ChatGPT/Codex, o custo marginal some até a cota. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Opus 4.6 é a escolha diária (por comportamento) | Previsível, defensivo | abr–mai/2026 | Superado por modelos posteriores (ver cartões de jul–nov/2026) |
| Kimi K2.6 (US$ 0,30) e Gemini 3.1 Pro (US$ 0,40) são o "sweet spot" custo-benefício | Tier A, 3–4x mais baratos que Opus | mai/2026 | Datado |
| "A China alcançou" precisa de ressalvas | Só 2 de 13 modelos chineses em Tier A | mai/2026 | Revisto depois (conferir benchmarks v4) |
| GLM 5.1 regrediu | DSL inventada + histórico descartado | abr/2026 | Datado |
| Local ainda não substitui Claude | Melhor local em Tier C | mai/2026 | Revisto em out/2026 (outros cartões) |
| "Coder" no nome não garante agente de código | Qwen Coder em Tier D | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Opus 4.7 / 4.6, Sonnet 4.6 | Agente de código | — | — | — | Superados |
| GPT 5.4 / 5.5 xHigh (Codex) | Agente de código | Assinantes Pro | Pagando por token (caro) | — | Superados |
| Kimi K2.6, Gemini 3.1 Pro | Tier A barato | Custo importa | — | API | Datados |
| DeepSeek V4 Pro / Flash | Barato | Via DeepClaude (Pro); Flash US$ 0,01 | Pro em opencode | API | Datados |
| opencode, Claude Code, Codex, DeepClaude | Harnesses | — | — | — | Atuais |
| ruby_llm 1.14.1 | Biblioteca testada | — | — | Ruby | Atual |

## Receitas e comandos
- Padrão correto RubyLLM: `chat = RubyLLM.chat(model:, provider: :openrouter, assume_model_exists: true); chat.with_instructions(SYSTEM_PROMPT); history.each { |m| chat.add_message(role: m.role.to_sym, content: m.content) }; chat.ask(prompt).content`. [A]
- Tiers: A ≥ 80 (produção com patch < 30 min), B 60–79 (1–2 h), C 40–59 (retrabalho grande), D < 40 (descartar). [A]
- Rubrica pública: `docs/audit_prompt_template.md` no repositório llm-coding-benchmark. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "esse código do agente está pronto?", ele verificaria entregas, testes com fake real, tratamento de erro, persistência multi-worker e segurança (XSS, CSRF, `.env` fora do repositório). [D]
- Se o PM quiser economizar com dois modelos num projeto novo, ele diria para usar um bom modelo sozinho. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** auditar contra a fonte; rubrica multidimensional; Tier A como checklist.
- **Concordo em parte:** pesos da rubrica refletem um app web específico; para outros domínios, ajuste. [C]
- **Discordo / alternativa:** para escolher modelo hoje, use os benchmarks mais recentes do autor, não este. [C]

## Correções
| No original | Correto |
|---|---|
| Título diz "Maio 2026", data do post 24/04/2026 | Publicado em abril e atualizado em 06/05/2026 |
| No texto: "GPT 5.4 xHigh empata em primeiro com Opus 4.7 (94/100)" | A tabela final dá 97/100 para ambos |
| No texto: Kimi K2.6 "Tier A (84)", K2.5 "(66)", MiMo "(64)", GLM 5.1 "(43)" | Tabela final: 87, 69, 67, 46 (números da versão final da rubrica) |
| Melhor local "Tier C (52/100)" na conclusão | Tabela dá 55 para Qwen 3.5 35B local |

## Termos explicados para o PM
- **Rubrica:** tabela de critérios com pesos para dar nota.
- **Multi-worker safe:** funciona quando o servidor roda várias cópias do app ao mesmo tempo.
- **Fake/FakeChat:** imitação controlada de um serviço externo usada em testes.
- **Tokenizer:** a forma como o modelo corta o texto em pedaços; afeta o custo.

## Ligações
- Parte 1: https://akitaonrails.com/2026/04/05/testando-llms-open-source-e-comerciais-quem-consegue-bater-o-claude-opus/
- Parte 2 (multi-modelo): https://akitaonrails.com/2026/04/18/llm-benchmarks-parte-2-multiplos-modelos/
- Planner + Executor: https://akitaonrails.com/2026/04/25/llm-benchmarks-vale-a-pena-misturar-2-modelos/
- DeepClaude: https://akitaonrails.com/2026/05/04/llm-benchmarks-deepseek-unlocked-deepclaude/
