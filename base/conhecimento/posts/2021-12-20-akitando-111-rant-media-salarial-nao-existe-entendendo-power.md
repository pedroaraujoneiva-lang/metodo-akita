# [Akitando] #111 - RANT: Média Salarial NÃO Existe | Entendendo Power Laws

- **Fonte:** https://akitaonrails.com/2021/12/20/akitando-111-rant-media-salarial-nao-existe-entendendo-power-laws/ · vídeo https://www.youtube.com/watch?v=WwdNJM_3Cdo
- **Data:** 20/12/2021 · **Tipo:** transcrição Akitando #111 (ensaio: estatística, redes e carreira)
- **Situação em 2026:** Atemporal · a ideia de que salários, seguidores, vendas e empresas seguem distribuições de cauda longa (não a curva normal) e que carreiras crescem de forma não linear continua válida; a frase "média não existe" é exagero retórico (ver leitura crítica).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Fenômenos interconectados (salário, seguidores, vendas, tamanho de empresas) seguem power laws, não a curva normal; buscar "a média" é buscar a mediocridade, e a carreira pode crescer de forma não linear se você não se esconder.

## Quando a LLM deve consultar este cartão
- Analisar métricas de produto: usuários por cliente, receita por usuário, visualizações, vendas por item (dados com cauda longa).
- Montar dashboard ou relatório: escolher média, mediana ou percentis.
- O PM usa "salário médio" ou "média de mercado" para decidir carreira, preço ou contratação.
- Decidir entrar cedo numa tecnologia/mercado novo.
- Explicar grafos, redes sociais, efeito de rede, "rico fica mais rico".

## Regras práticas
1. Antes de usar média, verifique se os eventos são independentes (dado, altura, peça de fábrica). Se um influencia o outro (redes, mercado, riqueza, seguidores), a distribuição tende a power law e a média engana. [A]
2. Em métricas de produto com cauda longa, reporte mediana e percentis (p50, p90, p99) e olhe o ranking, não só a média. [C, decorrente do ponto dele]
3. Para enxergar a distribuição, jogue os dados num gráfico de colunas ordenado (ele fez no Excel com os 50 maiores do Twitter e as maiores empresas). [A]
4. Em rankings power law, a distância entre posições vizinhas é grande ("the" ≈ 7%, "of" ≈ 3,5% dos textos em inglês: o 2º tem metade do 1º). [A] Para o PM: o 1º lugar de um mercado leva desproporcionalmente mais; ser "um pouco melhor" que o 5º não basta. [D]
5. Vantagem do primeiro e "rico fica mais rico" existem, mas o ranking nunca é estático (Yahoo→Google, Blackberry→Apple, Instagram vs. TikTok). [A]
6. Quantidade não é qualidade: anos de experiência repetindo o mesmo tipo de projeto não geram senioridade (o exemplo dos atores de filmes pornô, com muitos filmes e poucas conexões com os famosos). [A]
7. Salário reflete várias variáveis, inclusive comunicação e negociação; se você "vale 10 e ganha 5", talvez a negociação custe 5. [A]
8. A curva de carreira parece plana no começo da cauda longa, mas pode acelerar: competência técnica + comunicação + rede de colegas que também crescem + conexão com "hubs". [A]
9. Quem só faz o que mandam, se esconde e dá desculpas transforma o sistema não linear num linear de retorno pequeno. [A]
10. Mercado novo não tem média: em 2005 não existia "salário médio de Rails", em 2009 de iPhone, em 2006 de AWS. Entrar cedo e ajudar a criar o mercado é onde o não linear favorece. [A]
11. Não copie biografias de sucesso: em sistema complexo, pequenas diferenças levam a resultados totalmente diferentes. [A]
12. Não embuta crenças pessoais em números; números não se importam. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Média salarial não existe" | Salário segue power law, sem pico | 2021 | Exagero técnico; a média existe, mas é distorcida e pouco útil; mediana/percentis são úteis [C] |
| Mediano e medíocre têm a mesma raiz | Ambos de *medius* (latim) | 2021 | Correto etimologicamente [C] |
| Seu salário é exatamente o que deveria ser, do ponto de vista do gráfico | Reflexo de muitas variáveis | 2021 | Leitura dura, mas útil para agir |
| Ninguém está preso; mude de cidade ou trabalhe remoto | Empresas desesperadas por bons devs | Dez/2021 (mercado aquecido) | Em parte: em 2023-2026 o remoto ficou mais competitivo [C] |
| Para entender sistemas complexos, leia os autores originais e fuja de coaches | Strogatz, Watts, Barabási | 2021 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Excel (gráfico de colunas) | Visualizar distribuição de ranking | Análise rápida | — | Qualquer | Atual |
| Oracle of Bacon | Graus de separação entre atores | Exemplo de grafo | — | Web | Ainda no ar [C, conferir] |
| Modelos de grafos: Erdős–Rényi, Watts–Strogatz, Barabási–Albert, Bianconi–Barabási | Entender redes aleatórias, mundos pequenos e redes livres de escala | Estudo de redes sociais, recomendação | — | — | Atemporal |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "a média de uso por cliente", ele questionaria se a distribuição é normal; provavelmente pediria o ranking/cauda. [D]
- Se o PM quiser definir salário ou preço pela "média do mercado", ele diria que valor é oferta e procura e negociação, não média. [A]
- Se o PM tiver a chance de entrar cedo numa tecnologia nova com potencial, ele veria isso como oportunidade não linear (como Rails em 2005). [A]
- Se o PM achar que crescer é linear ("200 reais por ano"), ele mostraria que esforço composto acelera. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** cauda longa em fenômenos de rede, cuidado com a média, ranking dinâmico, quantidade ≠ qualidade, mercados novos.
- **Concordo em parte:** salários de uma profissão costumam se parecer mais com distribuição log-normal (pico à esquerda e cauda longa) do que com power law pura; pesquisas salariais com **mediana por nível e região** são úteis para negociar, mesmo que a "média" não seja. [C]
- **Discordo / alternativa:** "o único culpado da sua estagnação é você" ignora fatores fora do controle que ele mesmo lista (ciclos econômicos, região). Use como motivação para agir, não como diagnóstico completo. [C]

