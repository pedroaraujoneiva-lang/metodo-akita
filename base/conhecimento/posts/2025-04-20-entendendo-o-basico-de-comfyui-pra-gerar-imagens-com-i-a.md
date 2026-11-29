# Entendendo o Básico de ComfyUI pra gerar imagens com I.A.

- **Fonte:** https://akitaonrails.com/2025/04/20/entendendo-o-basico-de-comfyui-pra-gerar-imagens-com-i-a/
- **Data:** 20/04/2025 · **Tipo:** tutorial
- **Situação em 2026:** Superado (parcialmente) · o próprio post traz aviso de obsoleto: a configuração manual foi substituída pelo projeto `akitaonrails/aitrepreneur-docker`, com versões fixadas; os conceitos (checkpoint, LoRA, ControlNet, VAE, KSampler) continuam úteis.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Glossário prático de geração de imagem por difusão no ComfyUI (checkpoint, VAE, text encoder, ControlNet, LoRA, upscale, KSampler) e o fluxo real de pegar um workflow do Reddit, achar os modelos certos e ajustar até funcionar.

## Quando a LLM deve consultar este cartão
- Explicar ao PM como funciona geração de imagem por difusão.
- Montar ou depurar um workflow no ComfyUI.
- Escolher entre modelo base, LoRA e ControlNet para um objetivo (estilo, pose, personagem consistente).

## Regras práticas
1. Separe o que é IA do que é algoritmo clássico: mapa de profundidade e detecção de bordas (Canny) são algoritmos, usados como condição para a IA. [A]
2. Guarde cada tipo de modelo no subdiretório certo (checkpoints, loras, controlnet, vae, clip...); a extensão (`.safetensors`, `.pt`) não diz o tipo. Registre as URLs num arquivo de configuração. [A]
3. Use LoRA só com o modelo base para o qual foi treinada (SDXL com SDXL, Flux com Flux), como plugins de uma mesma "língua". [A]
4. Inclua no prompt a palavra-chave de ativação da LoRA/checkpoint; sem ela, a LoRA não faz efeito. [A]
5. Leia a documentação do modelo (página no Civitai) para configurar steps, CFG, sampler e scheduler; parâmetros dependem do modelo. [A]
6. Gere em baixa resolução (≤1024 px) e depois aplique um modelo de upscale; a U-Net não é boa em alta resolução. [A]
7. Para prompts longos e detalhados de uma imagem existente, use um modelo que descreve imagens (Florence-2) em vez de digitar. [A]
8. Espere variação: mesma configuração com seed diferente dá resultados bem diferentes; itere. [A]
9. Use nós de preview para ver etapas intermediárias; nó com borda vermelha indica erro (normalmente modelo ausente). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Modelos são "artefatos de compressão" num espaço vetorial (VSM) | Analogia com índice do Elasticsearch | 2025 | Boa intuição [C] |
| ComfyUI é a "faca suíça" de IA, muito mais difícil que FramePack | Faz tudo via nós | 2025 | Sim |
| Civitai exigir login para baixar atrapalha automação | Não dá para script sem expor cookie | 2025 | Conferir |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ComfyUI | Workflows de difusão | Controle fino | Uso casual | Linux/Win, GPU | Atual |
| Civitai | Comunidade de checkpoints e LoRAs | Achar modelos de estilo | — | Web | Atual |
| Florence-2 (Microsoft) | Descrever imagem em texto | Gerar prompt automático | — | Local | Atual |
| SDXL, Flux, Illustrious, Mistoon, Niji | Modelos base | Conforme estilo | — | GPU | Mudam rápido |
| aitrepreneur-docker | Substituto do setup manual dele | Rodar stacks prontas em Docker | — | Linux | Recomendado pelo próprio autor no aviso |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser "personagem sempre igual", ele indicaria treinar uma LoRA com uma dúzia de fotos boas sobre um modelo base. [A, também no cartão de NPCs]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a estrutura conceitual e o processo de tentativa e erro.
- **Concordo em parte:** ele mesmo admite que "chuta" partes do funcionamento; conferir detalhes técnicos (ex.: "Text Decoder" deveria ser text *encoder*).

## Correções
| No original | Correto |
|---|---|
| "Text Decoder" (CLIP) | Text encoder |
| "U-NET é chamada de Checkpoint" | Checkpoint é o arquivo com o modelo completo (U-Net + text encoder + VAE), não só a U-Net |
| "RealERSGAN" | Real-ESRGAN |

## Termos explicados para o PM
- **Checkpoint:** arquivo com o modelo completo de geração.
- **LoRA:** pequeno "adesivo" treinado que muda o estilo ou ensina um rosto, sem refazer o modelo.
- **ControlNet:** rede auxiliar que obriga a imagem a seguir uma pose, profundidade ou contorno.
- **VAE:** converte a representação interna (latente) em pixels.
- **KSampler:** o "motor" que remove o ruído passo a passo.
- **Seed:** número que fixa a aleatoriedade; mesma seed, mesmo resultado.

## Ligações
- Gerando Imagens com I.A. com Docker e CUDA · https://akitaonrails.com/2025/04/20/gerando-imagens-com-i-a-ate-estilo-ghibli-com-docker-e-cuda/
- Usando I.A. (ComfyUI) pra gerar NPCs · https://akitaonrails.com/2025/04/23/usando-i-a-comfyui-pra-gerar-npcs-em-desenvolvimento-de-games/
