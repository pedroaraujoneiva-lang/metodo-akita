# Ensinando Zig mais recente pra sua LLM - Treinando LoRas (quase)

- **Fonte:** https://akitaonrails.com/2025/05/03/ensinando-zig-mais-recente-pra-sua-llm-treinando-loras-quase/
- **Data:** 03/05/2025 · **Tipo:** tutorial / experimento
- **Situação em 2026:** Atual (conceitos) · RAG x LoRA x contexto, custo de tokens e a lição "alinhamento faz o modelo afirmar que sabe sem saber" continuam válidos; o experimento em si foi um "semi-sucesso".
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para ensinar ao modelo o que não estava no treino (Zig 0.14), ele treinou uma LoRA no Qwen3-8B com documentação, exemplos e prompts repetidos; o modelo passou a *dizer* que sabe Zig 0.14, mas continuou errando código, o que mostra como alinhamento força respostas convincentes.

## Quando a LLM deve consultar este cartão
- O PM quer que a IA "saiba" a documentação interna, uma versão nova ou uma linguagem/sistema proprietário.
- Escolher entre colar documentação no contexto, RAG ou ajuste fino (LoRA).
- Explicar ao PM o corte de conhecimento (cutoff) dos modelos e por que "pesquisar na internet" não muda o modelo.
- Servir um modelo com LoRA (vLLM).

## Regras práticas
1. Saiba o corte de conhecimento do modelo: versões recentes de linguagens e bibliotecas não estão no treino (em 2025 os grandes modelos conheciam Zig 0.10-0.11). [A]
2. Busca na web e RAG só colocam informação no contexto daquela sessão; não mudam o modelo. [A]
3. Use RAG para base grande que cresce, da qual cada sessão precisa de um pedaço (ex.: tickets de suporte). Banco vetorial pode ser Postgres com full-text, Elastic ou Solr. [A]
4. Não jogue a documentação inteira no contexto a cada pedido (ex.: ~50 mil tokens para mexer em 50 linhas): caro, confunde o modelo e estoura janelas pequenas. [A]
5. Faça a conta tamanho do contexto x tamanho da tarefa; todo token desperdiçado é dinheiro. Cache de prompt ajuda mas não garante. [A]
6. Para conhecimento estável e grande (manual, linguagem), considere LoRA; mas material de treino de qualidade e hiperparâmetros são uma "arte" de muita tentativa e erro. [A]
7. Conhecimento antigo do modelo pesa mais que o novo; é preciso alinhamento com pares pergunta/resposta (e oversampling) para puxar as respostas. [A]
8. Cuidado com hiperparâmetros: épocas demais = overfitting (decorar); taxa de aprendizado alta = esquecer o que sabia ("catastrophic forgetting"). [A]
9. LoRA é específica do modelo base exato; não serve para outra versão ou tamanho. [A]
10. Teste se o modelo realmente sabe, compilando o código que ele gera; ele pode responder com convicção sem saber. "Não confie em LLMs." [A]
11. Ollama tem suporte limitado a LoRA; para servir modelo + LoRA ou multiusuário em produção, use vLLM. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Basta fazer um RAG" é solução enlatada | Modelo prioriza o treino; você teria de saber o que buscar | Mai/2025 | Em parte: ferramentas de 2026 buscam documentação sob demanda (ex.: via ferramentas/MCP) com bom resultado [C] |
| LLMs têm "milhões de respostas pré-programadas" via alinhamento | Ele forçou "sei Zig 0.14" | 2025 | Exagero retórico; o ponto (alinhamento molda respostas) é correto [C] |
| Dados de treino são antigos porque limpar petabytes é caro | 900 KB já deram trabalho | 2025 | Plausível |
| Modelos abertos importam porque permitem retreinar/remover alinhamento | — | 2025 | Sim |
| Aprender uma linguagem em nível sênior exige muito mais que documentação | Código da stdlib, issues, StackOverflow, ecossistema C | Atemporal | Sim, vale para pessoas também |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| LoRA (Unsloth, TRL `SFTTrainer`, Hugging Face `datasets`) | Ajuste fino barato | Conhecimento estável específico | Sem material de qualidade | GPU 24 GB+ | Atual |
| vLLM | Servir modelos e LoRAs com API compatível OpenAI | Produção, multiusuário | — | Linux, GPU | Atual |
| Ollama | Servir local | Uso pessoal | LoRA, produção | — | Atual |
| html2text | Converter docs HTML em Markdown | Preparar dados | — | Python | Atual |
| OpenRouter (chat multimodelo) | Perguntar a vários modelos | Comparar | — | Web | Atual |
| mise | Gerenciar versões (Zig 0.14) | — | — | Linux | Atual |

