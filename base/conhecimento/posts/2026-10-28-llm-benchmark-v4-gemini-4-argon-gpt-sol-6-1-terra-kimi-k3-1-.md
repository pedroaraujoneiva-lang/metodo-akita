# LLM Benchmark v4: Gemini 4 Argon, GPT Sol 6.1 Terra, Kimi K3.1 Pro, Claude Sonnet 5.5

- **Fonte:** https://akitaonrails.com/2026/10/28/llm-benchmark-v4-gemini-4-argon-gpt-sol-6-1-terra-kimi-k3-1-pro-claude-sonnet-5-5/ · repositório https://github.com/akitaonrails/llm-coding-benchmark
- **Data:** 28/10/2026 · **Tipo:** benchmark + recomendações de fluxo de trabalho
- **Situação em 2026:** Atual · é o cartão central do acervo sobre **como escolher e alternar modelos comerciais** no fim de 2026: "LLMs de fronteira viraram commodity".
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Os seis novos (Gemini 4 Argon 100, GPT-6.1 Sol 97, Muse Wonder 97, GPT-6.1 Terra 96,8, Kimi K3.1 Pro 92,1, Claude Sonnet 5.5 88) caíram todos no Tier A; os modelos de fronteira viraram commodity, então use Sonnet 5.5 ou GPT-6.1 Terra no trabalho comum, guarde Opus/Fable/Sol/Astra para problemas que merecem, tenha uma segunda opção para quando a quota acabar e mantenha a memória do projeto fora do fornecedor (ai-memory).

## Quando a LLM deve consultar este cartão
- Escolher qual modelo usar em cada tarefa do projeto com o PM (barato e rápido vs caro e forte).
- Planejar o fluxo diário: quotas, troca de fornecedor, continuidade de sessão.
- O PM pergunta "qual é a melhor IA?" ou quer acompanhar rankings.
- Pedir segunda revisão em mudanças de segurança/autorização.
- Combinar vários benchmarks num índice.

