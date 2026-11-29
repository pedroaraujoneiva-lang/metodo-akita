# Usando I.A (ComfyUI) pra gerar NPCs em desenvolvimento de games

- **Fonte:** https://akitaonrails.com/2025/04/23/usando-i-a-comfyui-pra-gerar-npcs-em-desenvolvimento-de-games/
- **Data:** 23/04/2025 · **Tipo:** tutorial
- **Situação em 2026:** Datado · usa o setup Docker que ele depois substituiu; a ideia de automatizar personagens secundários com workflow continua.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Com o workflow (pago) de Mickmumpitz no ComfyUI, uma RTX 4090 gera em ~30 min um "character sheet" coerente (poses, ângulos, expressões, iluminações); IA vale para os muitos personagens secundários, deixando o esforço manual para os principais.

## Quando a LLM deve consultar este cartão
- O PM quer gerar muitos assets coerentes (personagens, variações) para um jogo ou produto.
- Consertar workflows de terceiros que chegam quebrados.
- Explicar baking de luz, upscale e LoRA.

## Regras práticas
1. Use IA para volume de baixo destaque (NPCs, fundo) e trabalho manual para o que é central. [A]
2. Workflow de terceiros quase sempre precisa de ajuste: recriar nós quebrados ("Fix Recreate"), reconectar nós "Anything Everywhere", reapontar nomes de modelos para os arquivos que você tem. [A]
3. Erros do ComfyUI são stack traces Python pouco úteis; procure o nó vermelho e normalmente é modelo ausente ou errado. [A]
4. Leia a documentação original do modelo para os parâmetros do sampler. "Sempre leia a documentação original!!" [A]
5. Para rosto ou estilo fixo, treine uma LoRA com cerca de uma dúzia de fotos limpas e bem iluminadas, cada uma com descrição. [A]
6. Saiba que upscale e "face detailer" redesenham detalhes: a pessoa fica levemente diferente; não existe "revelar detalhe escondido" (isso é ficção de CSI). [A]
7. Requisitos: GPU de 24 GB de VRAM, ~500 GB de disco no setup dele, ou alugar GPU. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Vale pagar o Patreon de quem fez o workflow | Trabalho bem feito, barato | 2025 | Opinião |
| Baking de luz é como cache | Não recalcular o que não muda | Atemporal | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Flux1-dev fp8 | Modelo base de imagem | Qualidade com menos peso | — | GPU | Atual |
| OpenPose / openposes.com | Poses como entrada | Controlar pose | — | — | Atual |
| IC-Light | Reiluminar imagem | Variações de luz | — | GPU | Atual |
| cg-use-everywhere | Organizar fios do ComfyUI | Workflows grandes | — | ComfyUI | Atual |
| Florence-2 | Descrever imagem | Prompts automáticos | — | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir 100 personagens de fundo, ele automatizaria com workflow e revisaria manualmente só os defeitos visíveis. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** divisão IA para volume / humano para o principal.
- **Concordo em parte:** custo de setup alto; para um projeto pequeno, um serviço pago pode sair mais barato que GPU + 500 GB.

## Termos explicados para o PM
- **Character sheet:** folha com o mesmo personagem em várias poses e expressões.
- **Baking:** "pintar" a luz na textura para não calcular em tempo real.

## Ligações
- Entendendo o Básico de ComfyUI · https://akitaonrails.com/2025/04/20/entendendo-o-basico-de-comfyui-pra-gerar-imagens-com-i-a/
- Mudando roupas usando I.A. · https://akitaonrails.com/2025/04/23/mudando-roupas-usando-i-a-comfyui/
