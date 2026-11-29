# Vibe Code: Qual LLM é a MELHOR?? Vamos falar a REAL

- **Fonte:** https://akitaonrails.com/2026/01/29/vibe-code-qual-llm-é-a-melhor-vamos-falar-a-real/
- **Data:** 29/01/2026 · **Tipo:** benchmark (revisão em cadeia)
- **Situação em 2026:** Superado (ranking) / Atual (método) · os modelos mudam; a técnica de revisão em cadeia por vários modelos e a tese "qualidade = senioridade de quem pede" seguem.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Ele submeteu o TV Clipboard já "pronto" a revisões extensivas sucessivas de Opus 4.5, GPT 5.2 Codex, Kimi 2.5, Gemini 3 Pro e MiniMax 2.1 (~US$ 3 no total): cada um achou problemas diferentes, todos propuseram algo desnecessário, e nenhum dispensa revisão humana; a qualidade do app é proporcional à senioridade de quem pede.

## Quando a LLM deve consultar este cartão
- Revisar código antes de produção (usar mais de um modelo).
- O PM pergunta "qual IA faz o app perfeito sozinha?".
- Filtrar sugestões de revisão: o que é necessário x overengineering.

## Regras práticas
1. Faça revisão "extensiva" (segurança, otimização, testes) com mais de um modelo em sequência; é barato e cada um pega coisas diferentes. [A]
2. Filtre as sugestões: modelos propõem coisas desnecessárias (reforçar criptografia que era só ofuscação, rotina de limpeza em FIFO de kilobytes, proteção de overflow em arquivo que você controla). Decida pelo caso de uso. [A]
3. Diga explicitamente para remover código morto; vários modelos tentaram "melhorar" ou reimplementar sobras de um requisito abandonado. [A]
4. Itens que valem num web app real e escaparam dos primeiros revisores: timeouts do servidor, headers de segurança (HTTP e WebSocket), ping/pong de WebSocket para conexão ociosa, deadlock no shutdown. [A]
5. Segurança proporcional: não ponha "segurança da NASA" onde não precisa, nem senha de admin aberta em produção. Saiba o que você precisa, não só o que quer. [A]
6. Mesmo após 5 revisões, para produção ainda faltariam revisão manual, testes manuais, QA e scanner de segurança. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Na dúvida, use Claude Code": melhor equilíbrio velocidade/qualidade; plano Max compensa | — | Jan/2026 | Sim (jan/2026) |
| Opus é proativo demais, sugere coisinhas para parecer inteligente e esquece o importante | Revisão | Jan/2026 | Opinião |
| GPT 5.2 Codex e Gemini são mais "honestos", seguem o prompt mais de perto | — | Jan/2026 | Opinião |
| Kimi 2.5 bom, mais lento que Opus/GPT e melhor que GLM | — | Jan/2026 | Datado |
| Nenhuma LLM faz app perfeito para um "zero à esquerda"; 100% é matematicamente inalcançável | Esforço cresce exponencialmente | 2026 | Sim como heurística |
| IA é correlacionada ao conhecimento e experiência de quem usa | — | 2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Opus 4.5, GPT 5.2 Codex, Kimi 2.5, Gemini 3 Pro, MiniMax 2.1 | Revisores | Revisão em cadeia | — | OpenRouter/CLIs | Jan/2026 |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "deixa perfeito", ele perguntaria quais são os requisitos reais (uso, usuários, exposição) e pararia no que o caso exige. [A]
- Antes de produção, ele passaria o código por pelo menos dois modelos revisores e ainda faria revisão humana. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** revisão por múltiplos modelos e filtro humano das sugestões.
- **Concordo em parte:** "IA sem nenhuma inteligência" é retórica; o próprio texto mostra os modelos achando deadlocks e falhas reais.

## Termos explicados para o PM
- **Deadlock:** duas partes do programa esperando uma pela outra para sempre.
- **Headers de segurança:** instruções enviadas ao navegador para reduzir ataques (ex.: proibir a página dentro de iframes alheios).
- **Ping/pong:** mensagens periódicas para manter a conexão viva.
- **Overengineering:** complicar além do necessário.

## Ligações
- Vibe Code: TV Clipboard · https://akitaonrails.com/2026/01/28/vibe-code-eu-fiz-um-appzinho-100-com-glm-4-7-tv-clipboard/