## Receitas e comandos
```bash
wget https://ziglang.org/download/0.14.0/release-notes.html -O notes.html && html2text notes.html > raw_data/notes.md
python train_lora.py   # SFTConfig: epochs 5, lr 2e-4, batch 2, grad_accum 4, adamw_8bit, max_seq_length 2048
pip install "vllm[all]"
vllm serve Qwen/Qwen3-8B --enable-lora --lora-modules ziglora=./qwen3-zig-lora --max_model_len 8192
curl localhost:8000/v1/models | jq .
OPENAI_API_BASE=http://localhost:8000/v1 aider --model hosted_vllm/ziglora --reasoning-effort none
```
Repositório: https://github.com/akitaonrails/qwen3-zig-lora-training

## Como o Akita decidiria (heurísticas)
- Se o PM quiser "a IA conhecendo nosso sistema interno", ele avaliaria tamanho e estabilidade do material: muda todo dia → RAG; estável e grande → LoRA (com custo de preparo); pequeno → só contexto. [D]
- Se o modelo afirmar que conhece algo novo, ele testaria compilando/rodando. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** explicação de cutoff, custo de contexto, riscos de overfitting e esquecimento, "não confie, teste".
- **Concordo em parte:** em 2026, para programação, a solução prática mais comum é o agente consultar a documentação/código da biblioteca sob demanda (ferramentas de busca, arquivos locais, `llms.txt`) e rodar o compilador em laço; LoRA própria raramente compensa para um PM.
- **Discordo / alternativa:** para um projeto do PM, prefira linguagem/versão bem conhecida pelos modelos a treinar LoRA.

## Correções
| No original | Correto |
|---|---|
| LoRA final de "3 a 4 GB" para um modelo 8B | LoRAs costumam ter dezenas a centenas de MB; vários GB sugere rank alto ou que salvou o modelo inteiro [C] |
| "Qwen3-8B tem janela de 8K" | Qwen3-8B suporta 32k nativo (até ~128k com YaRN); ele limitou a 8k por VRAM |
| "Banco vetorial = full-text do Postgres" | Full-text clássico (tsvector/BM25) não é busca por embeddings; ambos indexam texto, mas são técnicas diferentes (pgvector faz a vetorial) |

## Termos explicados para o PM
- **Cutoff (corte de conhecimento):** data até onde o modelo viu dados no treino.
- **Fine-tuning / LoRA:** treino extra, pequeno, por cima de um modelo pronto.
- **Época (epoch):** uma passada completa pelos dados de treino.
- **Overfitting:** o modelo decora os exemplos em vez de aprender o padrão.
- **Oversampling:** repetir exemplos importantes para pesarem mais.

## Ligações
- Quando LLMs não Funcionam pra Programar? · https://akitaonrails.com/2025/05/01/quando-llms-nao-funcionam-pra-programar-um-caso-de-uso-mais-real/
- Última Tentativa de Treinar uma LLM com LoRa · https://akitaonrails.com/2025/05/03/ultimo-tentativa-de-treinar-uma-llm-com-lora-tiro-de-canhao-mas-errando-a-mosca/
