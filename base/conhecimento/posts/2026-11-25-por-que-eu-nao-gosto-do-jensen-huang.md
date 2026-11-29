# Por que eu não gosto do Jensen Huang

- **Fonte:** https://akitaonrails.com/2026/11/25/por-que-eu-nao-gosto-do-jensen-huang/
- **Data:** 25/11/2026 · **Tipo:** ensaio de opinião (negócios, política, open source)
- **Situação em 2026:** Pessoal/Atual · opinião sobre a Nvidia em nov/2026; a parte técnica útil (o que é aberto e o que é fechado na pilha Nvidia, lock-in do CUDA) é durável.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para ele, a Nvidia é "generosa com open source onde isso vende placas e fechada onde protege o monopólio": modelos abertos comoditizam o software e reforçam a venda de GPUs, o driver "aberto" é uma casca sobre firmware fechado (GSP) e o lock-in real está em CUDA, cuDNN, TensorRT e DLSS; somam-se investimentos circulares que inflam receita, segmentação artificial de placas, escassez da RTX 5090 e um paralelo com a Microsoft dos anos 90.

## Quando a LLM deve consultar este cartão
- O PM pergunta sobre dependência de fornecedor (lock-in) em IA/hardware.
- Escolher stack de inferência pensando em portabilidade entre GPUs (NVIDIA, AMD, Apple).
- Entender a situação dos drivers NVIDIA no Linux.
- Contexto para preços de GPU e memória em 2026.

## Regras práticas
1. Siga o dinheiro ao avaliar o "apoio ao open source" de um fornecedor: abrir a camada de cima pode servir para trancar a de baixo. [A]
2. Saiba o que é de fato aberto na NVIDIA: os módulos de kernel (`open-gpu-kernel-modules`, 2022) são casca sobre o firmware fechado do GSP; espaço de usuário (OpenGL/Vulkan), CUDA, cuDNN, TensorRT e DLSS seguem proprietários. [A]
3. Dependência de CUDA/TensorRT é o maior lock-in da computação; ao projetar algo de IA, prefira camadas que rodem também em outros hardwares quando portabilidade importar. [D]
4. Desconfie de crescimento sustentado por financiamento do próprio cliente (investimentos circulares): a margem alavancada é o que quebra primeiro. [A]
5. Separe admiração técnica de narrativa de "santo": ele admira a engenharia do CUDA, mas não compra o mito. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Investimentos circulares são o que mais o incomoda | Nvidia investe/avaliza clientes que compram GPUs; >US$ 100 bi em participações e compromissos | nov/2026 | Opinião fundamentada em números que ele cita |
| Nvidia ama open source por interesse | Modelos abertos = todos compram GPU | nov/2026 | Sim |
| Compra da Hugging Face (US$ 12,93 bi, set/2026) é captura da praça pública da IA aberta | Controle de distribuição, caminho padrão em CUDA/TensorRT | nov/2026 | Opinião; sob análise antitruste |
| Travas artificiais em 3090/4090 empurram para workstations | gpu-unlock dobra Tensor Cores FP16/BF16; P2P destravado | nov/2026 | Sim |
| CUDA e NVLink são o novo Win32 | Paralelo com o caso EUA × Microsoft | nov/2026 | Opinião |
| Disclaimer: é acionista da Nvidia | Relata mesmo contra o próprio bolso | nov/2026 | — |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| CUDA, cuDNN, TensorRT(-LLM) | Plataforma e bibliotecas proprietárias de GPU NVIDIA | Desempenho máximo em NVIDIA | Quando portabilidade é requisito [D] | NVIDIA | Atual |
| `open-gpu-kernel-modules` + firmware GSP | Driver de kernel "aberto" | Facilita empacotar no Linux | — | Linux | Atual |
| Nouveau | Driver aberto feito por engenharia reversa | — | Placas modernas (reclocking travado) | Linux | Limitado |
| gpu-unlock / gpu-unlock-ada | Destrava Tensor Cores em 3090/4090 | Experimentos | Produção | Linux | Hack comunitário |
| Hugging Face | Hub de modelos e datasets | — | — | — | Em aquisição pela Nvidia (anunciada set/2026) |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar se a Nvidia é "pró-open source", ele diria: no software que vende placa, sim; no que protege o monopólio, não. [A]
- Se a escolha de stack amarrar o produto a um único fornecedor de hardware, ele apontaria o risco. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a análise técnica do que é aberto e fechado na pilha Nvidia e o argumento de lock-in são corretos e conhecidos.
- **Concordo em parte:** a crítica aos investimentos circulares é plausível, mas depende de interpretação contábil; ele mesmo reconhece que é legal sob GAAP.
- **Discordo / alternativa:** as partes sobre vida pessoal e política são opinião e notícias de nov/2026 (posteriores ao meu conhecimento); não servem de base para decisões técnicas do PM. [C]

## Termos explicados para o PM
- **Lock-in:** ficar preso a um fornecedor porque trocar custa caro.
- **CUDA:** plataforma da NVIDIA para programar a GPU; quase toda IA é feita em cima dela.
- **Firmware fechado:** programa dentro do hardware cujo código ninguém de fora pode ver.
- **Investimento circular:** a empresa financia o cliente que depois compra dela, inflando a receita.
- **Neocloud:** empresa que aluga GPUs na nuvem.

## Ligações
- LLM Benchmark v4: o veredito de open source (hipótese do hardware caro) — https://akitaonrails.com/2026/10/22/llm-benchmark-v4-o-veredito-de-open-source-ate-out-2026/
- Melhores LLMs open source pra hardware caseiro (gpu-unlock) — https://akitaonrails.com/2026/10/27/llm-benchmark-melhores-llms-open-source-hardware-caseiro/
