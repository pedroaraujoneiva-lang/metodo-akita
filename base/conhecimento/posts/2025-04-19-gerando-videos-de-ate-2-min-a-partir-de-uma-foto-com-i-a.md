# Gerando Videos de até 2 min a partir de uma Foto com I.A.

- **Fonte:** https://akitaonrails.com/2025/04/19/gerando-videos-de-ate-2-min-a-partir-de-uma-foto-com-i-a/
- **Data:** 19/04/2025 · **Tipo:** tutorial
- **Situação em 2026:** Datado · a técnica (empacotar ferramenta de IA em Docker com CUDA) continua; o FramePack/HunyuanVideo já tem sucessores, conferir.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Ele empacotou o FramePack (HunyuanVideo) num Dockerfile com CUDA para animar fotos e desenhos localmente; funciona bem para clipes curtos, e rodar local permite experimentar sem limite de assinatura.

## Quando a LLM deve consultar este cartão
- O PM quer gerar vídeo a partir de imagem com ferramenta aberta.
- Empacotar qualquer ferramenta de IA com GPU em Docker.
- Decidir entre rodar IA local ou alugar GPU (RunPod).

## Regras práticas
1. Rode ferramentas de IA em container Docker com `--gpus all`, mapeando para fora as pastas de saída e de download de modelos, para não baixar dezenas de GB de novo a cada reinício. [A]
2. Comece com vídeos de 5 a 10 segundos; 30 s levou ~1 h numa RTX 4090, 2 min leva horas. [A]
3. Desligue otimizações que trocam qualidade por velocidade (TeaCache) se aparecerem defeitos (mãos com dedos a mais). [A]
4. Com pouca VRAM, ajuste a memória reservada da GPU (mais lento). Sem GPU boa, alugue na RunPod. [A]
5. Use geração de vídeo por IA como protótipo rápido antes de investir numa animação séria (Blender). [A]
6. Combine ferramentas: gere o vídeo e depois faça upscale (Video2X) para mais definição. [A]
7. Espere limites: movimento curto e suave a partir de uma única foto; movimentos bruscos falham. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Rodar local é melhor que serviço na nuvem para experimentar | Sem assinatura nem limite | 2025 | Sim, se tiver GPU [D] |
| Aitrepreneur é o melhor canal de tutoriais de IA open source | — | 2025 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| FramePack + HunyuanVideo | Imagem para vídeo | Clipes curtos | Vídeos longos com pressa | Linux/Windows, GPU NVIDIA 24 GB ideal | Conferir sucessores [C] |
| Docker + NVIDIA Container Toolkit | Isolar dependências de IA | Sempre | — | Linux (Manjaro dele) | Atual |
| RunPod | Alugar GPU | Sem GPU local | — | Nuvem | Atual |
| btop | Monitorar CPU/GPU | Ver gargalo | — | Linux | Atual |

## Receitas e comandos
```bash
git clone https://github.com/akitaonrails/FramePack-Docker-CUDA.git
cd FramePack-Docker-CUDA && mkdir outputs hf_download
docker build -t framepack-torch26-cu124:latest .
docker run -it --rm --gpus all -p 7860:7860 \
  -v ./outputs:/app/outputs -v ./hf_download:/app/hf_download \
  framepack-torch26-cu124:latest
# abrir http://localhost:7860 ; primeira execução baixa >30 GB de modelos
```
(PyTorch 2.6 / CUDA 12.4 em abril de 2025.)

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para "testar uma IA nova do GitHub", ele faria um Dockerfile com CUDA em vez de instalar no sistema. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** containerizar, cachear modelos fora do container, testar curto primeiro.
- **Concordo em parte:** "local é sempre melhor"; para uso esporádico, alugar GPU sai mais barato que comprar uma 4090.

## Termos explicados para o PM
- **VRAM:** memória da placa de vídeo; limita o tamanho do modelo que cabe.
- **Upscale:** aumentar a resolução de imagem ou vídeo.

## Ligações
- Aumentando Resolução de Anime velho pra 4K com I.A. · https://akitaonrails.com/2025/04/19/aumentando-resolucao-de-anime-velho-pra-4k-com-i-a/
