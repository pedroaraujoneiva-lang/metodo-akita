# Notícias Quânticas: Majorana 2 e entendendo Shor

- **Fonte:** https://akitaonrails.com/2026/07/12/noticias-quanticas-majorana-2-e-entendendo-shor/
- **Data:** 12/07/2026 · **Tipo:** ensaio (notícia comentada + explicação técnica)
- **Situação em 2026:** Atual · post de julho de 2026; a explicação de Shor é atemporal, a avaliação do Majorana 2 é recente e depende de revisão por pares que ainda não havia saído (eventos posteriores a junho de 2026 eu não consigo confirmar).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Computador quântico é acelerador para problemas com estrutura matemática explorável (como a busca de período do algoritmo de Shor), não uma máquina universal melhor; e anúncios corporativos como o Majorana 2 devem ser lidos pelo que o paper demonstra, não pelo press release.

## Quando a LLM deve consultar este cartão
- PM pergunta se deve "se preparar" para computação quântica ou usar quântico em algum projeto.
- Avaliar notícias e press releases de tecnologia (hype vs evidência).
- Explicar por que RSA está ameaçado no longo prazo e por que existe criptografia pós-quântica.
- Decidir que problemas teriam ganho quântico (quase nenhum dos de um sistema comum).

## Regras práticas
1. Para avaliar um anúncio científico, leia o paper e pergunte: o que foi medido de fato, há revisão por pares, há reprodução em vários dispositivos, o histórico do grupo é limpo? [A]
2. Desconfie de cronogramas encurtados apoiados em resultados que não demonstram a peça básica (aqui: nem um qubit). Isso é marketing. [A]
3. Não espere ganho quântico em ordenação, aritmética, grafos comuns ou no "dia a dia" de software; o clássico é mais rápido, barato e confiável. [A]
4. Ganho quântico existe onde há estrutura explorável: Shor (fatoração via período), Grover (busca com ganho quadrático), estimação de fase, simulação de moléculas e materiais (a aplicação mais promissora). [A]
5. Medir um sistema quântico devolve um só valor; a vantagem vem de interferência que cancela respostas erradas, não de "ler todas as respostas de uma vez". [A]
6. Projetos de software comuns não precisam de computação quântica no curto prazo; acompanhe com curiosidade e ceticismo. [A]
7. A ameaça a RSA é a razão da criptografia pós-quântica; ver o cartão do post de agosto de 2026 para o que fazer. [A / D ligação]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Majorana 2 avança na engenharia de materiais, mas não prova qubit topológico | Sem medição X, sem prova de estado topológico, sem portas, sem peer review, um único fio | Jul/2026 | Precisa conferir desdobramentos após junho de 2026 [C] |
| Encurtar o prazo de 2033 para 2029 é marketing | Resultado não demonstra nem um qubit | Jul/2026 | Opinião fundamentada |
| Quântico é acelerador nichado, não máquina universal melhor | BQP contém P, mas rodar não é acelerar | Atemporal | Sim |
| Primeiras aplicações reais serão em química e materiais, em laboratório | Espaço de Hilbert natural do problema | 2026 | Sim (consenso da área) [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Microsoft Majorana 1 / Majorana 2 | Chips quânticos topológicos | Pesquisa | Qualquer produto | Laboratório | Experimental, contestado |
| Algoritmo de Shor (1994) | Fatorar inteiros / logaritmo discreto | Quebraria RSA/ECC com hardware grande | — | Computador quântico tolerante a falhas | Teórico, sem hardware suficiente |
| QFT, QPE | Transformada de Fourier quântica, estimação de fase | Problemas periódicos | — | — | Teoria |
| Grover | Busca não estruturada (√N) | — | — | — | Teoria |
| HHL | Sistemas lineares | — | — | — | Teoria |
| RSA | Criptografia de chave pública | Hoje ainda é seguro classicamente | Dados que precisam ficar secretos por décadas [C] | — | Em transição para pós-quântico |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "vamos usar computação quântica?", ele diria que não há caso para software comum hoje. [A/D]
- Se o PM trouxer uma manchete bombástica de tecnologia, ele leria o paper e as críticas de especialistas antes de concluir. [A]
- Se o PM perguntar o que ameaça a criptografia, ele explicaria Shor e apontaria para migração pós-quântica, sem pânico. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a explicação de Shor (fatoração → período → QFT) e a tese "acelerador com estrutura, não máquina universal". É a leitura correta e consensual.
- **Concordo:** o ceticismo metódico com o programa topológico da Microsoft, dado o histórico de retratações (2021, 2022) e as críticas ao Majorana 1.
- **Concordo em parte:** "Shor contra RSA exige milhões de qubits físicos". Estimativas de 2025 (Gidney) baixaram para menos de um milhão de qubits ruidosos para RSA-2048 em cerca de uma semana; a ordem de grandeza continua muito longe do hardware atual, então a conclusão dele se mantém. [C]
- **Limite:** os fatos do Majorana 2 (2 de junho de 2026, 22 s de paridade, troca de alumínio por chumbo) são posteriores ao que eu sei com segurança; trate-os como relato do Akita.

## Termos explicados para o PM
- **Qubit:** unidade de informação quântica; pode estar em superposição de 0 e 1.
- **Superposição / interferência:** vários estados ao mesmo tempo; somá-los de jeito que os errados se anulem.
- **Qubit topológico:** aposta da Microsoft num qubit naturalmente protegido contra erros (ainda não demonstrado).
- **Período de uma função:** de quantos em quantos passos os valores se repetem.
- **Transformada de Fourier:** técnica que acha frequências (repetições) num sinal.
- **Peer review:** revisão do trabalho por outros cientistas antes de publicar.
- **Criptografia pós-quântica:** novos algoritmos que computadores quânticos não quebram.

## Ligações
- O que significa o Paper do Google sobre Vulnerabilidade Quântica (ago/2026): https://akitaonrails.com/2026/08/16/o-que-significa-o-paper-do-google-sobre-vulnerabilidade-quantica/
- [Akitando] #66 - Entendendo Supremacia Quântica (2019, citado): https://akitaonrails.com/2019/11/06/akitando-66-entendendo-supremacia-quantica/