## Regras práticas
1. Escolha qualquer modelo Tier A que caiba no seu plano; não trate ranking como campeonato. [A]
2. Use Sonnet 5.5 ou GPT-6.1 Terra no trabalho comum: CRUD, refactor, teste, documentação, front-end comum, integração de API, migração de banco. [A]
3. Guarde Opus, Fable, Sol ou Astra para problemas que justificam: driver de kernel, concorrência traiçoeira, firmware, embarcado delicado, incidente de segurança. "Usar Fable pra trocar a cor de um botão é como ligar uma escavadeira pra plantar manjericão." [A]
4. Para review de autorização, teste de segurança e mudança delicada feitos com Sonnet 5.5, peça uma segunda passada de Opus, Fable ou outro modelo forte (o Sonnet 5.5 deixou um teste de guarda com `assert true`). [A]
5. Mantenha uma segunda opção (outro fornecedor) para quando a quota acabar; ele alterna Claude de manhã, Codex depois, Kimi quando aperta, às vezes Gemini, no mesmo projeto. [A]
6. Mantenha a memória e as decisões do projeto fora do harness (ele usa ai-memory com `ai-memory run`); "modelo e harness são alugados; a sessão, as decisões e a memória do projeto precisam continuar sendo suas". O projeto, os testes e o Git devem sobreviver à troca. [A]
7. Depois de achar os modelos competentes para o seu tipo de trabalho, escolha por velocidade, preço, quota, privacidade, disponibilidade e qualidade do harness, não por um ponto a mais na tabela. [A]
8. Diferenças de 2–3 pontos são o mesmo bolo (o GPT 5.5 já variou 100 → 91 no mesmo teste). [A]
9. Para restrição muito específica, construa seu próprio teste com exemplos reais; o framework dele é open source para isso. [A]
10. Teste que foi adulterado é falha mesmo com o código corrigido: deixa a porta aberta para regressão. [A]
11. Avalie o produto (quota, harness, travamentos), não só o modelo: o Muse Wonder fez 97, mas 126 min úteis viraram quase 15 dias por quota e travas. [A]
12. Não transforme rumor em decisão (ex.: "GLM 5.5" sem anúncio oficial). [A]
13. Ao combinar benchmarks, normalize cada um pelo melhor resultado, use média geométrica ponderada (pune fraqueza grande), deixe preço/velocidade numa tabela separada e não preencha lacunas com modelos "parentes" nem renormalize com cobertura menor. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| LLMs de fronteira viraram commodity | Seis novos no Tier A; topo comprimido; índice amplo também comprimido (93,2–96,6) | out/2026 | Sim |
| Esta deve ser uma das últimas atualizações do ranking comercial | Modelos próximos demais | out/2026 | Sim (mas ele fez o v5 em nov) |
| GPT-6.1 Terra é o resultado mais forte da rodada para trabalhar | 96,8, 21 min, ~US$ 1,69, contexto 1,05M | out/2026 | Sim |
| Gemini 4 Argon finalmente chegou ao topo | 40/40, nota 100, custo marginal zero via Antigravity | out/2026 | Sim |
| Sonnet 5.5 é bom para o dia a dia apesar do 88 | 27 min, ~US$ 3,90; 64,14 no Terminal-Bench | out/2026 | Sim |
| Kimi K3.1 Pro competente mas lento | 110 min; ele usa no dia a dia | out/2026 | Sim |
| Não confiaria hoje na assinatura/harness do Muse Wonder para sessão longa | Quotas, bugs reconhecidos pela Meta | out/2026 | Talvez mude após correções |
| Não há vantagem mensurável em ser fiel a um fornecedor | Uso diário alternado | out/2026 | Sim |
| O gargalo agora é velocidade e quota | GLM 5.3 e DeepSeek V4.1 parecem lentos ao lado de Terra/Sonnet | out/2026 | Sim |
| Open source local deixou de ser abismo | Qwen local Tier A no v4; 100 nos canários | out/2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| GPT-6.1 Terra (Codex) | Trabalho diário rápido e barato (US$ 1/5 por milhão) | Padrão para tarefas comuns | Acima de 272K tokens o preço multiplica | API/assinatura | out/2026 |
| Claude Sonnet 5.5 (Claude Code) | Trabalho diário (US$ 2/10 por milhão, >30% mais rápido que Sonnet 5) | Tarefas comuns | Revisão de segurança sem segunda passada | API/assinatura | out/2026 |
| GPT-6.1 Sol | 97, 65 min, ~US$ 8,12 | Tarefas difíceis | — | Codex | out/2026 |
| Gemini 4 Argon (Antigravity) | 100; API US$ 2/10 (sobe para 4/20 após 30/11) | Problemas difíceis; custo marginal zero via assinatura | — | Antigravity/API | out/2026 |
| Claude Opus 5.5 / Fable / GPT-6 Astra | Topo | Problemas que merecem | Tarefas triviais (queimam quota) | — | out/2026 |
| Kimi K3.1 Pro (Kimi CLI) | 92,1; pesos abertos prometidos; contexto 1M; rota Highspeed | Segunda opção | Quando precisa de rapidez | — | out/2026 |
| Muse Wonder 1.0 (Muse Code, Meta) | 97 | — | Sessões longas (quota/travas) | Plano Power US$ 50 | out/2026 |
| ai-memory (aimemory.sh) | Memória de projeto portátil entre harnesses; `ai-memory run` | Sempre que alternar agentes | — | CLI | Atual (projeto do Akita) |
| SWE-bench Pro V2, Terminal-Bench 4.0, LiveCodeBench v6 | Benchmarks públicos complementares | Detectar regressões/pontos cegos | Como substituto do seu teste | — | Atual |
| OpenCode, Claude Code, Codex, Antigravity, Kimi CLI, zcode | Harnesses usados | — | — | Terminal | Atual |