## Correções
| No original | Correto |
|---|---|
| Six Sigma = "6 desvios", 3 defeitos por milhão | 3,4 defeitos por milhão, considerando um desvio de 1,5σ do processo [C] |
| Sem recolocar o 2♠, chance de espadas é "1 em 12" | 12 em 51 (≈ 23,5%) [C] |
| "Duncan-Strogatz" (no índice) | Watts–Strogatz (Duncan Watts e Steven Strogatz) |
| "Paretto", "Katy Parry", "Albert Lazló" | Pareto, Katy Perry, Albert-László Barabási |
| Twitter com "mais de 77 milhões de usuários" | Tinha centenas de milhões de contas em 2021 [C, conferir] |
| "Non-Linear Dynamics and Chaos" | *Nonlinear Dynamics and Chaos* (Strogatz) |

## Termos explicados para o PM
- **Distribuição normal (curva de sino):** a maioria perto da média, poucos nos extremos (ex.: altura).
- **Power law / cauda longa:** poucos com muito, muitos com pouco, sem pico no meio (ex.: seguidores).
- **Mediana:** o valor do meio quando se ordena tudo; não é puxada pelos extremos.
- **Percentil (p90):** valor abaixo do qual estão 90% dos casos.
- **Eventos independentes:** um não muda a chance do outro (dado), ao contrário de cartas sem reposição.
- **Rede livre de escala:** rede com poucos "hubs" muito conectados; parece igual em qualquer zoom.
- **Preferential attachment:** quem já tem muitas conexões atrai mais.

## Ligações
- [Akitando] #69 - Respondendo suas Perguntas sobre Carreira (oferta e procura de conhecimento): https://akitaonrails.com/2019/12/11/akitando-69-respondendo-suas-perguntas-sobre-carreira-via-instagram/
- [Akitando] #90 - O que os Cursos NÃO te Ensinam sobre Mercados: https://akitaonrails.com/2021/01/06/akitando-90-o-que-os-cursos-nao-te-ensinam-sobre-mercados/
- Refletindo Sobre Alcance de Redes Sociais (power law aplicada ao alcance): https://akitaonrails.com/2024/12/14/refletindo-sobre-alcance-de-redes-sociais-dff9d8fb-b54f-47f8-a013-4e37a54687e3/
- Citados: "Não Terceirize suas Decisões", episódio sobre a história do Ruby on Rails no Brasil.
