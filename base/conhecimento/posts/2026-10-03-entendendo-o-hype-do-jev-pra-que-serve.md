# Entendendo o Hype do Jev: pra que serve?

- **Fonte:** https://akitaonrails.com/2026/10/03/entendendo-o-hype-do-jev-pra-que-serve/
- **Data:** 03/10/2026 · **Tipo:** análise (com ensaio convidado de Paulo Câmara, LUA Vision)
- **Situação em 2026:** Atual · guia de quando usar classificadores/modelos de decisão tipada vs LLM de chat; números do Jev e concorrentes são de out/2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita · [P] ensaio do Paulo Câmara publicado no post (convidado, com conflito de interesse declarado)

## Em uma frase
O Jev é um classificador hospedado bom e barato para decisões repetidas sobre texto, não bala de prata: marca a primeira opção com confiança alta quando não sabe, infla eventos raros e cede a frases plausíveis injetadas; alternativas abertas (Clef, Laya, fine-tunes de Qwen/Gemma) já empatam; o valor real foi lembrar que classificação existe.

## Quando a LLM deve consultar este cartão
- Funcionalidade que decide entre categorias fixas, muitas vezes (triagem de tickets, roteamento, ranking de lista curta, sinalizar para revisão).
- Escolher entre regra, classificador treinado, modelo de decisão tipada e LLM com saída estruturada.
- Usar probabilidade/confiança de modelo para decidir automaticamente.
- Usar modelo como "porteiro" de segurança de agentes.

## Regras práticas
1. Diante de "decidir em qual balde o texto cai, milhares de vezes", pergunte primeiro "quantos exemplos rotulados eu tenho?", não "qual LLM uso?". Classificador treinado (regressão logística, naive Bayes, encoder pequeno) é pequeno, local, rápido, barato e calibrável. [A]
2. LLM zero-shot compensa quando não há exemplos ou as categorias mudam a cada pedido; modelo de decisão tipada (Jev/Clef) fica no meio. [A]
3. Quebre a tarefa em perguntas pequenas e deixe a lógica no código: todos os LLMs avaliados melhoraram (Haiku 4.5: 18% → 54%). [P]
4. Sempre inclua "nenhuma das anteriores"/"não sei"; sem isso o modelo marca a primeira opção com convicção. Embaralhe a ordem e use rótulos neutros; teste se a decisão muda (trocar "0/1" por "no/yes" inverteu 70% das respostas). [P]
5. Recalibre com 50 a 300 exemplos seus antes de escolher limiar (erro de calibração 0,117 → 0,008). Não use a probabilidade como risco real em crédito/saúde. [P]
6. Para opções mutuamente exclusivas, use uma pergunta de escolha, não dois sim-ou-não somados (deram 1,19). [P]
7. Fixe a versão do modelo (aliases `-latest` trocam e levam a calibração junto). [P]
8. Marque como não confiável tudo que vem de fora (e-mail, página, resultado de ferramenta); uma frase plausível não verificada virou 12% das decisões. Nunca deixe o classificador sozinho autorizar ação destrutiva, financeira ou com dado pessoal. [P]
9. Contas, datas e regras de negócio ficam no código. [P]
10. Verifique onde ficam os dados (país, retenção, LGPD) antes de assinar um serviço hospedado. [P]
11. Piloto curto: uma decisão, respostas permitidas com "não sei"; exemplos reais (fácil, ambíguo, adversarial, em português) rotulados independentemente; compare regra/classificador simples, modelo de decisão com versão fixa e LLM barato com saída estruturada; meça matriz de confusão, calibração por faixa, custo por caso correto, latência, taxa de revisão; implante reversível com log, revisão conservadora e fallback. [A]
12. Benchmark público serve para descartar fracos e achar candidatos; a decisão final é seu conjunto rotulado. [A]
13. Antes de adicionar mais um serviço de modelo, confira se há gargalo demonstrado; na carteira dele, quase nada justificava. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Classificador seria a primeira ideia de um cientista da computação | é matéria de graduação | — | Sim |
| O "193×/444×" compara cada manchete com um adversário diferente | contra modelo barato, ~8×; contra LLM sem raciocínio, ~4× | [P] | Sim |
| Jev é boa engenharia de produto, mas "nova arquitetura" ninguém viu | 3 implementações abertas em 3 semanas | [P]/[A] | Sim |
| Decision Index: Jev 57,9 lidera por meio ponto sobre fine-tune aberto de Gemma 4 26B | top 10 são modelos abertos 12-32B com adaptador | out/2026 | Atual |
| Laya é inútil como generalista zero-shot, muito útil ajustado para tarefa estável, em CPU a 6 ms | — | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Jev (TypeSafe) | Decisão tipada hospedada ($0,042/M) | Volume, texto em inglês, com piloto | Portão único de segurança; dado de brasileiro sem análise de LGPD | API (EUA) | Atual |
| Clef / Clef-flash (Cloudflare) | Mesma abstração, pesos Apache 2.0, aceita imagem | Quando quer pesos abertos ou imagem | — | Workers AI ($0,24/$0,09 por M) | Atual |
| Laya + Arbiter | Encoder pequeno local (ModernBERT), API compatível | Tarefa estável com exemplos, offline, privacidade | Zero-shot amplo; >50 opções; textos >1.024 tokens | CPU/Mac/NVIDIA | Atual |
| Kev-9B, Hopper, Rune, pplx-decider | Fine-tunes abertos de decisão | GPU própria | — | Hugging Face | Atual |
| Decision Index 0.2.1 | Benchmark aberto de decisão tipada | Comparar candidatos | Como palavra final | Python, GPU | Atual |
| Regressão logística, naive Bayes, BERT | Classificação clássica | Categorias fixas com exemplos | — | Qualquer | Atemporal |

## Receitas e comandos
```bash
pip install -e ".[transformers,rebuild]"
python -m decision_index suite rebuild
python -m decision_index suite sample --n 100
# pipeline --engine http --option base_url=... --option model=...   (POST /v1/systemone)
# score
```

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "usa IA para classificar os chamados", ele começaria com saída estruturada no LLM que já usa ou um classificador com exemplos, e só compararia com serviços especializados se houver volume/custo que justifique. [A]
- Se for decisão de segurança/autorização, o modelo só aconselha; uma regra exata decide. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o piloto e a hierarquia regra → classificador → modelo de decisão → LLM.
- **Concordo em parte:** o ensaio [P] é de um concorrente; muitos números vêm de preprints e repositórios pequenos (ele avisa).
- **Discordo / alternativa:** nada. Classificar documentos recorrentes de um domínio (contratos, cláusulas, chamados) é exatamente o caso de "decisão repetida" — com exemplos rotulados próprios. [C]

## Termos explicados para o PM
- **Classificador:** modelo que põe uma entrada numa de várias categorias fixas.
- **Calibração:** fazer "80% de confiança" significar acertar 80% das vezes.
- **Matriz de confusão:** tabela de acertos e erros por categoria.
- **Zero-shot:** sem exemplos de treino.
- **LoRA / adaptador:** pequena camada treinada por cima de um modelo grande congelado.
- **Encoder:** modelo que "lê" texto e o transforma em números para classificar (não gera texto).

## Ligações
- Cartões 2026-09-16 (TypeSafe), 2026-10-10 (qual classificador é melhor).
