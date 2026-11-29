# O Resultado do Modelo do Imperial College sobre a COVID-19 pode estar ERRADO

- **Fonte:** https://akitaonrails.com/2020/05/07/o-modelo-do-imperial-college-sobre-a-covid-19-pode-estar-errado/
- **Data:** 07/05/2020 · **Tipo:** análise de código
- **Situação em 2026:** Atemporal nas lições (reprodutibilidade, determinismo, testes, código legível); o caso em si é Histórico e controverso — revisões independentes posteriores (ex.: CODECHECK, junho/2020) relataram ter reproduzido os resultados principais, e o bug de não determinismo foi tratado; conferir antes de citar como "modelo errado".
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Código que embasa decisões importantes precisa ser público, legível, testado e determinístico: com as mesmas sementes aleatórias e entradas, deve dar o mesmo resultado; se nem os autores sabem o comportamento correto, não dá para confiar na saída.

## Quando a LLM deve consultar este cartão
- Qualquer cálculo que vira decisão (ex.: planilha de custos, cálculo de preço, simulação).
- Código com aleatoriedade, simulação, paralelismo.
- Revisar código "científico" ou legado sem testes.

## Regras práticas
1. Mesma entrada + mesma semente aleatória ⇒ mesma saída. Se mudar um "modo rápido" muda o resultado, é bug (provável condição de corrida), não "variação normal". [A]
2. Não tire média de resultados de um programa não determinístico como se fosse método: é como calcular imposto três vezes, obter 500, 5 mil e 20 mil e pagar a média. [A]
3. Código que embasa decisões públicas deve ser 100% aberto, com os dados de entrada. [A]
4. Teste só de caixa-preta (comparar hash do arquivo final) é insuficiente; precisa de testes unitários das partes. [A]
5. Para confiar num código macarrônico: quebrar funções gigantes (600 linhas) em funções pequenas de responsabilidade única, cobrir com testes, nomear variáveis, tirar números mágicos para constantes. [A]
6. Critique a análise técnica, não a pessoa; separe opinião política da avaliação do código. [A]
7. Commits devem ser focados; misturar mudanças estéticas com correções de bug dificulta revisar. [A]
8. Todo mundo já escreveu código macarrônico; o problema é quando ele impede verificar se faz o que diz. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| O código é "lastimável" | Funções enormes, sem testes unitários, não determinismo reportado | Maio/2020 | A crítica de qualidade de código é válida; a conclusão sobre os resultados é disputada [C] |
| Ele próprio não afirma que seus resultados provam o bug | Pode ter rodado errado | 2020 | Postura honesta |
| Não tem competência para criticar o modelo epidemiológico, só a implementação | Separação de escopo | 2020 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Sementes de RNG (`random.seed`) | Reprodutibilidade | Toda simulação | — | Qualquer | Atual |
| SHA-256 dos arquivos de saída | Comparar resultados | Testes de regressão | Como único teste | Qualquer | Atual |
| OpenMP (`#pragma omp parallel for`) | Paralelismo em C/C++ | Cálculo intensivo | Sem cuidado com variáveis compartilhadas | C/C++ | Atual |
| covid-sim (C++, cmake, Python, R) | Simulação estocástica | — | — | — | Histórico |

## Receitas e comandos
```python
import random
random.seed(1)
random.randint(1, 100)   # 18, depois 73, depois 98 — sempre igual com a mesma semente
```
[A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um cálculo que vai para uma proposta comercial, ele exigiria testes e resultado reproduzível. [D]
- Se uma simulação der resultados diferentes com os mesmos parâmetros, ele trataria como bug a investigar antes de usar. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** reprodutibilidade, testes, legibilidade, abertura do código e dos dados.
- **Discordo em parte:** o título sugere que o resultado está errado; código feio não prova resultado errado, e a reprodução independente posterior enfraqueceu essa leitura. Use o caso como lição de engenharia, não como prova epidemiológica. [C]
- **Nota:** a fonte técnica citada (blog "Lockdown Sceptics") tinha viés declarado; ele mesmo diz que só aproveita a parte técnica. [A/C]

## Correções
| No original | Correto |
|---|---|
| Autora "Sue Denin" | O pseudônimo era "Sue Denim" |
| "Universidade de Edimburgh/Edinburgh" | Universidade de Edimburgo (Edinburgh) |

## Termos explicados para o PM
- **Determinístico:** sempre o mesmo resultado para a mesma entrada.
- **Semente (seed):** número inicial que fixa a sequência "aleatória" do computador.
- **Monte Carlo / estocástico:** rodar o cenário muitas vezes variando parâmetros ao acaso.
- **Condição de corrida (race condition):** resultado depende de qual thread chega primeiro.
- **Complexidade ciclomática:** quantidade de caminhos possíveis numa função; alta = difícil de testar.

## Ligações
- Akitando #40 - processos e threads (2019): https://akitaonrails.com/2019/02/20/akitando-40-entendendo-back-end-para-iniciantes-em-programacao-parte-1-serie-comecando-aos-40/
- Cartão akitando-080 (números mágicos, estado global)
