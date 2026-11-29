# [Akitando] #142 - Entendendo COMO ChatGPT Funciona - Rodando sua Própria IA

- **Fonte:** https://akitaonrails.com/2023/06/19/akitando-142-entendendo-como-chatgpt-funciona-rodando-sua-propria-ia/ · vídeo https://www.youtube.com/watch?v=O68y0yRZL1Y
- **Data:** 19/06/2023 · **Tipo:** transcrição Akitando #142 (aula + demonstração)
- **Situação em 2026:** Histórico (com núcleo atemporal) · a explicação de "o que é um LLM" (próximo token, pesos, temperatura, quantização) segue válida; as conclusões de capacidade (contexto de 2048 tokens, "nunca fará projeto inteiro", ferramentas citadas) envelheceram e foram revistas pelo próprio Akita em 2025-2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Um LLM é um gerador do próximo token guiado por pesos aprendidos em força bruta; parece inteligente mas não raciocina, e por isso é ótimo auxiliar para quem sabe programar e perigoso para quem não sabe revisar.

## Quando a LLM deve consultar este cartão
- Explicar ao PM, do zero, o que é um LLM, parâmetro, token, contexto, temperatura, quantização e "alucinação".
- Decidir entre rodar modelo local (privacidade) ou usar API.
- Calibrar expectativas do PM sobre o que a IA faz sozinha.
- Comparar a visão de 2023 do Akita com a de 2026.

## Regras práticas
1. Trate a saída de um LLM como continuação provável do texto, não como resposta verificada; revise sempre. Nunca aceite código sugerido sem ler com calma. [A]
2. Escreva prompts concisos e estruturados, não um "textão aleatório"; quanto melhor o prompt, melhor a previsão. [A]
3. Para respostas mais previsíveis (código, extração), use temperatura baixa; temperatura alta aumenta variedade e também respostas sem sentido. [A conceito · D aplicação]
4. Não confie em LLM para assuntos raros ou novos (pouco material de treino): ela mistura informações parecidas e erra com convicção (ex.: biografia dele). [A]
5. Não confie em LLM para citar fontes exatas; links vêm de um segundo processo de busca, não do modelo. [A]
6. Se privacidade importa, rode modelo aberto localmente; nada sai da máquina. [A]
7. Antes de planejar um serviço com LLM próprio, faça a conta de capacidade: uma GPU de consumo atende uma requisição por vez (~0,2 req/s no teste dele). [A]
8. Número de parâmetros não é medida direta de qualidade; modelos menores e bem treinados/quantizados chegam perto dos maiores. [A]
9. Use IA para tarefas braçais e repetitivas (testes unitários simples, trechos que estariam no StackOverflow). [A]
10. Evite cursos de "engenharia de prompt" e de "integrar com a API da OpenAI"; estude o material de base (3Blue1Brown, MIT) e a documentação. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| LLM não é inteligente, é "auto-corretor glorificado" | Só probabilidades, sem raciocínio | 2023 | Em parte: a mecânica é essa; em 2025 ele mantém a tese ("não pensa"), mas reconhece utilidade enorme com agentes [D] |
| Não gosta do termo "alucinação" | O modelo nunca é "sóbrio"; tudo é probabilidade | 2023 | Sim, como modelo mental |
| IA não chegará a projeto inteiro; contexto de 2048 tokens | Memória curta, custo alto, perde coerência | 2023 | Não: em 2026 contextos de centenas de milhares de tokens e agentes fazem apps inteiros, como ele mostra (TV Clipboard, FrankMD) [D] |
| Não-programador nunca fará projeto complexo inteiro | Não sabe avaliar | 2023 | Ele mantém em 2026 em outra forma: vibe coding sem saber programar gera lixo [D] |
| Transformers seguem curva em S; retornos decrescentes | Mais parâmetros não dá ganho proporcional | 2023 | Ele repete em 2025 ("LLMs vão evoluir pra sempre?") |
| AGI não está no horizonte | — | 2023 | Ele repete em 2025 |
| Copilot "vale cada centavo" | Ganho de produtividade | 2023 | Sim, depois troca por agentes |
| Ação da NVIDIA estava supervalorizada | Hype | 2023 | Errou no curto/médio prazo [C] |
| Ideal é IA local e offline | Privacidade | 2023 | Ele segue testando modelos locais em 2025-2026 |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| text-generation-webui (oobabooga) | Interface web para LLM local | Testes locais | Produção | Linux com GPU NVIDIA | Ainda existe; Ollama/LM Studio viraram o padrão para leigos [C] |
| Vicuna 30B (GPTQ) / LLaMA 1 | Modelo aberto | — | — | GPU 24 GB | Obsoleto; substituído por Qwen, Llama 3+, GLM etc. [C] |
| FastChat | Rodar LLM na linha de comando | — | — | Linux | Pouco usado [C] |
| `nvidia-smi` | Monitorar GPU | Sempre que usar GPU NVIDIA | — | Linux/Windows | Atual |
| Hugging Face | Repositório de modelos | Baixar modelos abertos | — | Web | Atual |
| LangChain | Framework para apps com LLM | Prototipar integrações | Quando uma chamada simples basta [C] | Python/JS | Existe, perdeu prestígio [C] |
| GitHub Copilot / ChatGPT | Autocompletar e gerar código | Tarefas braçais | Sem revisar | VS Code, NeoVim | Substituídos por agentes no fluxo dele em 2026 |
| Stable Diffusion | Gerar/melhorar imagens | Local, aberto | — | GPU | Atual (ver cartões de ComfyUI) |
| QEMU com passthrough de GPU | Rodar IA numa VM Linux com GPU real | Setup dele | — | Linux | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "a IA faz o sistema todo sozinha?", ele diria que não sem alguém que saiba avaliar; a IA acelera quem já sabe. [A]
- Se o PM quiser um "ChatGPT próprio" num SaaS, ele faria a conta de GPU por requisição antes de prometer. [A]
- Se o PM quiser privacidade total, ele proporia modelo local. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a explicação mecânica (próximo token, pesos, temperatura, quantização) e a desconfiança de números de marketing.
- **Concordo em parte:** "não raciocina". Modelos de 2025-2026 com raciocínio em cadeia e uso de ferramentas (rodar testes, compilar) corrigem os próprios erros num laço; o efeito prático é muito maior do que ele previa, mesmo que a mecânica de base seja a mesma.
- **Discordo / alternativa:** os limites práticos (2048 tokens, "impossível fazer projeto inteiro") caíram. O próprio Akita, em 2026, faz apps completos com agentes. Use este cartão para conceitos, não para limites.

