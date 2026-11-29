# LLM Benchmark: Kimi v2.7 code, GLM 5.2, Minimax M3 local

- **Fonte:** https://akitaonrails.com/2026/06/14/llm-benchmark-kimi-v2-7-code-glm-5-2-minimax-m3-local/
- **Data:** 14/06/2026 · **Tipo:** benchmark
- **Situação em 2026:** Superado · ranking refeito no v4; continuam válidos o raciocínio sobre modelos locais (memória total em MoE) e a regra de não confiar cego no scanner.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
GLM 5.2 (87) e Kimi K2.7 Code (86) entram no Tier A barato, mas programação séria segue sendo Opus 4.8/GPT 5.5; MiniMax M3 aberto não cabe nem em 128 GB, e modelo local bom e barato só lá por 2030.

## Quando a LLM deve consultar este cartão
- PM quer rodar modelo de IA local (no próprio computador) para programar.
- Escolher hardware para IA local (quanta memória precisa).
- Avaliar resultado de ferramenta automática de análise de código (falsos positivos).
- Decidir se um modelo open source serve para tocar um projeto inteiro.

## Regras práticas
1. Programação séria: Opus 4.8 ou GPT 5.5, dentro de Claude Code ou OpenCode. [A]
2. Para tocar projeto de verdade com agente, exija contexto de ~200 mil tokens com qualidade; a maioria dos open source não chega lá. [A]
3. Em modelo MoE, o que define a memória necessária é o total de parâmetros, não os ativos: todos os experts precisam ficar na memória. MiniMax M3 (~428B totais, ~23B ativos) não roda em 128 GB nem em 1-bit. [A]
4. Nunca confie cego num scanner automático: o dele acusou 6 "alucinações" que eram métodos do próprio app. Leia a integração à mão antes de condenar. [A]
5. Num app de chat, mande o system prompt (`with_instructions`); sem ele o assistente sobe sem persona nem guardrails. [A]
6. Limite o tamanho do que vai no cookie de sessão (risco de `CookieOverflow`) e isole a chamada ao LLM num service, não dentro do objeto de valor. [A]
7. Injete dependências (cliente do LLM, classe de serviço) para testar com fakes de assinatura correta, sem biblioteca de mock. [A]
8. "Versão nova" não é sempre "versão melhor"; a variante "Code" do Kimi regrediu. Meça. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Open source não está estagnado | GLM 5.1 (46, Tier C) → 5.2 (87, Tier A) em uma geração | jun/2026 | Sim (tendência) |
| Rodar M3 local não compensa | precisa Mac Studio 256-512 GB; nota seria a mesma da nuvem (78) | — | Sim para 2026 |
| Local barato e bom só ~2030 | fabricação de chips e memória vai toda para data center; quando a corrida esfriar, sobra capacidade | chute dele | Previsão |
| Open source local pode aliviar data centers no futuro | menos carga na nuvem | — | Previsão |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Opus 4.8 / GPT 5.5 | Programar | Padrão | — | Claude Code / OpenCode | Superado por versões novas |
| GLM 5.2 (Z.ai) | Tier A barato (assinatura) | Custo baixo | Endpoint lento (12-55 tokens/s) | Z.ai | Datado |
| Kimi K2.7 Code | Tier A barato (~$0,30) | Custo baixo | Esqueceu system prompt | OpenRouter | Datado |
| MiniMax M3 (GGUF, Ollama) | Pesos abertos | Só com Mac Studio 256+ GB | PC comum | — | Datado |
| Minisforum MS-S1 Max (Strix Halo, 128 GB) | Máquina local dele | Testes locais | Lento para uso sério | Linux | Atual |
| RTX 5090 (32 GB) | GPU | Modelos pequenos | Modelos grandes | — | Atual |
| Ollama / GGUF / Unsloth | Rodar modelos locais quantizados | IA local | — | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "vamos rodar IA local para economizar", ele diria que em 2026 não compensa para código: hardware caro e qualidade Tier B. [A]
- Se uma ferramenta automática acusar erro grave, ele confere manualmente antes de agir. [A]
- Para estimar se um modelo cabe na máquina: tamanho total do arquivo quantizado + sobra para KV cache e sistema. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a regra da memória total em MoE e a de ler à mão.
- **Concordo em parte:** "200k tokens de contexto" é régua dele, não medida; para tarefas pequenas e bem delimitadas, contexto menor serve. [C]
- **Discordo / alternativa:** a previsão "2030" é chute declarado; trate como opinião.

## Termos explicados para o PM
- **Open source / pesos abertos:** modelo cujos arquivos podem ser baixados e rodados por qualquer um.
- **MoE (mistura de especialistas):** modelo dividido em "especialistas"; só alguns trabalham por palavra, mas todos ocupam memória.
- **Quantização (Q4, Q3, 1-bit):** compactar o modelo usando menos bits por número; menor, mas perde qualidade.
- **KV cache:** memória que o modelo usa para lembrar a conversa atual.
- **Janela de contexto:** quanto texto o modelo consegue considerar de uma vez.
- **Injeção de dependência:** passar as peças que o código usa de fora, para poder trocá-las nos testes.

## Ligações
- Review do Minisforum MS-S1 Max: https://akitaonrails.com/2026/03/31/review-minisforum-ms-s1-max-amd-ai-max-395/
- Cartões anteriores da série: 2026-06-01, 2026-06-11.
