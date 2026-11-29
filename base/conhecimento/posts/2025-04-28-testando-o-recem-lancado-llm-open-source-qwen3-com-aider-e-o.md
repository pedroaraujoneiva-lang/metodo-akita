# Testando o Recém Lançado LLM Open Source - Qwen3 (com Aider e Ollama)

- **Fonte:** https://akitaonrails.com/2025/04/28/testando-o-recem-lancado-llm-open-source-qwen3-com-aider-e-ollama/
- **Data:** 28/04/2025 · **Tipo:** benchmark (primeiras impressões)
- **Situação em 2026:** Superado · Qwen3 14B foi superado por modelos abertos de 2025-2026; o método de teste e a lição sobre contexto continuam.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
No mesmo teste real, o Qwen3 14B local foi muito mais rápido e competente que o Qwen2.5 (refatorou de primeira sem quebrar), perto do o4-mini/Sonnet 3.7; o Gemini 2.5 Pro ainda levou vantagem, e testes falharam mais por falta de contexto que ele não deu.

## Quando a LLM deve consultar este cartão
- Avaliar um modelo recém-lançado.
- Entender por que dar contexto incompleto gera testes ruins.
- Saber quando reiniciar uma sessão de chat/agente.

## Regras práticas
1. Não acredite em gráficos de benchmark de lançamento; teste você mesmo (via OpenRouter é um comando). [A]
2. Escolha tamanho de modelo que caiba na VRAM e ainda sobre espaço para o contexto. [A]
3. Ao pedir testes, dê ao modelo o contexto completo do que é usado (ex.: arquivos de helpers); sem isso ele não sabe o que esperar e erra. "Metade da culpa é minha." [A]
4. Quando a conversa empaca, não insista: comece uma sessão nova, porque contexto em excesso piora as respostas. [A]
5. Contexto de 1 milhão de tokens não permite jogar um projeto inteiro e esperar bom resultado. [A]
6. Para usar modelo novo antes do pacote da distro, compile a ferramenta (Ollama) do código-fonte. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Qwen3 foi um salto grande no open source | Velocidade, raciocínio, refatoração correta | Abr/2025 | Histórico |
| Gemini 2.5 Pro ainda melhor, por margem menor | Menos explicação, menos erro | Abr/2025 | Superado |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Qwen3 14B (contexto 40k) / 235B-A22B via OpenRouter | Modelo aberto de código | Local em 24 GB | — | Ollama | Superado |
| Ollama compilado do master | Suporte a modelo novo | Lançamentos | — | Linux, cmake, Go | — |
| Aider | Agente | — | — | — | Ver cartões anteriores |

## Receitas e comandos
```bash
git clone https://github.com/ollama/ollama.git && cd ollama && cmake -B build && cmake --build build
OLLAMA_FLASH_ATTENTION=1 go run . serve
ollama pull qwen3:14b && ollama show qwen3:14b
# ~/.aider.model.settings.yml: - name: ollama_chat/qwen3:14b  extra_params: {num_ctx: 40960}
aider --watch-files --model ollama_chat/qwen3:14b --verbose
```

## Como o Akita decidiria (heurísticas)
- Se um modelo novo for lançado com fanfarra, ele rodaria o mesmo teste padrão dele (refatorar 2 métodos + teste unitário) e compararia PRs. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** testar com tarefa fixa e comparar; reconhecer culpa do contexto.
- **Concordo em parte:** "235B resumido em 22B" é impreciso: A22B significa 22B parâmetros ativos por token numa arquitetura de mistura de especialistas (MoE) [C].

## Termos explicados para o PM
- **MoE (mistura de especialistas):** modelo grande em que só uma parte é usada a cada palavra, ficando mais rápido.
- **Reasoning/thinking:** o modelo escreve um raciocínio antes de responder.

## Ligações
- Testando LLMs com Aider na RunPod · https://akitaonrails.com/2025/04/27/testando-llms-com-aider-na-runpod-qual-usar-pra-codigo/
- Dissecando um Modelfile de Ollama · https://akitaonrails.com/2025/04/29/dissecando-um-modelfile-de-ollama-ajustando-qwen3-pra-codigo/
