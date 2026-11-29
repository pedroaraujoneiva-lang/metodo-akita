# Meu primeiro fracasso com Vibe Code e como Consertei | Frank Yomik

- **Fonte:** https://akitaonrails.com/2026/03/05/meu-primeiro-fracasso-com-vibe-code-e-como-consertei-frank-yomik/
- **Data:** 05/03/2026 · **Tipo:** relato de projeto (fracasso e correção)
- **Situação em 2026:** Atual · a lição "pesquise modelo pré-treinado antes de empilhar heurísticas" e o sinal de código frágil valem sempre; modelos citados podem ter sucessores.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Ele gastou 5 dias empilhando 7 filtros heurísticos de OpenCV para detectar balões de mangá e jogou tudo fora quando achou um modelo pré-treinado (RT-DETR-v2) que resolvia 99% em um dia: prompting não substitui pensar, e a IA torna barato descartar o caminho errado.

## Quando a LLM deve consultar este cartão
- Qualquer problema de visão computacional, classificação ou detecção.
- Quando a LLM se pega fazendo "correção da correção da correção".
- Antes de escrever lógica com muitos thresholds/números mágicos.
- Decidir entre Flutter, Tauri ou outro framework para app Linux + Android.
- Projetos de tradução com LLM (coerência, contexto).
- Decidir se vale manter uma otimização complexa (prefetch, cache) ou simplificar.

## Regras práticas
1. Antes de implementar algo de visão/ML na mão, pesquise se já existe modelo pré-treinado (Hugging Face, papers, datasets). Uma busca no dia 1 teria economizado 3 dias. [A]
2. Sinal de parada: quando cada correção quebra outra coisa e você está corrigindo a correção, o código está frágil; pare e repense a abordagem, não empilhe mais um filtro. [A]
3. Heurísticas chegam fácil a ~80%; os últimos 20% custam exponencialmente mais e o último 1% pode ser impossível. Para produto, 80% muitas vezes é inaceitável (um balão sobre um rosto em toda página). [A]
4. Com IA, o código é barato: não tenha apego; jogue fora a abordagem errada e reconstrua. [A]
5. Peça ao agente uma pesquisa estruturada de alternativas, gravada em documento no repositório (`docs/...plan.md`), comparando modelos, licenças, dados de treino e plano B (fine-tuning). [A]
6. Teste o baseline do modelo pronto antes de investir em fine-tuning; muitas vezes ele já basta. [A]
7. Se uma otimização (ex.: prefetch com WebView escondido, 657 linhas) só existe para contornar lentidão, conserte a lentidão (modelo melhor, paralelismo) e apague a otimização; prefira processar sob demanda com feedback visual. [A]
8. Para leitura de kanji com contexto, use análise morfológica (fugashi/MeCab), não conversor palavra a palavra (pykakasi errava 人). [A]
9. Tradução balão a balão perde contexto (gênero, trocadilhos); para qualidade, inclua texto anterior no prompt, ciente de que o custo cresce. [A]
10. Flutter no Linux (WebKitGTK) foi doloroso; Tauri/Rust nativo foi muito melhor. Use Flutter só quando precisar de Linux + Android juntos. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Prompting não substitui pensar | Velocidade de código não conserta abordagem errada | mar/2026 | Sim |
| Vibe coding torna o fracasso barato | 5 dias descartados sem dor; refeito em 1 dia | mar/2026 | Sim |
| Modelo treinado em milhares de exemplos vence montes de "ifs" | 1.112 linhas apagadas, 99% de acerto | mar/2026 | Sim |
| O tempo "perdido" ensinou por que heurística falha | Foi isso que o fez reconhecer a hora de parar | mar/2026 | Sim |
| Flutter no Linux é ruim | WebKitGTK, NVIDIA + Wayland | mar/2026 | Conferir versões novas [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| OpenCV | Visão computacional clássica | Pré-processamento simples | Detecção de objetos variados (use modelo) | Python | Atual |
| RT-DETR-v2 `ogkalu/comic-text-and-bubble-detector` | Detectar balões e texto em quadrinhos (Apache 2.0) | Mangá/webtoon | — | GPU, PyTorch/transformers | Atual |
| YOLOv8 (comic bubble detector) | Alternativa de 1 classe | — | — | GPU | Atual |
| manga-ocr, EasyOCR | OCR japonês / coreano | Texto de mangá | — | Python | Atual |
| fugashi (MeCab) | Leitura de kanji com contexto | Furigana | — | Python | Atual |
| Ollama + qwen3:14b | Tradução local | GPU ≥ 16 GB | — | Linux | Conferir modelos novos |
| Flutter (WebKitGTK) | Cliente Linux + Android | Quando precisa de Android | Só desktop (prefira Tauri) | Linux/Android | Atual, com ressalvas |
| Go + Redis Streams + WebSocket | API, fila com dedup por SHA-256, retorno | Pipeline assíncrono | — | Servidor | Atual |
| Inpainting | Redesenhar balões coloridos | Webtoons | — | GPU | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir uma função de "detectar X em imagens", ele procuraria primeiro um modelo pronto e testaria o baseline. [A/D]
- Se a LLM estiver no terceiro ajuste de threshold que quebra outro caso, ele mandaria parar e pesquisar outra abordagem. [A]
- Se uma feature complexa existe só para esconder lentidão, ele resolveria a lentidão e apagaria a feature. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a regra "pesquise antes de implementar" é a lição mais barata e mais ignorada; a LLM deve fazê-la por padrão.
- **Concordo em parte:** "o tempo não foi perdido" vale para quem aprende com ele; para o PM, prefira evitar a fase com pesquisa logo no início. [D]
- **Discordo / alternativa:** nada relevante; como complemento, a LLM pode propor um "spike" de pesquisa com prazo curto (1–2 horas) no começo de todo projeto com componente de ML. [C]

## Termos explicados para o PM
- **Heurística:** regra prática feita à mão ("se for branco e redondo, é balão").
- **Falso positivo:** o sistema diz que achou algo que não está lá (rosto confundido com balão).
- **Modelo pré-treinado:** IA já treinada por alguém em milhares de exemplos, pronta para usar.
- **Fine-tuning:** treinar um pouco mais um modelo pronto com seus dados.
- **Brittle (frágil):** código em que mexer numa parte quebra outra.
- **Furigana:** leitura em hiragana escrita ao lado do kanji.

## Ligações
- Solução Completa de Mangá: Frank Manga+, Frank Yomik (30/05/2026): https://akitaonrails.com/2026/05/30/manga-plus-shueisha-desktop-frank-manga-plus/
- Frank Sherlock (23/02/2026): https://akitaonrails.com/2026/02/23/vibe-code-fiz-um-indexador-inteligente-de-imagens-com-ia-em-2-dias/
