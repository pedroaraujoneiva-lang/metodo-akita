# 37 dias de Imersão em Vibe Coding: Conclusão quanto a Modelos de Negócio

- **Fonte:** https://akitaonrails.com/2026/03/05/37-dias-de-imersão-em-vibe-coding-conclusão-quanto-a-modelos-de-negócio/
- **Data:** 05/03/2026 · **Tipo:** ensaio (negócios) + índice da série de vibe coding
- **Situação em 2026:** Atual · a tese "código virou commodity, o fosso é dado exclusivo" segue válida; números de custo de treino são de 2024–2025 e mudam rápido.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Depois de 37 dias, 653 commits e ~144 mil linhas em 8 projetos, ele conclui que escrever software ficou barato demais para ser diferencial; o fosso competitivo migrou para dados exclusivos e capacidade de treinar modelos.

## Quando a LLM deve consultar este cartão
- O PM pergunta se uma ideia de produto/startup "vale a pena".
- Avaliar se o diferencial de um produto é o código, os dados ou a operação.
- Precisar do índice dos posts da imersão de vibe coding (jan–mar/2026).
- Estimar quanto custa treinar um modelo próprio vs usar um pronto.

## Regras práticas
1. Ao avaliar uma ideia do PM, pergunte: "isto pode ser replicado em dias por alguém com um agente de código?". Se sim, o código não é o diferencial. [A]
2. Procure o diferencial em dados exclusivos (médicos, financeiros, industriais, logísticos, de sensores, de comportamento) e na capacidade de transformá-los em algo útil. [A] → Para o PM (empresa de serviços com contratos), dados operacionais próprios são um exemplo de ativo que código não replica. [C]
3. Mesmo com dados exclusivos, a vantagem é temporária: precisa ser alimentada continuamente (mais dados, curadoria, pipelines). [A]
4. Prefira usar modelo pré-treinado; detectores especializados podem ser treinados com centenas a milhares de imagens rotuladas, por centenas de dólares; modelos de fronteira custam centenas de milhões. [A]
5. Desconfie de custos de treino "baratos" anunciados: o custo real inclui hardware, P&D, dados e treinos fracassados (ex.: DeepSeek-V3: US$ 5,5 mi anunciados vs > US$ 51 mi em servidores). [A]
6. "É tipo um Uber/Airbnb para..." não é mais ideia defensável. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| A era da startup fácil acabou | Se ele faz clone do Mega em 1 dia, o MVP não vale nada | mar/2026 | Sim |
| Código virou commodity | CRMs, e-commerces, CMS, pipelines feitos em dias | mar/2026 | Sim |
| Fosso real = dados exclusivos + capacidade de treino | Dados públicos se esgotando; hardware caro e escasso | mar/2026 | Sim |
| Cloudflare reimplementou API do Next.js sobre Vite em 1 semana com Claude (US$ 1.100) | Prova externa da velocidade | fev/2026 | Fato citado; "controvérsias à parte" segundo ele |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code, GPT Codex | Construir software rápido | Sempre com disciplina | — | — | Atual |
| GLM 4.7 | Modelo usado no TV Clipboard | App pequeno | — | — | Conferir versão atual |
| RT-DETR-v2 (ogkalu) | Exemplo de modelo especializado de terceiros | — | — | GPU | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM trouxer uma ideia de SaaS genérico, ele perguntaria qual dado exclusivo sustenta o negócio. [A]
- Se o projeto depender de ML, ele usaria modelo pronto e investiria em dados próprios só se isso for o diferencial. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** código como commodity e dados como fosso é a leitura dominante em 2026.
- **Concordo em parte:** além de dados, distribuição, marca, relacionamento com clientes e conformidade regulatória (ex.: exigências de um setor regulado) também são fossos que código não replica. [C]
- **Discordo / alternativa:** "qualquer dev competente replica seu MVP em uma semana" vale para software; não vale para operação, contratos e logística física. [C]

## Correções
| No original | Correto |
|---|---|
| Tabela: FrankMD = "Editor de Markdown em Rust/Tauri" | FrankMD é Rails 8 (posts de fev/2026); quem é Rust/Tauri é o Frank Sherlock |
| Tabela: FrankSherlock = "Rails + Python" | Frank Sherlock é Tauri (Rust + React/TS), com script Python opcional para OCR |
| Tabela: FrankMega = 29 commits | No post de 01/03 ele diz 28; diferença pequena, provavelmente commits posteriores |

## Termos explicados para o PM
- **Moat (fosso):** vantagem que impede concorrentes de copiar seu negócio.
- **MVP:** versão mínima de um produto para testar no mercado.
- **Commodity:** algo tão fácil de obter que deixa de diferenciar.
- **GPU-hora:** uma placa de vídeo de servidor trabalhando por uma hora.

## Ligações
- Índice da série (no próprio post), inclui: TV Clipboard (28/01/2026), Qual LLM é a melhor (29/01/2026), FrankMD partes 1 e 2 (01/02/2026), RANT IA acabou com programadores (08/02/2026), Data mining para namorada influencer (04/03/2026) — todos fora deste lote.
- Software Nunca Está 'Pronto' (01/03/2026): https://akitaonrails.com/2026/03/01/software-nunca-esta-pronto-4-projetos-a-vida-pos-deploy-e-por-que-one-shot-prompt-e-mito/
- Frank Yomik (05/03/2026): https://akitaonrails.com/2026/03/05/meu-primeiro-fracasso-com-vibe-code-e-como-consertei-frank-yomik/
