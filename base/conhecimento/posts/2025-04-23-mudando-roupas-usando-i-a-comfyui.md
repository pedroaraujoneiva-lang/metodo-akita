# Mudando roupas usando I.A. (ComfyUI)

- **Fonte:** https://akitaonrails.com/2025/04/23/mudando-roupas-usando-i-a-comfyui/
- **Data:** 23/04/2025 · **Tipo:** tutorial
- **Situação em 2026:** Superado · o post traz aviso de obsoleto; hoje ele usa `akitaonrails/aitrepreneur-docker`. A ideia de compor várias etapas (máscara, pose, IDM-VTON, IPAdapter) continua válida.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Workflow aberto que troca a roupa de uma foto com IDM-VTON e depois usa IPAdapter e máscara para manter rosto e pose; serve para protótipo (ver uma roupa parecida na modelo), não para resultado final, e exige mais de 20 GB de VRAM.

## Quando a LLM deve consultar este cartão
- O PM quer "provador virtual" ou troca de roupa em fotos.
- Lidar com extensão de terceiros quebrada por versões novas de dependências.

## Regras práticas
1. Funciona melhor trocando por roupa semelhante (paletó por paletó); quanto mais claro o objetivo, melhor. [A]
2. Combine etapas: extrair máscara e pose, aplicar a roupa, regenerar com um checkpoint melhor e recolocar o rosto original com máscara borrada (Gaussian blur) e IPAdapter. [A]
3. Se uma extensão quebra com versões novas de bibliotecas (diffusers, transformers, huggingface_hub), faça um fork com as correções em vez de rebaixar todo o ambiente. [A]
4. Prefira versão estável (tag) do app principal, às vezes uma ou duas atrás do master, para não quebrar extensões. [A]
5. Use como protótipo para discutir com cliente antes de gastar com estúdio; não como peça final. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| IA cria opções para o artista, não o substitui | Prototipação rápida | 2025 | Sim |
| Dependências Python do ComfyUI são um pesadelo | Extensões em ritmos diferentes | 2025 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| IDM-VTON | Troca de roupa virtual | Protótipo | GPU < 24 GB | Local ou Hugging Face online | Conferir |
| IPAdapter | Manter identidade/coerência entre imagens | Rosto/roupa consistente | — | GPU | Atual |
| JuggernautXL | Checkpoint SDXL | Regenerar com qualidade | — | GPU | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser provador virtual em produção, ele avisaria do peso (30 GB de modelos, >20 GB de VRAM) e dos glitches. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** uso como protótipo, fork de extensão quebrada.
- **Concordo em parte:** bugs não resolvidos (VRAM presa, popup) mostram que o setup era frágil; seguir o aviso de usar o projeto novo.

## Termos explicados para o PM
- **Máscara:** imagem preto e branco que diz onde a edição deve acontecer.
- **Fork:** cópia de um projeto para corrigir por conta própria.

## Ligações
- Usando I.A. (ComfyUI) pra gerar NPCs · https://akitaonrails.com/2025/04/23/usando-i-a-comfyui-pra-gerar-npcs-em-desenvolvimento-de-games/
