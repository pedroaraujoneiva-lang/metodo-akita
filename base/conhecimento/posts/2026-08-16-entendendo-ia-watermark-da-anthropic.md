# Entendendo IA Watermark da Anthropic: como burlar

- **Fonte:** https://akitaonrails.com/2026/08/16/entendendo-ia-watermark-da-anthropic/
- **Data:** 16/08/2026 · **Tipo:** análise
- **Situação em 2026:** Atual · watermark de texto obrigatório (AI Act, art. 50) começou em ago/2026; o mecanismo estatístico e seus limites seguem válidos.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O watermark do Claude é um viés estatístico invisível na escolha de sinônimos (método SynthID), exigido pelo AI Act europeu; não carrega dados do usuário, enfraquece em textos curtos/código e some com uma reescrita completa feita por outro LLM.

## Quando a LLM deve consultar este cartão
- PM pergunta se o texto/código gerado pelo Claude "fica marcado" ou identifica o usuário.
- Produzir texto público (blog, documentação) com vários modelos.
- Discutir compliance com regulação de IA (Europa).

## Regras práticas
1. Entenda o que a marca prova: só que o Claude esteve envolvido; não diferencia escrita do zero de edição pesada e não registra usuário, empresa ou conversa. [A]
2. Em código e trechos curtos/factuais a marca quase não aparece (pouca escolha de palavra). [A]
3. Arquivos e imagens usam outro mecanismo (metadado assinado C2PA), removível limpando metadados. [A]
4. Reescrita completa por outro modelo, até local e pequeno, apaga o sinal; corretor ortográfico ou retoque leve não. [A]
5. Fluxo multi-modelo que ele usou no próprio post: rascunho no Claude → checagem de fatos afirmação por afirmação no Kimi contra as fontes (pegou uma estatística inventada) → reescrita completa no GLM. Use um segundo modelo para checar fatos. [A]
6. Seja transparente sobre como o texto foi feito. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| O barulho é maior que o buraco | marca invisível, sem dados pessoais, fácil de remover | ago/2026 | Sim |
| Entende quem cancelou | marcação compulsória, global, sem opt-out | — | Opinião |
| Anthropic carimba no mundo todo | não tem jeito durável de limitar por região | — | Fato citado |
| Multa do AI Act: até €15 mi ou 3% do faturamento | art. 50, vigente desde 02/08/2026 | — | Conferir |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| SynthID-Text (Google DeepMind) | Base do método de watermark | — | — | — | Atual |
| C2PA | Metadado assinado de proveniência em arquivos/imagens | — | — | — | Atual |
| Kimi, GLM | Checagem de fatos e reescrita | Segundo modelo | — | — | Atual |

## Receitas e comandos
Prompt de reescrita (paráfrase): reescreva na íntegra com palavras suas; troque vocabulário e reorganize frases do início ao fim; mantenha sentido, fatos e tom; evite expressões literais do original; entregue só o texto. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM se preocupar com "marca" em código do produto: praticamente irrelevante em código. [A/D]
- Para conteúdo público importante, usar um segundo modelo para checar fatos. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** explicação técnica e limites.
- **Concordo em parte:** "como burlar" pode conflitar com regras acadêmicas/profissionais de declaração de uso de IA; remover a marca não remove a obrigação de declarar onde ela existir. [C]
- **Discordo / alternativa:** nada técnico. Fatos sobre o lançamento são posteriores ao meu conhecimento.

## Termos explicados para o PM
- **Watermark estatístico:** marca escondida no padrão de escolhas de palavras, não em caracteres.
- **AI Act:** lei europeia de inteligência artificial.
- **Proveniência:** registro de origem de um conteúdo.

## Ligações
- Cartão 2026-09-09 (propaganda das empresas de IA).
