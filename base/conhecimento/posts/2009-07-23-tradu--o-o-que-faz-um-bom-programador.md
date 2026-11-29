# [Tradução] O que faz um bom programador?

- **Fonte:** https://akitaonrails.com/2009/07/23/tradu--o-o-que-faz-um-bom-programador/
- **Data:** 23/07/2009 · **Tipo:** tradução de dois artigos (techfounder.net e blogoscoped)
- **Situação em 2026:** Atemporal · a ordem de prioridades (usabilidade > manutenção > segurança > desempenho > linhas de código) e a postura de "perguntar o óbvio" ao depurar continuam corretas.
- **Marcação:** [A] o Akita endossa ao traduzir · [D] deduzido · [C] complemento seu

## Em uma frase
Bom programador pensa analiticamente, prioriza o que serve ao usuário e a manutenção, termina as coisas do jeito certo, assume erros, é "preguiçoso" (automatiza e evita repetição) e "idiota" (não presume, pergunta o óbvio).

## Quando a LLM deve consultar este cartão
- Decidir prioridades de qualidade num projeto.
- Depurar um problema relatado pelo usuário.
- Avaliar candidatos ou fornecedores.

## Regras práticas
1. Ordem padrão de prioridades: usabilidade (resolver o problema do usuário) > manutenibilidade > segurança (varia conforme a aplicação) > desempenho > quantidade de linhas. Linhas de código nunca são objetivo. [A]
2. Desempenho deve ser "bom o suficiente"; meça antes de otimizar, exceto armadilhas conhecidas (ex.: consulta ao banco dentro de laço longo). [A]
3. Termine as coisas; entregar vale mais que brilhar na teoria. Mas termine do jeito certo: pague a dívida técnica e refatore continuamente. [A]
4. Assuma seus erros e respeite prazos; deixe o ego de lado pelo projeto. [A]
5. Seja "preguiçoso": automatize o repetitivo e evite redundância; e não seja preguiçoso para aprender as ferramentas que permitem isso. [A]
6. Ao depurar, seja "idiota": não aceite as premissas de quem relata o problema; ouça só os fatos e faça as perguntas mais simples (está no arquivo certo? as imagens estão ligadas no navegador?). [A]
7. Na dúvida entre compilador e você, o erro é seu (exceto codificação de caracteres). [A]
8. Entre agir sem pensar e planejar sem agir, fique no meio: decidir errado 1 em 10 é melhor que não decidir metade das vezes. [A]
9. Escolha de tecnologia pesa menos que as habilidades disponíveis no time. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Qualidades pessoais importam mais que linguagem, curso ou livro | Introdução dele | 2009 | Sim |
| (Texto traduzido) Paixão não é requisito; dá para ser excelente das 9 às 17 | — | 2009 | Sim; contrasta com o "sem limite de horário" do post NNPP [C] |

## Tecnologias, ferramentas e linguagens citadas
Nenhuma específica (exemplo com Internet Explorer 6, obsoleto).

## Como o Akita decidiria (heurísticas)
- Se o PM relatar "o sistema quebrou depois da atualização", a LLM deve checar fatos básicos antes de supor a causa. [A/D]
- Se houver conflito entre deixar o código menor e mais legível, ganha legibilidade. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** prioridades e postura de depuração.
- **Concordo em parte:** segurança "no meio" — em 2026, com dados pessoais (LGPD) e ataques automatizados, segurança básica (autenticação, validação, dependências atualizadas) é requisito mínimo, não item negociável. [C]

## Termos explicados para o PM
- **LOC:** linhas de código.
- **Manutenibilidade:** facilidade de mudar o sistema depois.
- **Usabilidade:** quão bem o software resolve a necessidade de quem usa.

## Ligações
- Tradução: Regras de Otimização — https://akitaonrails.com/2008/07/21/tradu-o-regras-de-otimiza-o/
- [Off-Topic] O Programador Humilde, por Edsger W. Dijkstra — https://akitaonrails.com/2010/04/12/off-topic-o-programador-humilde-por-edsger-w-dijkstra/
