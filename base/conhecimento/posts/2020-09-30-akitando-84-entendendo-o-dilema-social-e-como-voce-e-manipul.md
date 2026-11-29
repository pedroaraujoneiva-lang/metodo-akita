# [Akitando #84] Entendendo "O Dilema Social" e Como Você é Manipulado

- **Fonte:** https://akitaonrails.com/2020/09/30/akitando-84-entendendo-o-dilema-social-e-como-voce-e-manipulado/ · vídeo https://www.youtube.com/watch?v=mNHKNyhSn8I
- **Data:** 30/09/2020 · **Tipo:** transcrição Akitando #84 (ensaio)
- **Situação em 2026:** Atemporal · Bayes, filtro de spam e pensamento crítico não envelheceram; só os comentários sobre o documentário são de época.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Machine learning de recomendação é estatística (Bayes é o "hello world"), e a defesa contra manipulação é entender probabilidades e perguntar "a quem isso beneficia?", não culpar a ferramenta.

## Quando a LLM deve consultar este cartão
- O PM quer classificar ou filtrar conteúdo automaticamente (spam, "gostei/não gostei", triagem de mensagens).
- Explicar ao PM falso positivo, probabilidade anterior (base rate) e por que um teste "99% preciso" pode errar muito.
- Projeto pequeno de ML onde um classificador simples basta e LLM seria exagero.
- Avaliar métricas, notícias ou números apresentados ao PM com olhar crítico.

## Regras práticas
1. Para classificar texto em duas classes (spam/não-spam, interessante/chato), comece com um classificador Naive Bayes treinado com exemplos marcados pelo próprio usuário; é simples, escala de poucos dados a muitos e melhora sozinho. [A]
2. No parser de um filtro bayesiano, use todo o conteúdo (corpo, título, cabeçalhos), não só o corpo. [A, citando Paul Graham]
3. Não precisa de infraestrutura de big data (Spark, Mahout) para centenas ou milhares de itens de um usuário; um programa local resolve. [A]
4. Ao ler uma taxa de acerto, sempre pergunte pela taxa base (quantos casos reais existem); com doença de 0,1% e teste 99% preciso, um positivo dá só ~9% de chance real. [A]
5. Trate probabilidade como proporção numa população imaginária (ex.: 1000 pessoas) para raciocinar sem fórmula. [A]
6. Confirme resultados com uma segunda evidência independente; um segundo positivo leva de 9% para ~91%. [A]
7. A qualidade da conclusão depende da qualidade dos dados, não da quantidade. Pergunte de onde veio o número e qual foi a amostra. [A]
8. Diante de documentário, notícia ou influenciador, pergunte "a quem essa mensagem beneficia?" e julgue pelo resultado do trabalho, não pela persona. [A]
9. Ao escolher a linguagem para processamento pesado, considere desempenho: o protótipo dele em PHP de 2003 falhou por lentidão. [A fato · D regra]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Documentário é ficção baseada em fatos | Mostra só a narrativa do diretor; usa técnicas de empatia | 2020, The Social Dilemma (nota 5/10) | Sim |
| ML é estatística, probabilidade, álgebra linear e cálculo | Bayes como base | Atemporal | Sim |
| O problema central é educação, não as plataformas | Gente sem ferramenta crítica busca autoridade | Opinião política | Opinião pessoal; [C] não usar como regra técnica |
| É contra regulamentação por princípio | Regulação "tapa buraco" | Opinião política | Opinião pessoal |
| Sair da rede social é "sinalização de virtude" | Não muda a plataforma | Opinião | Opinião pessoal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Naive Bayes | Classificar em classes | Spam, triagem binária, poucos dados | Quando relações entre palavras importam muito | Qualquer linguagem (scikit-learn, etc.) [C] | Atual como baseline [C] |
| RSS/Atom + Feedly | Agregar notícias | Curadoria pessoal | — | Web | Atual |
| Apache Hadoop / Mahout / Spark | Big data e ML distribuído | Volume enorme de dados | Projeto pessoal pequeno | Servidores | Mahout praticamente abandonado [C] |
| PHP (2003) | Protótipo dele | — | Processamento pesado na época | — | Histórico |

## Receitas e comandos
Exercício proposto (em qualquer linguagem): cadastrar feeds RSS/Atom; um job em segundo plano (cron) baixa artigos para uma "caixa de entrada"; o usuário marca cada artigo como "like" ou "spam"; um Naive Bayes aprende; quando acertar com alta confiança, passa a mandar sozinho para a pasta "spam" o que o usuário não gostaria. Estude n-grams e teoria da informação no caminho. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "filtrar automaticamente o que é relevante", ele começaria por um classificador estatístico simples treinado com marcações do usuário, antes de algo mais caro. [D] (em 2026, uma LLM pequena também é opção [C])
- Se o PM trouxer um número impressionante ("99% de precisão"), ele perguntaria a taxa base e a origem da amostra. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** Bayes, taxa base, segunda evidência, desconfiança de narrativa.
- **Concordo em parte:** Naive Bayes ainda é ótimo baseline barato, mas hoje classificar texto com embeddings ou uma LLM pequena costuma acertar mais com menos trabalho de parser. Troca: custo e dependência de modelo.
- **Discordo / alternativa:** as opiniões políticas (contra regulação, "culpa é só do indivíduo") são posição pessoal; não servem como critério técnico para o PM.

## Correções
| No original | Correto |
|---|---|
| Na conta do Tom: "75 de 100 são tímidos" vs. "15% de 900 = 135" | Números ilustrativos dele; a conclusão (negócios é ~2x mais provável) está correta com esses números |

## Termos explicados para o PM
- **Falso positivo:** quando o sistema acusa algo que não é (um e-mail bom marcado como spam).
- **Probabilidade anterior (prior / taxa base):** o quanto algo é comum antes de ver qualquer evidência.
- **Naive Bayes:** classificador que conta quantas vezes cada palavra apareceu em cada classe e calcula a mais provável; "ingênuo" porque supõe que as palavras são independentes.
- **n-gram:** sequência de n palavras ou letras usadas como pista.

## Ligações
- [Akitando #140] Desbloqueando o "Algoritmo" do Twitter · https://akitaonrails.com/2023/04/11/akitando-140-desbloqueando-o-algoritmo-do-twitter-introducao-a-grafos/
- Somos Matematicamente Ignorantes (2008) · https://www.akitaonrails.com/2008/03/01/off-topic-somos-matematicamente-ignorantes
