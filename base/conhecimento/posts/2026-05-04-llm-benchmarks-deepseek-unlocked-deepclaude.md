# LLM Benchmarks: DeepSeek Destravado! Use DeepClaude

- **Fonte:** https://akitaonrails.com/2026/05/04/llm-benchmarks-deepseek-unlocked-deepclaude/
- **Data:** 04/05/2026 (atualizado 11/05/2026) · **Tipo:** benchmark + tutorial
- **Situação em 2026:** Superado (ranking) · números de mai/2026; a técnica de rodar outro modelo dentro do Claude Code via variáveis de ambiente e a lição "o harness pode valer 15–20 pontos" continuam úteis.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Trocando só o harness (opencode → Claude Code com o endpoint redirecionado para o OpenRouter via DeepClaude), o DeepSeek V4 Pro saiu de 69/B e "não mensurável" para 89/A, a US$ 3,14 em 18 min: o loop de agente forte completa as entregas que o harness fino deixava faltando.

## Quando a LLM deve consultar este cartão
- Usar Claude Code com um modelo não-Anthropic (sem assinatura Anthropic ou para comparar).
- Um modelo falha num harness com erro de protocolo (`reasoning_content`).
- Configurar segredos e variáveis de ambiente num runner sem versionar chaves.

## Regras práticas
1. Se um modelo vai mal num harness, teste-o em outro antes de descartá-lo: mesmo modelo, mesmo prompt, +15–20 pontos só pela troca de loop de agente. [A]
2. Para usar Claude Code com outro modelo, defina `ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_DEFAULT_{OPUS,SONNET,HAIKU}_MODEL` e `CLAUDE_CODE_SUBAGENT_MODEL`, e remova `ANTHROPIC_API_KEY` do ambiente do processo (senão o SDK pode preferi-la). [A]
3. Saiba as limitações do redirecionamento: sem entrada de imagem, sem ferramentas MCP, cache explícito da Anthropic ignorado (custo por turno um pouco maior). [A]
4. Em configurações versionadas, referencie segredos indiretamente (`"$OPENROUTER_API_KEY"`) e registre nos logs quais overrides foram aplicados, com segredos mascarados. [A]
5. Modelos de raciocínio com "thinking mode" podem exigir que o raciocínio seja devolvido no histórico; harnesses que o removem falham no 2º turno. No opencode, a correção exige `interleaved: { field: "reasoning_content" }` na config do modelo. Alternativa: DeepSeek-TUI. [A]
6. Registrar um subagente, mesmo que nunca chamado, pareceu levar o planejador a decompor melhor (unidades menores, DI mais limpa): +5 pontos, sinal fraco de uma amostra. [A] (Contraste: na parte 2 ele desaconselhou subagente "placebo"; ver tensões.)
7. Multi-turn em app web sem estado é difícil: cuidado com controller que descarta histórico e com cookie de sessão que estoura (~10 turnos, `CookieOverflow`); guarde histórico em cache/banco. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| DeepSeek V4 Pro via DeepClaude é o "Tier A sem assinatura Anthropic" | 89/100, US$ 3,14 | mai/2026 | Datado |
| A regressão do Claude Code é específica do Opus, não do harness | DeepSeek no mesmo harness usou API certa | mai/2026 | Hipótese com amostra pequena |
| Quem tem Opus não ganha trocando | −8 pontos, −US$ 0,66 | mai/2026 | Datado |
| Todo planejador forte ignora subagentes em tarefa coesa | Agora inclui DeepSeek | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| DeepClaude (shim de shell) | Claude Code com outro backend | Comparar modelos, evitar Anthropic | Precisa de visão ou MCP | Linux/macOS | Atual |
| DeepSeek-TUI | Agente em Rust para DeepSeek | Uso dedicado de DeepSeek | — | Vários | Atual |
| opencode (PR #24146) | Suporte a thinking mode | Com `interleaved` configurado | Sem a config | — | Atual |
| OpenRouter `/anthropic`, DeepSeek API, Fireworks | Backends compatíveis | — | — | — | Atual |
| DeepSeek V4 Pro | Modelo testado | — | — | — | Datado |

## Receitas e comandos
- `git clone https://github.com/aattaran/deepclaude ~/Projects/deepclaude; ln -sf ~/Projects/deepclaude/deepclaude.sh ~/.local/bin/deepclaude; deepclaude --status`; `deepclaude --provider openrouter --model deepseek/deepseek-v4-pro`. [A]
- Runner: campo `env_overrides` com convenções `$VAR` (indireto) e `UNSET:VAR` (remover). [A]

## Como o Akita decidiria (heurísticas)
- Se o PM não quiser assinar Anthropic mas gostar do Claude Code, ele apontaria o Claude Code para outro modelo via variáveis de ambiente. [D]
- Se um modelo "não funciona", ele investigaria o protocolo e o harness antes de concluir. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** testar em mais de um harness; segredos por referência.
- **Concordo em parte:** "+5 por subagente registrado" é uma amostra; não configure subagentes fictícios esperando ganho. [C]
- **Discordo / alternativa:** verifique os termos de uso de cada ferramenta/provedor antes de redirecionar endpoints em ambiente corporativo. [C]

## Termos explicados para o PM
- **Shim:** pequeno programa "intermediário" que muda para onde outro programa se conecta.
- **Endpoint:** o endereço do serviço que responde às chamadas.
- **Thinking mode:** modo em que o modelo gera um raciocínio interno antes da resposta.
- **Variável de ambiente:** configuração passada ao programa pelo sistema, fora do código.

## Ligações
- Parte 3 (canônico): https://akitaonrails.com/2026/04/24/llm-benchmarks-parte-3-deepseek-kimi-mimo/
- Planner + Executor: https://akitaonrails.com/2026/04/25/llm-benchmarks-vale-a-pena-misturar-2-modelos/