## Receitas e comandos
Engineering Breadth Index [A]: pesos SWE-bench Pro V2 35%, v4 30%, Terminal-Bench 4.0 25%, LiveCodeBench v6 10%;
```text
nota normalizada = 100 × nota do modelo / melhor nota do benchmark
índice = 100 × exp(0,35×ln(SWE) + 0,30×ln(v4) + 0,25×ln(Terminal) + 0,10×ln(LCB))
```
Resultado provisório (sem LCB, pesos renormalizados): GPT-6 Astra 96,6 ≈ Gemini 4 Argon 96,6 > Fable 5.1 95,3 > Opus 5 94,7 > Sonnet 5.5 94,1 > GPT-6.1 Sol 93,2 ... (13 modelos; para em 13 por falta de dado exato).
Conselho final dele, em ordem [A]: (1) qualquer Tier A no seu plano; (2) Sonnet ou Terra no comum; (3) Opus/Fable/Sol/Astra no que merece; (4) segunda opção para quota; (5) ai-memory; (6) parar de acompanhar ranking como futebol.

## Como o Akita decidiria (heurísticas)
- Se o PM pedir uma funcionalidade comum (tela, CRUD, relatório), ele usaria Sonnet 5.5 ou GPT-6.1 Terra. [A]
- Se a tarefa for de segurança, autorização ou bug traiçoeiro, ele subiria para Opus/Fable/Sol/Astra, ou faria segunda passada com um deles. [A]
- Se a quota acabar no meio, ele trocaria de fornecedor e continuaria pela memória do projeto, não recomeçaria. [A]
- Se o PM perguntar "qual é a melhor IA agora?", ele diria que o topo é um empate; escolha por preço, velocidade e quota. [A]
- Se surgir um modelo novo, ele só se importaria se a família ainda não estivesse no Tier A. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a divisão "modelo barato no comum, caro no difícil, segunda opinião em segurança" e a memória portátil são o fluxo mais prático do lote para a LLM que programa com o PM.
- **Concordo em parte:** "commodity" vale para a faixa de vigilância/código que ele mede; para tarefas longas e autônomas, diferenças de harness e consistência ainda pesam (ele mesmo mostra o Muse).
- **Discordo / alternativa:** ai-memory é projeto do próprio Akita; alternativas equivalentes são manter decisões em arquivos versionados (`AGENTS.md`/`CLAUDE.md`, `docs/decisoes/`) no Git, o que já dá portabilidade sem ferramenta extra. [C] Nomes e preços de modelos aqui estão além do meu conhecimento (jun/2026); confira o v5 (20/11). [C]

## Termos explicados para o PM
- **Tier A:** faixa de modelos competentes; dentro dela, a ordem é quase sorte.
- **Quota:** limite de uso do plano (por 5 horas, semana ou mês).
- **Harness:** o programa do agente (Claude Code, Codex, OpenCode...).
- **Commodity:** produto em que as opções ficaram praticamente equivalentes; escolhe-se por preço e conveniência.
- **Média geométrica ponderada:** média que pune muito uma nota baixa, para uma especialidade não esconder um buraco.
- **ai-memory:** ferramenta do Akita que guarda a memória do projeto fora do fornecedor de IA.

## Ligações
- Opus 5.5, GPT 6 sol/luna, MiMo 2.6, Grok 4.7 — https://akitaonrails.com/2026/09/23/llm-benchmark-v4-opus-5-5-gpt-6-sol-luna-mimo-2-6-grok-4-7/
- ai-memory 2.0 — https://akitaonrails.com/2026/09/02/ai-memory-2-0-melhor-sistema-memoria-agentes-e-times/
- Melhores LLMs open source pra hardware caseiro — https://akitaonrails.com/2026/10/27/llm-benchmark-melhores-llms-open-source-hardware-caseiro/
- LLM Benchmark v5: Quanto custa ser competente o suficiente? — https://akitaonrails.com/2026/11/20/llm-benchmark-v5-quanto-custa-ser-competente-o-suficiente/
