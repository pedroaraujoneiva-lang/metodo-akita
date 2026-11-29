# Seedance 2.0 finalmente foi lançado: Primeiras Impressões

- **Fonte:** https://akitaonrails.com/2026/04/15/seedance-2-0-finalmente-foi-lancado-primeiras-impressoes/
- **Data:** 15/04/2026 · **Tipo:** review (mídia generativa)
- **Situação em 2026:** Datado · primeiras impressões de um modelo de vídeo; preços e qualidade mudam em meses (ele mesmo prevê que vai parecer primitivo em 1–2 anos). A lição sobre vídeo de referência e deepfake segue útil.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O Seedance 2.0 (ByteDance) gera vídeo coerente e o único uso sério é com vídeo de referência (ex.: render rápido do Blender) mais instrução explícita para seguir movimento e câmera; ainda é caro e impreciso para produção profissional, e deepfake de vídeo virou realidade.

## Quando a LLM deve consultar este cartão
- O PM quer gerar vídeos com IA (marketing, redes sociais, apresentação).
- Estimar custo de geração de vídeo por crédito.
- Discutir riscos de deepfake e autenticidade de vídeo.

## Regras práticas
1. Para controle de cena, use vídeo de referência (mesmo um render grosseiro no Blender) + imagens do personagem (frente, costas, lado); só texto é loteria. [A]
2. Escreva explicitamente no prompt algo como "Follow exact motion and camera from reference video"; sem isso o modelo improvisa. [A]
3. Ao orçar, conte 3 a 5 regerações por cena aproveitável; o número útil de cenas é bem menor que o de créditos sugere. [A]
4. Para muito volume, assinatura "unlimited" (ex.: Runway) tende a sair mais barata que crédito avulso. [A]
5. Não trate vídeo como prova de autenticidade; filtros de plataformas comerciais não impedem uso malicioso via modelos abertos. [A]
6. Ferramenta não substitui gosto e repertório (enquadramento, ritmo, continuidade, edição). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Vídeo de referência é o único uso sério | Texto nunca é preciso o bastante | abr/2026 | Sim, como princípio |
| Seedance ainda é para clipe curto/protótipo de cena | Preço por minuto útil alto, imprecisão | abr/2026 | Datado; conferir |
| Deepfake de vídeo é inevitável | Qualidade e acesso | abr/2026 | Sim |
| IA reflete quem você é (também em arte) | Barreira técnica cai, a de gosto fica | abr/2026 | Sim |
| Sora da OpenAI foi descontinuado | Citado no post | abr/2026 | Conferir [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Seedance 2.0 (Dreamina) | Vídeo até 15 s com áudio, multirreferência | Clipes curtos, prototipar cena | Produção longa contínua | Web | Conferir preço/versão |
| Runway (plano Unlimited) | Gerar em volume | Iteração intensa | — | Web | Conferir preço |
| ComfyUI (nó na nuvem) | Encaixar em pipeline | Quem já usa ComfyUI | — | — | Atual |
| Blender (Cycles), Sketchfab | Render de referência, modelos 3D | Referência de movimento | — | Desktop | Atual |
| ElevenLabs v3 | Voz do podcast | — | — | API | Atual |
| Veo, Kling, Hailuo | Concorrentes | — | — | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um vídeo com IA para algo profissional, ele montaria referência de movimento antes de gerar, e orçaria várias regerações. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** referência visual + instrução explícita é o caminho para controle.
- **Concordo em parte:** os números de preço são de abril/2026 e certamente mudaram. [D]
- **Discordo / alternativa:** nada relevante.

## Termos explicados para o PM
- **Lip-sync:** sincronizar a boca do personagem com o áudio.
- **Render:** imagem/vídeo gerado a partir de uma cena 3D.
- **Deepfake:** vídeo ou imagem falsa realista de pessoa real.
- **T-pose:** pose padrão de personagem 3D, braços abertos, usada como referência.

## Ligações
- AI 3D: já dá pra modelar 3D com prompts? (23/01/2026, fora do lote): https://akitaonrails.com/2026/01/23/ai-3d-ja-da-pra-modelar-3d-com-prompts/
- Como a ElevenLabs não foi morta pelo Qwen3 TTS (09/04/2026, fora do lote): https://akitaonrails.com/2026/04/09/como-a-elevenlabs-nao-foi-morta-pelo-qwen3-tts/
