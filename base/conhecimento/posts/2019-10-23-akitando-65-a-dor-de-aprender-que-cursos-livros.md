# [Akitando] #65 - A Dor de Aprender | Que Cursos/Livros?

- **Fonte:** https://akitaonrails.com/2019/10/23/akitando-65-a-dor-de-aprender-que-cursos-livros/ · vídeo https://www.youtube.com/watch?v=HEaIsKm-pao
- **Data:** 23/10/2019 · **Tipo:** transcrição Akitando #65
- **Situação em 2026:** Atemporal · método de aprendizado por prática e tolerância à frustração; com LLMs em 2026, "copiar código" ficou fácil demais, o que torna ainda mais importante entender o que se copia.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Programação é profissão de prática: aprende-se errando muito sem vergonha, lendo e copiando muito código alheio até reconhecer padrões, com foco total; o único conteúdo que exige estudo formal é Algoritmos e Estruturas de Dados, e Design Patterns só fazem sentido depois de muita prática.

## Quando a LLM deve consultar este cartão
- O PM pergunta como estudar, que curso/livro fazer, ou se sente travado.
- A LLM vai explicar um conceito ao PM e precisa escolher entre "receita" e "porquê".
- Decidir se aplica um design pattern (Repository, Visitor etc.) num código.

## Regras práticas
1. Diante de um passo que falha, investigue o porquê (volte, repita, pesquise, pergunte) em vez de esperar que alguém conserte o procedimento. [A]
2. Cursos e livros servem para o básico do ambiente (editor, rodar código); não substituem prática nem mostram o mundo real. Qualquer curso introdutório serve; não fique trocando de curso. [A]
3. Leia e copie muito código de outros (GitHub) para ganhar "memória muscular" e reconhecer padrões de estrutura, nomes e estética. [A]
4. No começo, não se preocupe com objetivo do projeto; os objetivos surgem quando você sabe o que cada trecho faz. [A]
5. Estude obrigatoriamente Algoritmos e Estruturas de Dados (listas, tuplas, strings imutáveis × buffers, int × float × double, ordenação, hash, bloom filters, consistent hashing); é a base de tudo e exige estudo formal. [A]
6. Não estude Design Patterns nem arquitetura antes da base; patterns são nomes para soluções recorrentes que você reconhece depois de muita prática, não regras. [A]
7. Patterns são ferramentas para problemas específicos; não aplique todos; muitos são sintoma de limitação da linguagem (boilerplate). [A]
8. Proteja o foco: celular em "não perturbe", redes sociais desligadas, blocos longos sem interrupção. [A]
9. Aprender é brigar contra si mesmo e desaprender instintos errados (exemplo do uniciclo: é preciso subir já em movimento). [A]
10. Com boa base, aprender linguagem ou framework novo deve ser rápido (ele levou ~30 dias em Elixir, Crystal e Rust). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Ele lê pouco livro técnico e nunca fez curso de programação "de verdade" | Aprendeu praticando | 2019 | Pessoal |
| GoF ajuda "muito pouco a quase nada" para iniciantes | Patterns vêm da experiência | 2019 | Sim |
| Discussão ActiveRecord × Repository é velha (2003) e sem consenso | Patterns resolvem situações diferentes | 2019 | Sim |
| C ou Pascal eram bons para começar porque obrigavam a entender dados | Linguagens modernas escondem | 2019 | Em parte; para iniciante hoje, Python + estudo de estruturas de dados também funciona [C] |
| Hacker = curioso que também busca a resposta | Definição original | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| GitHub | Ler código real | Sempre | — | Web | Atual |
| Design Patterns (GoF), DDD, PoEAA | Vocabulário de design | Depois de prática | Como receita | — | Atuais |
| Active Record, Repository, DAO, Data Mapper | Acesso a dados | Conforme o framework | Misturar sem motivo | — | Atuais |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "um curso para aprender", ele diria que qualquer um serve para o básico e que o resto é prática diária. [A]
- Se a LLM propuser introduzir um pattern (ex.: Repository) num app Rails simples, ele questionaria: qual problema concreto isso resolve aqui? [D]
- Ao explicar algo ao PM, ele priorizaria o "porquê" e não só o passo a passo. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** prática, tolerância a erro, base em estruturas de dados, patterns depois.
- **Concordo em parte:** "estude sozinho, grupos são muleta" é preferência pessoal dele; para muita gente, mentoria e revisão de código aceleram. [C]
- **Discordo / alternativa:** com assistentes de IA, "copiar código" deve vir junto de explicar linha por linha o que faz; senão vira o "colorir por números" que ele critica. [C]

## Correções
| No original | Correto |
|---|---|
| Livro "A Language Pattern" de Christopher Alexander | O título é "A Pattern Language" (1977) [C] |

## Termos explicados para o PM
- **Autodidata:** quem aprende por conta própria, investigando quando algo dá errado.
- **Design pattern:** nome para uma solução que se repete em muitos programas (como "porta" na arquitetura).
- **Estruturas de dados:** formas de organizar dados na memória (lista, árvore, tabela hash) que tornam certas operações rápidas.
- **Boilerplate:** código repetitivo obrigatório.

## Ligações
- [Off-Topic] Carreira em Programação - Codificar não é Programar: https://akitaonrails.com/2014/05/02/off-topic-carreira-em-programacao-codificar-nao-e-programar/
- Akitando #37 - A Dimensão do TEMPO: https://akitaonrails.com/2019/01/30/akitando-37-a-dimensao-do-tempo-para-iniciantes-em-programacao-serie-comecando-aos-40/
- Akitando #61 - Meus Primeiros 5 Anos: https://akitaonrails.com/2019/09/12/akitando-61-meus-primeiros-5-anos-1990-1995/
- [Casa do Código] Introdução à Computação (resenha): https://akitaonrails.com/2015/06/27/casa-do-codigo-livro-introducao-a-computacao-da-logica-aos-jogos-com-ruby/
