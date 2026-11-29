# Off Topic: Um Desabafo

- **Fonte:** https://akitaonrails.com/2007/03/14/off-topic-um-desabafo/
- **Data:** 14/03/2007 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · a crítica a escolher tecnologia pelo salário e a defesa do estudo contínuo continuam sendo o eixo do discurso do Akita; os dados de mercado citados são de 2006.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
A maior parte do trabalho de programação é "cadastro" (CRUD), e quem quer sair disso precisa aprender antes de precisar, entender o "encanamento" e contribuir com open source, não trocar de emprego ou perguntar qual linguagem paga mais.

## Quando a LLM deve consultar este cartão
- O PM pergunta "qual linguagem/ferramenta devo aprender para ganhar mais?".
- Discutir plano de estudos ou carreira do PM.
- Projetar integração entre sistemas em que uma operação depende de outra (venda → ativação).
- Decidir se vale fazer curso/certificação ou estudar por conta própria.

## Regras práticas
1. Quando o PM pedir "qual tecnologia dá mais dinheiro", reformule a pergunta: escolha pelo que ensina conceitos duráveis, não pelo salário do momento, porque o ciclo de tecnologia é curto e a ferramenta do curso já sai obsoleta. [A]
2. Quando dois sistemas precisam ficar consistentes (ex.: venda feita → equipamento ativado), projete salvaguardas explícitas (transação atômica, two-phase commit ou mecanismo de compensação e reconciliação), porque sem isso o erro vira trabalho manual permanente em planilhas. [A caso · D regra]
3. Aprenda antes de precisar: deixar para aprender dentro do projeto é tarde e gera produto ruim em produção, que mancha a reputação. [A]
4. Inove dentro do próprio projeto sem arriscar prazo e custo: sempre há um jeito melhor de fazer a mesma coisa. Não traga novidades demais de uma vez. [A]
5. Para crescer tecnicamente, participe de projetos open source: usa-se de graça, aprende-se com uma base sólida e contribui-se de volta. [A]
6. Prefira material original em inglês a cursos e livros traduzidos, que chegam desatualizados. [A] (Não vale tanto em 2026: há muito material bom em português, inclusive o do próprio Akita. [C])

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| A maioria dos projetos é "cadastro" | Herança do Processamento de Dados; web só trocou VB por browser | Brasil, 2007 | Sim; em 2026 boa parte dos CRUDs é gerada por frameworks e LLMs [C] |
| Integração de sistemas e análise de grandes volumes de dados serão as demandas que mais crescem | Exigem conhecer dezenas de conceitos | 2007 | Sim, acertou (big data, APIs, dados) [C] |
| Certificação só pela linha no currículo vale nada | Mérito vem do que se sabe | 2007 | Em grande parte sim |
| Reclamar é preguiça mental | Esconde o problema real, que é a própria estagnação | Ensaio pessoal | Opinião; tom duro característico |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| dBase, Clipper | Cadastros dos anos 80 | — | — | DOS | Obsoleto |
| Struts, Spring, Rails, Symfony | Frameworks web | Citados como "todos fazem cadastro" | — | Servidor | Struts obsoleto; Spring, Rails, Symfony vivos |
| Two-phase commit | Garantir atomicidade entre sistemas | Quando dois recursos precisam confirmar juntos | [C] Em microsserviços modernos prefere-se saga/outbox | Qualquer | Conceito atual |
| Túnel SSH dinâmico | Navegar com segurança em rede de terceiros | Rede não confiável | — | Linux/macOS/Windows | Atual (VPN também serve) [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "qual linguagem aprender para o mercado", ele responderia que a pergunta está errada: aprenda fundamentos e várias tecnologias, por gosto e antecipação. [A]
- Se o PM propuser integrar dois sistemas "simplesmente chamando um do outro", ele exigiria tratamento de falha e garantia de consistência. [D]
- Se o PM quiser trocar de projeto para "aprender coisas novas", ele diria que o próximo provavelmente é mais um cadastro; aprenda por conta própria. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** estudo contínuo, entender o "encanamento" e cuidar da consistência entre sistemas.
- **Concordo em parte:** "esqueça material traduzido": hoje há bom conteúdo em português; inglês continua sendo vantagem.
- **Discordo / alternativa:** o tom de que gostar exige estudar fora do expediente pode levar a esgotamento; o próprio Akita, no Akitando #8 (2018), critica o "procure o que ama". Alternativa: estudo regular e sustentável, com objetivo claro.

## Termos explicados para o PM
- **Cadastro (CRUD):** telas para criar, ler, atualizar e apagar registros. A maior parte dos sistemas corporativos.
- **Two-phase commit:** protocolo em que dois sistemas só confirmam uma operação se ambos puderem; senão, ambos desfazem.
- **Transação atômica:** tudo ou nada; não existe meio feito.

## Ligações
- Off Topic: Seja Arrogante! · https://akitaonrails.com/2007/04/14/off-topic-seja-arrogante/
- [Akitando] #8 - Procure o que você Ama ... SÓ QUE NÃO! · https://akitaonrails.com/2018/09/06/akitando-8-procure-o-que-voce-ama-so-que-nao/
