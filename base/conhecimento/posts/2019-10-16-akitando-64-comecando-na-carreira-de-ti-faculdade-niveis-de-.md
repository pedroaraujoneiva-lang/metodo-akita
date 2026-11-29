# [Akitando] #64 - Começando na Carreira de TI | Faculdade? Níveis de Experiência?

- **Fonte:** https://akitaonrails.com/2019/10/16/akitando-64-comecando-na-carreira-de-ti-faculdade-niveis-de-experiencia/
- **Data:** 16/10/2019 · **Tipo:** transcrição Akitando #64
- **Situação em 2026:** Atemporal · carreira, níveis, revisão de código; números de salário e exemplos de tecnologia (Objective-C) são de 2019.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Cursos dão a base (ciência, engenharia ou análise), mas carreira é prática: júnior, pleno e sênior entregam qualidade parecida em tempos diferentes; sênior é quem toma decisões e assume o ônus, orienta outros ("escala na horizontal"); e toda empresa deve começar institucionalizando revisão de código.

## Quando a LLM deve consultar este cartão
- Um iniciante pergunta sobre curso, estágio, carreira, nível.
- Definir regras de revisão de código no projeto.
- Avaliar o trabalho da LLM ou de um programador contratado.
- Decidir o que estudar a seguir (curva de adoção).

## Regras práticas
1. Escolha matérias que resistem ao tempo (cálculo, estatística, compiladores, sistemas operacionais); quanto mais específica e de alto nível a matéria, mais rápido envelhece. [A]
2. Ao terminar a faculdade você ainda não está pronto; são anos de prática. [A]
3. Faça estágio nos dois últimos anos do curso, se possível. [A]
4. Júnior: priorize estar perto de pessoas experientes e ter quem critique seu trabalho, mais que salário (salvo se não dá para viver). [A]
5. Confiança se constrói com entregas consistentes e se perde com um erro; mantenha a qualidade (testes) mesmo quando ninguém vê — é isso que vira reputação. [A]
6. Cuidado com Dunning-Kruger no meio da carreira: você é bom em poucas coisas e ruim em muitas; continue pegando tarefas desafiadoras. [A]
7. Ignore elogios; valorize críticas, que corrigem sua autoavaliação. [A]
8. Sênior = toma a decisão certa na hora certa, sem precisar ser pedido, e assume a responsabilidade; sabe delegar e orientar. [A]
9. O "10x" mais comum é o sênior que eleva júniors, eliminando para eles as opções que já sabe que não funcionam. [A]
10. Regra nº 1 para qualquer empresa: nenhum código sem revisão; quem escreveu não faz o merge na principal. [A]
11. Evite os antipadrões: o "cavaleiro solitário" que não aceita crítica e o procrastinador que se esconde no caos e sobe por falar bem. [A]
12. Carreira como carteira de investimentos: seja pelo menos pleno numa tecnologia em ascensão e experimente algumas no início da curva; reveja a cada ~5 anos. [A]
13. Valor é definido pelo mercado e negociado; o que você acha que vale é o preço inicial. [A]
14. Não terceirize decisões, inclusive a de avaliar a si mesmo. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Engenharia da Computação ≈ elétrica; Ciência da Computação ≈ matemática aplicada; Sistemas de Informação ≈ processamento de dados; Engenharia de Software é estranha como "engenharia" | Software não tem física | 2019 | Opinião útil para entender os cursos [D] |
| Para longo prazo: ciências > engenharias; bacharel > tecnólogo | Matérias duram mais | 2019 | Opinião; não há correlação garantida com sucesso (ele diz) |
| Autodidata tende a virar "programador analista" por falta de fundação formal | Desconhece a fundação | 2019 | Plausível |
| No Brasil vendem júnior como pleno e pleno como sênior; o sênior daqui é pleno nos EUA | Mercado | 2019 | Generalização |
| Microempresas: 4 em 5 fecham em 5 anos | Estatística citada sem fonte | 2019 | Conferir fonte [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Revisão de código (pull request) | Qualidade e aprendizado | Sempre | — | GitHub/GitLab | Atual |
| Objective-C (exemplo de curva de adoção) | iOS | — | — | — | Substituído por Swift [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "devo trocar de curso ou largar a faculdade?", ele explicaria trocas e diria que a escolha é dele, mas que fundamentos duram mais. [A]
- Se o PM quiser que a LLM faça merge sozinha, ele exigiria revisão por outra parte (o PM, testes, outra verificação) antes de juntar à principal. [A/D]
- Se o PM avaliar um programador, ele olharia consistência de entregas e capacidade de decidir, não eloquência. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** prática acima de diploma; revisão obrigatória; sênior como decisor e mentor; curva de adoção.
- **Concordo em parte:** "júnior, pleno e sênior entregam a mesma qualidade, só em tempos diferentes" — vale com revisão; sem ela (ele mesmo admite) a qualidade do júnior cai. [A/C]
- **Para o PM:** como PM com LLM, você exerce o papel de "sênior que orienta": dá direção, revisa resultado, decide. [C]

## Correções
| No original | Correto |
|---|---|
| O termo Dunning-Kruger "foi cunhado só por volta de 2011" | O estudo de Dunning e Kruger é de **1999**; a popularização em blogs é que veio depois |

## Termos explicados para o PM
- **Júnior / pleno / sênior:** pouca experiência observável / experiência em vários problemas / confiável para decidir e orientar.
- **Tech lead:** sênior que programa e coordena tecnicamente a equipe.
- **Dunning-Kruger:** quem sabe pouco tende a superestimar o que sabe.
- **Síndrome do impostor:** achar que não merece o lugar apesar de competente.
- **Go Horse:** apelido para programar sem cuidado, "na raça".
- **Curva de adoção (curva em S):** início lento, explosão, saturação.

## Ligações
- Akitando #38 - Conhecimentos Básicos (2019): https://akitaonrails.com/2019/02/06/akitando-38-conhecimentos-basicos-para-iniciantes-em-programacao-serie-comecando-aos-40/
- Akitando #24 - Sua Linguagem É Especial? (curva de adoção, 2018): https://akitaonrails.com/2018/11/06/akitando-24-sua-linguagem-e-especial-parte-1-em-2001/
- Akitando #57 - Organizações (2019): https://akitaonrails.com/2019/07/31/akitando-57-o-guia-definitivo-de-organizacoes-desconstruindo-o-modelo-spotify-rated-r/
- Akitando #72 - Programação NÃO É Fácil (2020): https://akitaonrails.com/2020/02/19/akitando-72-rant-programacao-nao-e-facil/
