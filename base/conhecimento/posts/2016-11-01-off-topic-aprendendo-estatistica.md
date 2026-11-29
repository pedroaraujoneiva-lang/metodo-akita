# [Off-Topic] Aprendendo Estatística

- **Fonte:** https://akitaonrails.com/2016/11/01/off-topic-aprendendo-estatistica/
- **Data:** 01/11/2016 · **Tipo:** post (aprendizado, com tradução de trecho de "Learning Statistics with R", Daniel Navarro)
- **Situação em 2026:** Atemporal · paradoxo de Simpson e a necessidade de estatística para devs seguem atuais; R/RStudio continuam válidos, Python (pandas) é a alternativa mais comum [C].
- **Marcação:** [A] o Akita diz ou endossa · [D] deduzido · [C] complemento meu

## Em uma frase
Devs param em somas e médias; para analisar dados de verdade é preciso estatística, e o paradoxo de Simpson mostra que dado agregado pode contar a história oposta do desagregado.

## Quando a LLM deve consultar este cartão
- O PM pede relatório ou dashboard com métricas agregadas.
- Comparar taxas entre grupos (conversão por canal, aprovação por região).
- Escolher ferramenta para análise de dados.

## Regras práticas
1. Não pare em médias e somas; considere desvio padrão, distribuições e, quando couber, regressão. [A]
2. Antes de concluir algo de uma taxa agregada, desagregue pelos grupos relevantes; o resultado pode inverter (paradoxo de Simpson: Berkeley 1973). [A]
3. Decida o nível de análise pela pergunta: estrutura geral pede agregado e desagregado; processo de decisão local pede desagregado. [A]
4. Estatística é ferramenta para aprender sobre os dados, não substitui pensar no desenho da pesquisa. [A]
5. Para aprender: R + RStudio têm acervo enorme de pacotes e material. [A] Alternativa em 2026: Python com pandas e Jupyter. [C]
6. Saber apontar erro num argumento não é o mesmo que saber fazer análise exploratória; reconheça a lacuna e estude. [A]

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| R | Estatística e análise | Análise exploratória, estatística clássica | Sistema de produção web | Linux, macOS, Windows | Atual [C] |
| RStudio (v1.0 em 2016) | IDE para R | Estudo e análise | — | Idem | Atual, hoje da Posit [C] |
| Julia | Computação numérica | Citada como alternativa | — | Idem | Nicho [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "mostre a taxa de sucesso por X", ele mostraria também o recorte pelo fator que pode confundir. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** integralmente; com IA analisando planilhas, entender Simpson evita conclusões erradas automatizadas. [C]

## Termos explicados para o PM
- **Desvio padrão:** quanto os valores se espalham em volta da média.
- **Paradoxo de Simpson:** tendência que aparece em cada grupo some ou se inverte quando os grupos são somados.
- **Dados agregados / desagregados:** somados no total / separados por grupo.

## Ligações
- [Off-Topic] A maioria disse que usaria meu produto (2013); Off-Topic: Devo fazer faculdade? (2009), sobre estatística como fundamento.
