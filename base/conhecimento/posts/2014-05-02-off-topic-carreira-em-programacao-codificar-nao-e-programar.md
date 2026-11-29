# [Off-Topic] Carreira em Programação - Codificar não é Programar

- **Fonte:** https://akitaonrails.com/2014/05/02/off-topic-carreira-em-programacao-codificar-nao-e-programar/
- **Data:** 02/05/2014 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · a defesa de fundamentos (álgebra linear, estatística, algoritmos, compiladores) envelheceu bem; com LLMs gerando código em 2026, "montar peças" virou ainda mais commodity.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Escrever código e montar frameworks é commodity; o valor está em dominar os fundamentos da Ciência da Computação para escolher a solução certa (ex.: busca por espaço vetorial em vez de `LIKE`, classificador bayesiano em vez de lista de palavrões), ignorando guerras religiosas de linguagem.

## Quando a LLM deve consultar este cartão
- Implementar busca textual em um sistema (o PM diz "quero uma busca").
- Filtrar conteúdo impróprio, spam, classificar textos.
- O PM pergunta "qual linguagem é a melhor?" ou se agarra a uma tecnologia.
- Explicar ao PM por que uma solução "óbvia" (loop + substring, lista negra) é ruim.
- Orientar estudos do PM (ele estuda Engenharia de Software).

## Regras práticas
1. Para busca em texto, não use `LIKE` nem loop com substring além de casos minúsculos; use um motor de busca (Solr/Elasticsearch) ou busca textual do banco, e entenda o modelo por trás (vetores + similaridade de cosseno). [A] Em 2026, considere também a busca nativa do PostgreSQL (`tsvector`) e busca por embeddings (pgvector) [C].
2. Para filtrar conteúdo impróprio ou spam, não use só lista negra de palavras: use classificador (Naive Bayes é o mais simples), que aprende o padrão e melhora com mais exemplos classificados. [A] Hoje, um LLM ou API de moderação também é opção; ganha precisão, perde custo/latência. [C]
3. Não reinvente componentes que exigem teoria (roteamento, parsing) com hash + regex além de apps pequenos; frameworks usam geradores de parser por desempenho. [A]
4. Não seja leal a linguagem como a um time de futebol: troque quando a evidência mostrar algo melhor. [A]
5. Para decidir, vá aos princípios e às perguntas fundamentais, não aos gurus. [A]
6. Leia inglês com fluência: o material novo sai primeiro em inglês e o código é compartilhado globalmente. [A]
7. Aprenda primeiro os "imortais" (Turing, Church, Knuth, Dijkstra, Wirth…) e os livros clássicos (SICP, K&R, livro do Dragão); autores de práticas (Fowler, Beck, Uncle Bob) vêm depois. [A]
8. Desconfie de "inovação": muitas vezes é redescoberta de algo já documentado (ex.: mouse de Engelbart, 1968). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Codificar é commodity; seu preço só cai | Qualquer um monta Bootstrap + MySQL | 2014 | Sim, reforçado pelas LLMs [C] |
| Programação é ciência, não torcida | Lealdade a tecnologia impede evolução | 2014 | Sim |
| Faltam bacharéis em Ciência da Computação; cursos técnicos "sucateiam" o mercado | Pouca gente nos fundamentos | 2014 | Opinião; debatível [C] |
| Encapsulamento/herança/polimorfismo não definem OO | Linguagens procedurais e funcionais também têm | 2014 | Sim (debate aberto sobre o que é OO) |
| Valor = maior resultado pelo menor custo, vindo de criatividade | Ex.: VSM reduz 10 máquinas para 2 | 2014 | Sim (exemplo ilustrativo, não benchmark) [D] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Solr / Elasticsearch | Busca textual com relevância | Busca séria em muitos documentos | App pequeno (busca do banco basta) [C] | Linux/JVM | Atuais (OpenSearch também) [C] |
| `LIKE` no SQL | Busca por padrão | Filtro simples, exato | Busca de relevância | Banco | Atual |
| Naive Bayes | Classificação de texto | Spam, impróprio, categorização simples | Quando precisa entender contexto fino [C] | Qualquer | Atual (base didática) |
| Apache Mahout | Machine learning em escala | — | Hoje | JVM/Hadoop | Superado por scikit-learn, Spark MLlib, LLMs [C] |
| Journey + Racc | Roteador do Rails gerado por parser | — | — | Ruby | Journey foi incorporado ao Action Dispatch [C] |
| Twitter Bootstrap, Yeoman, jQuery, AngularJS | Exemplos de "montagem" | — | — | Web | Yeoman e AngularJS (1.x) obsoletos [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "uma busca no site", ele não aceitaria `LIKE '%termo%'` como solução final; escolheria motor com relevância e explicaria o modelo vetorial. [A]
- Se o PM pedir "bloquear palavrões nos comentários", ele usaria classificação treinada em vez de lista fixa. [A]
- Se o PM disser "vamos usar X porque é a linguagem que eu conheço/gosto", ele pediria critérios objetivos. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** fundamentos dão vantagem; guerra de linguagem é perda de tempo; inglês é obrigatório.
- **Concordo em parte:** "faça Ciência da Computação" — ele mesmo ressalva cursos online (MIT OCW, Coursera); o caminho importa menos que estudar os fundamentos. [D]
- **Discordo / alternativa:** para um MVP, `LIKE` ou busca textual do PostgreSQL pode ser suficiente e evita operar um Elasticsearch. Ganha simplicidade; perde relevância fina. Troque quando a busca virar diferencial. [C]

## Termos explicados para o PM
- **Vector Space Model:** transformar textos em listas de números (vetores) e medir o quanto apontam na mesma direção (similaridade de cosseno) para ordenar por relevância.
- **Classificador Bayesiano Ingênuo:** algoritmo que calcula a probabilidade de um texto ser de uma categoria com base nas palavras que aparecem em exemplos já classificados.
- **Gerador de parser (Yacc, Racc):** ferramenta que, a partir de uma gramática, gera o código que entende uma linguagem.
- **Commodity:** algo que qualquer um fornece, então o preço cai.

## Ligações
- Akitando #15 - Sua Linguagem NÃO É Especial: https://akitaonrails.com/2018/10/02/akitando-15-sua-linguagem-nao-e-especial-parte-1/
- Akitando #65 - A Dor de Aprender: https://akitaonrails.com/2019/10/23/akitando-65-a-dor-de-aprender-que-cursos-livros/
- Por que Testar?: https://akitaonrails.com/2007/08/25/por-que-testar/
