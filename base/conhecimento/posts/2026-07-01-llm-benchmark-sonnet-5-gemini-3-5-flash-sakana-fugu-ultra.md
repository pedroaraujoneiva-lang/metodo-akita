# LLM Benchmark: Sonnet 5 falha, Gemini Flash surpreende, Sakana Fugu quase chega ao Tier A

- **Fonte:** https://akitaonrails.com/2026/07/01/llm-benchmark-sonnet-5-gemini-3-5-flash-sakana-fugu-ultra/
- **Data:** 01/07/2026 · **Tipo:** benchmark
- **Situação em 2026:** Superado · ranking refeito no v4; continuam valendo as lições sobre fakes de teste que mentem e "harness importa".
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Sonnet 5 passou no Docker mas chamou uma API inexistente (58, Tier C); Gemini 3.5 Flash surpreendeu (93, Tier A); recomendação segue Opus 4.8 ou GPT 5.5, e o fluxo (harness, prompt, memória, testes) importa tanto quanto o modelo.

## Quando a LLM deve consultar este cartão
- Escrever ou revisar testes com fakes/mocks de bibliotecas externas.
- Revisar app de chat com LLM (histórico multi-turn, system prompt, persistência).
- PM pergunta se Sonnet (mais barato) serve no lugar do Opus.
- Escolher harness/ferramenta de agente.

## Regras práticas
1. Build verde e teste verde não provam integração correta. O fake do teste precisa imitar a biblioteca real: o Sonnet 5 criou `FakeChat` com `attr_accessor :messages`, o "writer" que não existe no RubyLLM, e o teste passou enquanto produção quebrava. Confira a assinatura do fake contra a biblioteca. [A]
2. Teste o recurso principal de ponta a ponta (clicar em "Enviar" de verdade); casca bonita (Tailwind, Docker, README, CI) não salva o coração quebrado. [A]
3. Num chat, reenvie o histórico ao modelo (`add_message`) e mande o system prompt (`with_instructions`); salvar e exibir o histórico não basta (Sakana e Step esqueceram). [A]
4. Persistência em arquivo é melhor que singleton em memória, mas precisa de lock contra concorrência, e `tmp/` some em container. [A]
5. Respeite a stack pedida (o prompt pedia Turbo Streams; Qwen fez SSE cru). [A]
6. Não deixe hash em variável de classe sem limite: vaza memória e perde tudo no restart. [A]
7. Programação séria: Opus 4.8 ou GPT 5.5; Tier B só para tarefa pequena, barata e revisada; open source/local para estudar. [A]
8. Pagando Anthropic para programar, use Opus, não Sonnet 5. [A]
9. Harness, prompt de sistema, memória do projeto e qualidade dos testes importam; o mesmo modelo num harness ruim vira "gerador de patch aleatório". [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Expectativa não compila" | Sonnet 5 marca forte, nota C | jul/2026 | Sim |
| Gemini 3.5 Flash muda a intuição sobre Gemini | 93, melhor não-Anthropic/OpenAI até então | mas custou ~$3,50 (churn de tokens) | Datado |
| Benchmark de fluxo é mais útil que de modelo | o trabalho real é manutenção por horas | — | Sim |
| Uso diário dele: OpenCode + oh-my-opencode-slim + GPT 5.5 | econômico e limpo para manter projetos open source | jul/2026 | Datado (ver posts posteriores) |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Opus 4.8 / GPT 5.5 | Programar | Padrão | — | Claude Code, Codex, OpenCode | Superado por versões novas |
| Claude Sonnet 5 | Modelo médio Anthropic | — | Código (API alucinada) | — | Datado |
| Gemini 3.5 Flash | Modelo rápido Google | Surpreendeu em código | Se custo for crítico (churn) | OpenRouter | Datado |
| Sakana Fugu Ultra, Qwen3.7 Max, Step 3.7 Flash | Alternativos Tier B | Tarefas pequenas | Projeto sério | — | Datado |
| OpenCode + oh-my-opencode-slim | Harness que ele usa no dia a dia | Manter projetos | — | Linux | Atual |
| SimpleCov, Brakeman, RuboCop, bundler-audit | Cobertura, segurança, estilo, auditoria de dependências em Rails | Todo projeto Rails | — | Ruby | Atual |
| ik_llama.cpp | Rodar modelos locais | Testes locais | — | RTX 5090 | Atual |

## Receitas e comandos
Integração RubyLLM exemplar (Gemini 3.5 Flash), Ruby:
```ruby
chat = RubyLLM.chat(model: @model, provider: :openrouter, assume_model_exists: true)
chat.with_instructions(SYSTEM_INSTRUCTION)
@conversation.messages.each { |msg| chat.add_message(role: msg.role.to_sym, content: msg.content) }
response = chat.complete
@conversation.add_message(role: :assistant, content: response.content)
```
(RubyLLM 1.16; confira a versão atual.) [A]

## Como o Akita decidiria (heurísticas)
- Se os testes passam mas o recurso principal nunca foi exercitado de verdade, ele não aceita. [A]
- Se o PM quiser trocar Opus por Sonnet para economizar em código, ele desaconselha. [A]
- Se um modelo "forte" sai, ele espera o benchmark; nome não vale nota. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** fakes que imitam a biblioteca real; teste de ponta a ponta; harness importa.
- **Concordo em parte:** julgamento do Sonnet 5 é de um run numa tarefa; ele mesmo diz que o benchmark não é universal.
- **Discordo / alternativa:** nada.

## Termos explicados para o PM
- **Fake:** versão de mentira de uma peça, para testes.
- **Multi-turn:** conversa com várias trocas, em que o modelo lembra das anteriores.
- **SSE:** forma simples de o servidor mandar dados contínuos ao navegador.
- **Race condition:** dois processos mexendo no mesmo dado ao mesmo tempo e corrompendo.
- **Churn de token:** gastar muitos tokens indo e voltando.

## Ligações
- Toolkit de IA: https://akitaonrails.com/2026/05/24/dicas-e-toolkit-de-ia-do-akita-ai-jail-ai-memory-ai-usagebar/
- Cartão anterior: 2026-06-14; Rio 3.5: 2026-06-15.
