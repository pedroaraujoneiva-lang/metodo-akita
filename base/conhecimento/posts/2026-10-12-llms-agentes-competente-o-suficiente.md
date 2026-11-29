# LLMs + Agentes = competente o suficiente

- **Fonte:** https://akitaonrails.com/2026/10/12/llms-agentes-competente-o-suficiente/
- **Data:** 12/10/2026 · **Tipo:** ensaio (síntese do ano)
- **Situação em 2026:** Atual · é a síntese mais recente da visão dele sobre LLMs + agentes; resume o lote inteiro.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Os LLMs convergiram perto do teto do transformer (sem melhora relevante em programação geral desde o Opus 4.5); o salto sentido em 2025-2026 veio do harness agêntico (ferramentas, busca, testes em loop, cache, sessões longas), que permite modelos menos densos e é "competente o suficiente" para engenharia de software real, desde que um engenheiro pilote com testes.

## Quando a LLM deve consultar este cartão
- PM pergunta qual modelo escolher ou se deve esperar o próximo modelo.
- Explicar ao PM por que a IA às vezes erra e se corrige sozinha, ou por que gira sem avançar.
- Decidir nível de esforço de raciocínio por tarefa.
- Definir o papel do PM vs agente no projeto.

## Regras práticas
1. Escolha de modelo de fronteira é quase indiferente para programação geral; o que muda resultado é o nível de esforço: baixo para tradução/resumo, alto para varredura de vulnerabilidade, bug pesado ou otimização. [A]
2. Deixe o agente buscar documentação e testar em vez de "saber de cor": fetch traz o fato, o loop de teste pega a invenção antes de virar código. Dê acesso à documentação e uma suíte de testes. [A]
3. Sem documentação para buscar nem teste para validar, o loop gira no vazio: forneça um oráculo. [A]
4. Para classificação/roteamento/política use modelo de decisão ou classificador, não LLM de fronteira: "competência vem de encaixe, não de densidade". [A]
5. Padrões simples e compostáveis, não frameworks mirabolantes (guia da Anthropic). [A]
6. Não espere mágica para amador: sem saber o que pedir e validar, o agente devolve "slop". O PM decide o quê; o agente executa; testes validam. [A]
7. Ignore contagem de parâmetros e marketing de apocalipse; meça no seu trabalho. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Linha do tempo: GPT-2 (2019) útil; GPT-3 (2020) guerra de parâmetros; Chinchilla (2022) dados importam; GPT-4 (2023) parâmetros viram segredo; o1 (2024) pico do raciocínio; 2025 otimização (MoE, cache, contexto 1M); 2026 era agêntica (MCP, Claude Code, Codex) | fontes citadas | out/2026 | Sim como leitura |
| MoE separa capacidade (memória) de custo por token | DeepSeek-V3: 671B totais, 37B ativos | — | Sim |
| Prompt caching corta até 90% do custo de contexto repetido | Anthropic/OpenAI 2024 | — | Sim |
| METR: tamanho de tarefa que agentes completam dobrava a cada 7 meses | — | 2025 | Conferir tendência |
| Diferença entre 1º e 10º no Chatbot Arena caiu de 12% para 5% (AI Index) | convergência | 2025 | Sim |
| Não espera outra revolução de raciocínio nesta arquitetura; virá melhoria agêntica incremental | — | — | Opinião/aposta |
| "LLM sozinho é papagaio caro; com agente é competente o suficiente" | — | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| MCP (Model Context Protocol) | Padrão de ferramentas para agentes | Integrar ferramentas | — | Linux Foundation | Atual |
| Claude Code, Codex | Harnesses agênticos | Trabalho diário | — | — | Atual |
| MoE, prompt caching, speculative decoding, PagedAttention | Otimizações de serviço | — | — | — | Atual |
| Modelos de decisão (Jev etc.) | Classificação | Decisões repetidas | — | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser esperar "o próximo modelo" para começar, ele diria que o atual já basta com testes e processo. [A]
- Se uma tarefa é trivial (tradução), effort baixo; se é segurança, effort alto. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** harness + testes + engenheiro é o que entrega; base convergindo.
- **Concordo em parte:** "nenhuma melhora desde Opus 4.5" conflita parcialmente com os próprios benchmarks (eficiência, custo e vigilância melhoraram, ex. Opus 5.5); ele separa "inteligência de base" de "eficiência". [C]
- **Discordo / alternativa:** nada.

## Termos explicados para o PM
- **Harness:** o programa que dá ferramentas ao modelo.
- **Tool calling:** o modelo chamar funções (ler arquivo, rodar teste, buscar na web).
- **MoE:** modelo dividido em especialistas; só alguns trabalham por vez.
- **Effort / esforço de raciocínio:** quanto o modelo "pensa" antes de responder.
- **Slop:** resultado de baixa qualidade gerado em massa.

## Ligações
- Cartões 2026-09-23, 2026-09-28, 2026-10-10, 2026-10-11, 2026-08-18, 2026-09-17, 2026-09-22.
