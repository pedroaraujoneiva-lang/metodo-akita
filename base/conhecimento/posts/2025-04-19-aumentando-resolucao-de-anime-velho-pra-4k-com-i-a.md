# Aumentando Resolução de Anime velho pra 4K com I.A.

- **Fonte:** https://akitaonrails.com/2025/04/19/aumentando-resolucao-de-anime-velho-pra-4k-com-i-a/
- **Data:** 19/04/2025 · **Tipo:** tutorial
- **Situação em 2026:** Atual · Video2X/Real-ESRGAN ainda funcionam; o próprio post avisa que o Real-ESRGAN está descontinuado, então vale procurar modelos mais novos.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Upscale de anime de DVD para 4K com Video2X + Real-ESRGAN num Docker com CUDA; funciona, é lento (~13 fps numa 4090), e modelo maior não garante resultado melhor.

## Quando a LLM deve consultar este cartão
- Aumentar resolução de vídeo ou imagem com IA local.
- Fazer container Docker enxergar a GPU NVIDIA certa (máquina com iGPU + GPU dedicada).
- Balancear carga entre CPU e GPU num processamento em lote.

## Regras práticas
1. Não instale dependências de IA soltas no sistema: use containers. "Não faço mais nada desse tipo fora de containers." [A]
2. Se a imagem Docker usa Vulkan e a máquina tem iGPU AMD + NVIDIA, ela pode pegar a GPU errada; para NVIDIA, faça uma imagem baseada em CUDA. [A]
3. Passe UID/GID do host para o container (`--build-arg HOST_UID=$(id -u)`) para os arquivos gerados não ficarem com dono root. [A]
4. Exponha parâmetros como variáveis de ambiente com padrão (`MODEL`, `SCALE`, `DENOISE`, `NUM_PROC`) para ajustar sem rebuild. [A]
5. Para vídeo, prefira modelo com coerência entre quadros (realesr-animevideov3) a modelos de foto; o modelo de foto mais detalhado "treme". [A]
6. Não suba escala além do que o original comporta; às vezes 2x basta. Teste DENOISE menor (0,5) se a imagem ficar "lavada". [A]
7. Monitore CPU e GPU (btop): se os dois têm folga, rode mais processos em paralelo; se a CPU está em 100%, mais GPU não ajuda. [A]
8. Modelo maior não é automaticamente melhor: o 6B foi 4x mais lento e não ficou claramente melhor. Teste no seu material. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| DLSS não serve para isso | NVIDIA não expõe como API geral | 2025 | Sim, até onde sei [C] |
| Upscale "bom" é subjetivo | Original de DVD já era assistível | 2025 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Video2X 6.4 | Pipeline de upscale de vídeo | Lote de vídeos | — | Linux (Docker), Windows (GUI) | Atual |
| Real-ESRGAN | Modelos de upscale | Anime/imagens | — | GPU | Descontinuado, ainda útil [A] |
| NVIDIA Container Toolkit | GPU dentro do Docker | Sempre com NVIDIA | — | Linux | Atual |

## Receitas e comandos
```bash
git clone git@github.com:akitaonrails/Batch-Anime-Upscaler-Video2K-Docker-CUDA.git
cd Batch-Anime-Upscaler-Video2K-Docker-CUDA && mkdir input output
docker build --build-arg HOST_UID=$(id -u) --build-arg HOST_GID=$(id -g) -t anime-upscaler:latest .
docker run --gpus all --rm -v ./input:/input -v ./output:/output \
  -e HOST_UID=$(id -u) -e HOST_GID=$(id -g) -e DENOISE=0.5 -e NUM_PROC=2 anime-upscaler:latest
```

## Como o Akita decidiria (heurísticas)
- Se houver um modelo "maior e melhor", ele mediria custo x ganho no material real antes de adotar. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** containers, medir, não confiar em "maior é melhor".
- **Concordo em parte:** Real-ESRGAN ainda serve, mas há modelos mais novos; conferir antes de começar um projeto.

## Correções
| No original | Correto |
|---|---|
| "Video2K", "ErsGAN", "Real ERSGAN" | Video2X; ESRGAN; Real-ESRGAN |
| "4x transforma 1080p em 4K" | 1080p → 4K é 2x; 4x seria 8K (480p → ~1920p) |

## Termos explicados para o PM
- **Coerência temporal:** o vídeo não "pisca" entre quadros porque cada quadro foi melhorado de forma consistente com o anterior.
- **Denoise:** remoção de ruído; demais apaga detalhes.

## Ligações
- Gerando Videos a partir de uma Foto com I.A. · https://akitaonrails.com/2025/04/19/gerando-videos-de-ate-2-min-a-partir-de-uma-foto-com-i-a/
