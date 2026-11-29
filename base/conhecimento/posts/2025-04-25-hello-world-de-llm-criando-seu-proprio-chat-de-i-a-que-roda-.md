# Hello World de LLM: criando seu próprio chat de I.A. que roda local

- **Fonte:** https://akitaonrails.com/2025/04/25/hello-world-de-llm-criando-seu-proprio-chat-de-i-a-que-roda-local/
- **Data:** 25/04/2025 · **Tipo:** tutorial (projeto educacional Tiny Qwen CLI)
- **Situação em 2026:** Atemporal (conceito) / Datado (detalhes) · o modelo mental "agente = prompt de regras + parser + scripts que devolvem conteúdo ao contexto" é exatamente como agentes funcionam em 2026; detalhes de modelos e atenção têm erros (ver Correções).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Um chat de LLM é um gerador de texto num laço; um "agente" é só um programa que combina um prompt de regras com ferramentas: o modelo escreve um pseudo-comando, o programa executa e devolve o resultado ao histórico.

## Quando a LLM deve consultar este cartão
- Explicar ao PM o que é um agente de código, uma "tool", um MCP, um system prompt.
- Escrever regras de projeto (AGENTS.md / CLAUDE.md) e entender por que elas "somem" em sessões longas.
- Rodar um LLM localmente com Python (transformers, quantização).
- Decidir quanto contexto passar ao modelo.

## Regras práticas
1. Comece toda sessão com um prompt de regras (persona + regras + ferramentas disponíveis); quanto mais descritivo, melhor o resultado, em qualquer LLM. [A]
2. Em sessões longas, as regras do início ficam "longe" e o modelo começa a esquecê-las; reforce ou reinicie a sessão. [A] (Em 2026, arquivos de regras do projeto são reinjetados pelas ferramentas [C].)
3. Para dar acesso a arquivos ou à web, combine com o modelo um formato de pseudo-comando (`[LOAD_FILE path]`) e faça o programa interceptar, executar e anexar o resultado ao histórico. Isso é um agente. [A]
4. Para protótipo, um parser com regex serve; parser de verdade não se faz com regex. [A]
5. Passe bastante contexto, mas saiba que o modelo não dá atenção igual a tudo. [A]
6. Use temperatura baixa (0,1) para código. [A]
7. Prefira modelo especializado (ex.: "Coder") e do tamanho que cabe na sua VRAM; leia a página do modelo, cada um tem particularidades. [A]
8. Quantize (8 bits via `bitsandbytes`) se a resposta em 16 bits ficar lenta demais. [A]
9. Parâmetros a mais não significam respostas proporcionalmente melhores; qualidade dos dados de treino pesa mais. [A]
10. Experimente mais de um LLM para o mesmo problema (multi-LLM), como o Aider permite. [A]
11. Entenda as peças fundamentais em vez de só se impressionar com ferramentas: assim dá para montar alternativas para o seu caso. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "O segredo é prompt de regras e scripts de contexto" | Cursor/Copilot só têm mais regras testadas e mais scripts | Abr/2025 | Sim, é o núcleo dos agentes em 2026 [D] |
| Tokens pagos acabam rápido; ter alternativa open source local | Custo e privacidade | 2025 | Sim; ele segue testando locais em 2026 |
| Chats são lixo para treino; nada do que você escreve vai para o modelo | Modelo é somente leitura | 2025 | Em parte: o arquivo do modelo não muda na conversa, mas provedores podem guardar e usar conversas para treinar versões futuras, conforme a política [C] |
| Três pernas para respostas melhores: regras, contexto, multi-LLM | — | 2025 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Tiny Qwen CLI (dele) | Ensinar como chat/agente funciona | Estudo | Uso real | Linux, GPU | Educacional |
| Aider | Agente de código real, multi-LLM | Programar com LLM | — | Terminal | Ver cartão seguinte |
| `transformers`, `torch`, `bitsandbytes`, `xformers` | Carregar e rodar modelos | Local em Python | — | CUDA | Atual |
| Qwen 2.5 Coder | Modelo de código aberto | Local | — | GPU | Superado por Qwen3 e outros |
| CUDA / ROCm / Metal / Vulkan | Acesso à GPU | — | — | NVIDIA/AMD/Apple | Atual |

## Receitas e comandos
```python
from transformers import AutoTokenizer, AutoModelForCausalLM
tok = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-Coder-32B")
model = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-Coder-32B", device_map="auto").eval()
ids = tok(["#write a quick sort algorithm"], return_tensors="pt").to("cuda")
out = model.generate(ids.input_ids, max_new_tokens=512, do_sample=False)[0]
print(tok.decode(out[len(ids.input_ids[0]):], skip_special_tokens=True))
```
Laço do agente: gerar resposta → regex `\[([A-Z_]+)\s+([^\]]+)\]` → chamar o helper → anexar resultado ao histórico como mensagem → pedir para continuar.

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "o que é esse tal de agente/MCP?", ele explicaria como regras + ferramentas que injetam contexto, sem mágica. [A]
- Se o agente "esquecer" as regras, ele culparia o contexto longo e reforçaria as regras. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o modelo mental de agente; ênfase em regras e contexto.
- **Concordo em parte:** a explicação de "sliding window attention" está confusa; o ponto prático (contexto grande não é atenção perfeita em tudo, há degradação em contextos longos) é correto.
- **Discordo / alternativa:** "pode xingar, nada é guardado" vale para o modelo local dele, não para serviços na nuvem. Para dados do PM, cheque a política de retenção do provedor.

## Correções
| No original | Correto |
|---|---|
| "Qwen 2.5 Coder 70B" cabendo em 24 GB | Não existe 70B do Qwen2.5-Coder (o maior é 32B); a config dele usa 14B em 8 bits; 70B em 16 bits ocuparia ~140 GB |
| "GPT o4 tem 1.8 trilhões" | Estimativa não oficial atribuída ao GPT-4; não confirmada |
| SDPA é "uma forma de fazer sliding window" que busca a parte relevante | SDPA é a implementação padrão (e otimizada) da atenção por produto escalar; sliding window é atenção local por posição, não por relevância |
| Qwen 2.5 aguenta 1 milhão de tokens | Qwen2.5-Coder suporta até ~128k; há variantes "1M" de outros Qwen2.5 |
| "Rei − homem + mulher = rainha" (vem do treino de LLM) | Exemplo clássico do word2vec (2013), não de transformers |

## Termos explicados para o PM
- **System prompt:** instruções iniciais que definem o comportamento do modelo na sessão.
- **Tool / ferramenta:** função externa que o modelo pode "pedir" para executar (ler arquivo, buscar URL, rodar teste).
- **Agente:** programa que deixa o modelo usar ferramentas em laço até terminar a tarefa.
- **MCP:** protocolo padrão para plugar ferramentas em agentes.
- **Embedding:** o texto convertido em vetores no "idioma" do modelo.

## Ligações
- Seu Próprio Co-Pilot Gratuito Universal: Aider-Ollama-Qwen · https://akitaonrails.com/2025/04/25/seu-proprio-co-pilot-gratuito-universal-que-funciona-local-aider-ollama-qwen/
- [Akitando] #142 - Entendendo COMO ChatGPT Funciona · https://akitaonrails.com/2023/06/19/akitando-142-entendendo-como-chatgpt-funciona-rodando-sua-propria-ia/
