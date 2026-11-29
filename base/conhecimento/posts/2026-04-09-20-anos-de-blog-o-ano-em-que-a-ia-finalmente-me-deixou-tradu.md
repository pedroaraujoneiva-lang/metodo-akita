# 20 Anos de Blog: Traduzindo Tudo pra Inglês

- **Fonte:** https://akitaonrails.com/2026/04/09/20-anos-de-blog-o-ano-em-que-a-ia-finalmente-me-deixou-traduzir-tudo/
- **Data:** 09/04/2026 · **Tipo:** post (pessoal + relato de uso de IA em escala)
- **Situação em 2026:** Atual · relato de abr/2026; lições sobre tradução em lote, cota e recusas de modelos comerciais valem.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
No aniversário de 20 anos do blog, ele deixou o Claude Code traduzir 354 de 727 posts para inglês em ~39 horas (lotes por ano/série, 80+ commits), estourou o plano Max 20x e usou um modelo local (Qwen 3.5 35B) para os poucos posts que Claude e GPT recusaram por política de conteúdo.

## Quando a LLM deve consultar este cartão
- Tarefas repetitivas em lote sobre muitos arquivos (tradução, migração, padronização).
- Planejar custo/cota de uso intenso de um agente.
- O modelo comercial recusa conteúdo legítimo.
- Internacionalizar um site estático (Hugo).

## Regras práticas
1. Trabalho em massa com agente: divida em lotes coerentes (por ano, por série) e faça um commit por lote, com prefixo padronizado (`i18n:`), para poder revisar e reverter. [A]
2. Dê instruções de voz e estilo ao agente; assim a tradução preserva o tom e não "corrige" as ideias técnicas do autor. [A]
3. Uso pesado em lote consome muita cota: espere estourar o plano, cobrança extra e erros 429 (rate limit). Planeje. [A]
4. Quando um modelo comercial recusa por política (falso positivo em temas como doença, nazismo criticado, filosofia), um modelo open source rodando local resolve. [A]
5. Não traduza o que é obsoleto: aproveite para deletar ou deixar de fora. [A]
6. Use o padrão nativo de multilíngue da ferramenta (Hugo: `index.en.md` ao lado de `index.md`) e atualize os scripts de índice para a estrutura bilíngue. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Tradução em escala virou problema de fim de semana | 354 posts em ~39 h | abr/2026 | Sim |
| LLMs comerciais têm censura preventiva com "régua grossa" | Recusas de posts inofensivos | abr/2026 | Sim, em parte |
| 20 anos ensinam que tecnologia muda em ondas | Cinco eras vividas | — | Atemporal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code (plano Max 20x) | Tradução em lote | Volume grande | Conteúdo que dispara filtros | — | Atual |
| Qwen 3.5 35B via llama-swap | Tradução local sem filtro corporativo | Conteúdo recusado | — | Local (GPU) | Superado por modelos mais novos (conferir) |
| Hugo + tema Hextra | Blog estático multilíngue | — | — | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para converter/traduzir centenas de documentos, ele mandaria o agente fazer em lotes com commits e revisaria por amostragem. [D]
- Se o modelo recusar algo legítimo, ele trocaria de modelo (inclusive local) em vez de brigar com o filtro. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** lotes + commits; manter voz com instruções.
- **Concordo em parte:** "90% tranquilo" sem revisão humana sistemática; para conteúdo publicado, revisão por amostragem é o mínimo. [C]
- **Discordo / alternativa:** para tradução pura de grande volume, uma chamada de API em lote (batch) com modelo mais barato pode custar bem menos que um agente interativo. [C]

## Termos explicados para o PM
- **i18n:** internacionalização, preparar o sistema para vários idiomas.
- **Erro 429:** o serviço diz "devagar, você mandou pedidos demais".
- **Política de conteúdo:** regras do fornecedor que fazem o modelo recusar certos temas.

## Ligações
- Testando LLMs (benchmark onde avaliou o Qwen 3.5): https://akitaonrails.com/2026/04/05/testando-llms-open-source-e-comerciais-quem-consegue-bater-o-claude-opus/
