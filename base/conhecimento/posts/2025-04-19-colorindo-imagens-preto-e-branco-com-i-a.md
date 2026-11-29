# Colorindo Imagens Preto e Branco com I.A.

- **Fonte:** https://akitaonrails.com/2025/04/19/colorindo-imagens-preto-e-branco-com-i-a/
- **Data:** 19/04/2025 · **Tipo:** tutorial
- **Situação em 2026:** Atual · DDColor em Docker e transferência de cor de Reinhard continuam válidos; versões de CUDA/PyTorch do Dockerfile são de abril de 2025.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Colorizou fotos P&B com o DDColor rodando em Docker com CUDA (~1 s por imagem) e, com ajuda do ChatGPT, adicionou transferência global de cor de uma imagem de referência (Reinhard), entendendo o limite dela.

## Quando a LLM deve consultar este cartão
- Colorizar fotos antigas com ferramenta aberta.
- Ajustar a paleta de uma imagem com base em outra.
- Exemplo de como o Akita usava o ChatGPT em 2025: pedir explicação do código de terceiros, aceitar uma solução, testar e perguntar de novo quando o resultado não convence.

## Regras práticas
1. Antes de pagar serviço online, procure projeto aberto mantido no GitHub (listas "Awesome X"); descarte os abandonados há anos. [A]
2. Use Python só em `venv` e o resto em Docker; dependências Python soltas "zoam o sistema". [A]
3. Monte modelos e entradas como volumes somente leitura (`:ro`) e a saída como escrita. [A]
4. Para dependência que não é necessária na inferência (ex.: `dlib`), remova do requirements no build para simplificar. [A]
5. Quando o modelo não suporta um recurso (imagem de referência), resolva com pós-processamento clássico em vez de trocar de arquitetura: transferência de Reinhard no espaço Lab (média e desvio dos canais a/b). [A, via ChatGPT]
6. Entenda o limite da solução: transferência global muda o "clima" da imagem toda, não cor por objeto; para teste, use referência bem saturada. [A]
7. Ao usar o ChatGPT para entender ou alterar código, valide rodando; se o resultado não muda, pergunte por quê antes de concluir que funcionou. [D, do fluxo que ele mostra]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Serviços pagos (Palette) são caros e menos flexíveis | Não aceitam referência | 2025 | Conferir [C] |
| Pouco open source de colorização é mantido | Vários abandonados | 2025 | Provavelmente |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| DDColor | Colorização automática | Fotos P&B | Quando precisa de cor por objeto guiada | GPU NVIDIA (CUDA 11.8) | Atual |
| modelscope (lib Python) | Baixar pesos do modelo | Setup | — | Python venv | Atual |
| OpenCV (`cv2`) | Conversão Lab e transferência de cor | Pós-processamento | — | Python | Atual |
| Modelos com exemplo (Deep Exemplar, UniColor) | Colorização guiada por referência | Cor por objeto | — | — | Citados pelo ChatGPT, não testados |

## Receitas e comandos
```bash
python -m venv venv && venv/bin/pip3 install modelscope
venv/bin/python3 -c "from modelscope.hub.snapshot_download import snapshot_download; snapshot_download('damo/cv_ddcolor_image-colorization', cache_dir='./modelscope')"
# Dockerfile: FROM nvidia/cuda:11.8.0-cudnn8-runtime-ubuntu22.04 ; torch 2.2.0 cu118
docker run --rm --gpus all -v "$PWD/input":/workspace/input_images:ro \
  -v "$PWD/results":/workspace/results:rw -v "$PWD/modelscope":/app/modelscope:ro \
  ddcolor:latest python3 infer.py --model_path /app/modelscope/damo/cv_ddcolor_image-colorization/pytorch_model.pt \
  --input /workspace/input_images --output /workspace/results
```
Reinhard: converter para Lab, para cada canal a/b fazer `(x - média_alvo) * (desvio_ref/desvio_alvo) + média_ref`, manter o L original, voltar para BGR.

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um recurso que o modelo não tem, ele buscaria primeiro um pós-processamento simples antes de trocar de modelo. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** isolamento, volumes `:ro`, solução simples primeiro.
- **Concordo em parte:** o código do `predict.py` veio do ChatGPT e ele não mostra revisão detalhada; para projeto do PM, revisar e testar com várias imagens.

## Termos explicados para o PM
- **Espaço de cor Lab:** separa luminosidade (L) das cores (a, b); permite mexer na cor sem mexer no claro/escuro.
- **venv:** ambiente Python isolado do sistema.

## Ligações
- Gerando Imagens com I.A. com Docker e CUDA · https://akitaonrails.com/2025/04/20/gerando-imagens-com-i-a-ate-estilo-ghibli-com-docker-e-cuda/