## Correções
| No original | Correto |
|---|---|
| GPT-4 tem "100 a 170 trilhões de parâmetros" | Boato nunca confirmado pela OpenAI; estimativas públicas falam em ~1,8 trilhão (mistura de especialistas) [C] |
| GPT-3 e GPT-4 limitados a 2048 tokens | GPT-3 (2020) tinha 2048; GPT-3.5 tinha 4k; GPT-4 (2023) tinha 8k e 32k |
| RTX 3090 com "GDDR5" | GDDR6X |
| "Erro quadrado mediano" (MSE) | Erro quadrático *médio* (mean) |
| "Sem convolução" como ganho central | O ganho central foi eliminar a recorrência (permitindo paralelizar) |
| Ada da Microsoft com 350 milhões | "Ada" era um modelo da OpenAI (família GPT-3), não da Microsoft |

## Termos explicados para o PM
- **Token:** pedaço de texto (palavra ou parte dela) que o modelo processa.
- **Parâmetros (pesos):** os números aprendidos no treino; o "conhecimento" comprimido do modelo.
- **Janela de contexto:** quanto texto o modelo consegue considerar de uma vez; é a "memória de curto prazo".
- **Temperatura:** quanto de aleatoriedade na escolha da próxima palavra.
- **Quantização:** guardar os pesos com menos precisão (como um MP3 do modelo) para caber em máquina menor.
- **Transformer / auto-atenção:** arquitetura que olha todas as palavras anteriores de uma vez e pode ser treinada em paralelo.
- **Alucinação:** resposta inventada; para o Akita, tudo é "inventado" por probabilidade, só que às vezes acerta.

## Ligações
- [Akitando #135] ChatGPT Consegue te Substituir? · https://akitaonrails.com/2023/01/05/akitando-135-chatgpt-consegue-te-substituir-entendendo-jobs-assincronos/
- [Akitando #140] Algoritmo do Twitter (similaridade de cosseno) · https://akitaonrails.com/2023/04/11/akitando-140-desbloqueando-o-algoritmo-do-twitter-introducao-a-grafos/
- Hello World de LLM (2025) · https://akitaonrails.com/2025/04/25/hello-world-de-llm-criando-seu-proprio-chat-de-i-a-que-roda-local/
- RANT - LLMs vão evoluir pra sempre? (2025) · https://akitaonrails.com/2025/05/01/rant-llms-vao-evoluir-pra-sempre-desmistificando-llms-na-programacao/
