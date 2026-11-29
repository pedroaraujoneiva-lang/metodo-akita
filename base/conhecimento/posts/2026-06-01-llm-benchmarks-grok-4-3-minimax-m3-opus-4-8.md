# LLM Benchmarks - Atualizando sobre Grok 4.3, MiniMax v3 e Opus 4.8

- **Fonte:** https://akitaonrails.com/2026/06/01/llm-benchmarks-grok-4-3-minimax-m3-opus-4-8/
- **Data:** 01/06/2026 · **Tipo:** benchmark
- **Situação em 2026:** Superado · o ranking foi refeito do zero no "benchmark v4" de setembro/2026; a conclusão ("use Opus e/ou GPT") continua.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Opus 4.8 empata com o 4.7 (só é mais rápido); Grok 4.3 e MiniMax M3 deixam de ser inusáveis, mas ficam no Tier B, uma ou duas gerações atrás de Opus e GPT.

## Quando a LLM deve consultar este cartão
- PM pergunta "qual modelo uso para programar?" ou "vale trocar para um modelo mais barato?".
- Avaliar código gerado por um modelo mais fraco (o que costuma faltar).
- Entender como o benchmark de código do Akita funciona (tarefa, rubrica, tiers).

## Regras práticas
1. Para programar, use por padrão Opus e/ou GPT (ele usa os dois ao mesmo tempo); preço não é motivo para trocar, porque o tempo consertando a saída de modelo barato custa mais que a economia. [A]
2. Ao comparar modelos, desconte diferenças de 2 a 3 pontos: é ruído de medição (95 vs 97). [A]
3. Num modelo Tier B, conte com 1 a 2 horas de correção por projeto. [A]
4. Ao revisar código de agente, confira se o frontend realmente "acende": no Grok 4.3 o Stimulus nunca era iniciado e metade da UI ficava morta sem erro. Teste a interface rodando, não só o backend. [A fato · D regra]
5. Confira se os mocks dos testes batem com a chamada real: o Grok fazia stub de `RubyLLM.stub :chat` mas o código chamava `RubyLLM::Chat.new`, então o teste passava sem testar nada. [A]
6. Nunca deixe o agente gravar segredos em arquivo do projeto: o MiniMax M3 criou um `.env` com a chave da API, contra o prompt. Revise todo arquivo gerado atrás de chaves. [A]
7. "Tier A" no benchmark exige quatro coisas juntas: testes mockando a biblioteca com assinatura correta, tratamento de erro em volta da chamada ao LLM com UI degradada, persistência que sobrevive a restart e a vários workers, e system prompt no lugar certo; e frontend funcionando. Use isso como checklist de completude. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Opus 4.8 ≈ Opus 4.7 | 95 vs 97, mesma experiência diária no Claude Code; só mais rápido | jun/2026 | Superado por Opus 5 / 5.5 (ver cartões posteriores) |
| O "Tier A barato" já existe (Kimi K2.6 a $0,30, Gemini 3.1 Pro a $0,40) | Grok 4.3 custa 5× mais que Kimi entregando menos | jun/2026 | Datado; o ranking v4 mudou |
| Barato com vazamento de chave sai caro | higiene de segredos pesa na nota | — | Atemporal |
| O resultado vale só para esta tarefa | um modelo Tier B aqui pode brilhar em outra tarefa | — | Atemporal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Opus 4.8 | Programar com agente | Padrão, junto com GPT | — | Claude Code | Superado por versões novas |
| GPT 5.4/5.5 xHigh (Codex) | Programar com agente | Padrão, junto com Opus | Mais caro por run (~$10-16) | Codex CLI | Superado por versões novas |
| Grok 4.3, MiniMax M3 | Modelos alternativos | Só se tiver motivo específico | Como padrão para código | OpenRouter/opencode | Tier B |
| Kimi K2.6, Gemini 3.1 Pro | Tier A barato | Quando custo importa muito | — | OpenRouter | Datado |
| opencode | Harness padrão do benchmark | Rodar modelos variados | DeepSeek V4 Pro quebra nele (bug `reasoning_content`) | CLI | Atual |
| DeepClaude | Rodar DeepSeek pelo Claude Code via OpenRouter | DeepSeek V4 Pro | — | Claude Code + variáveis de ambiente | Datado |
| Rails 8 + RubyLLM + Hotwire + Tailwind + Docker + Minitest | Stack da tarefa do benchmark | — | — | — | Atual |
| llm-coding-benchmark | Benchmark open source dele | Testar modelo que ele não cobre (fork + `config/models.json` + PR) | — | github.com/akitaonrails/llm-coding-benchmark | Atual |

## Receitas e comandos
- Chamada RubyLLM correta usada pelos modelos Tier A: `RubyLLM.chat(model:, provider: :openrouter, assume_model_exists: true)` + `with_instructions` + `add_message` + `ask` + `response.content`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para economizar trocando o modelo de código por um barato, ele recusaria: Opus a ~$1,10 por projeto já entrega Tier A. [A]
- Se um modelo novo sair, ele mede na mesma tarefa antes de opinar e separa benchmark de impressão de uso diário. [A]
- Se o PM for preciso nos pedidos, um modelo literal (Grok 4.3) pode servir; se for vago, atrapalha. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** usar o melhor modelo disponível para código; revisar mocks, frontend e segredos.
- **Concordo em parte:** "nenhuma vantagem em outro modelo, nem por preço" vale para quem programa projetos inteiros; para tarefas em volume (classificação, resumo) modelos baratos fazem sentido.
- **Discordo / alternativa:** nada relevante. Os nomes de versão (Opus 4.8, Grok 4.3, MiniMax M3) são posteriores ao meu conhecimento; precisa conferir no acervo.

## Termos explicados para o PM
- **Benchmark:** teste padronizado para comparar desempenho.
- **Tier A/B/C/D:** faixas de nota (A = entrega pronta para uso; B = usável com correções).
- **Harness:** o programa que "veste" o modelo e o deixa agir (ler arquivos, rodar comandos), ex.: Claude Code, Codex, opencode.
- **Mock/stub:** peça falsa usada no teste no lugar da real (ex.: fingir a resposta da API).
- **Stimulus:** biblioteca JavaScript do Rails que liga comportamento aos elementos da página.

## Ligações
- Série anterior: https://akitaonrails.com/2026/04/24/llm-benchmarks-parte-3-deepseek-kimi-mimo/
- Benchmark v4 (refeito): cartões 2026-09-15 parte 1 e parte 2.
