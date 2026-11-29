# [Akitando] #106 - Recomendação de Livros - Introdução à Design Emergente

- **Fonte:** https://akitaonrails.com/2021/10/11/akitando-106-recomendacao-de-livros-introducao-a-design-emergente/
- **Data:** 11/10/2021 · **Tipo:** transcrição Akitando #106
- **Situação em 2026:** Atemporal · lista de livros clássicos e a tese de que o design emerge do código; algumas edições citadas já têm versões novas.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Livros de ciência da computação (algoritmos, compiladores) envelhecem bem e devem ser lidos aos poucos ao longo de uma década; livros de engenharia de software envelhecem mais rápido — e a lição central deles é que o código é o design, que emerge e é refatorado, em vez de ser desenhado inteiro antes.

## Quando a LLM deve consultar este cartão
- O PM pede indicação de leitura para entender programação.
- Alguém quer desenhar o sistema inteiro em UML/documentos antes de codar.
- Uso de padrões de projeto (Design Patterns) e DDD de forma exagerada.
- Decidir nomes de entidades e fronteiras entre partes do sistema.

## Regras práticas
1. Nenhum livro é obrigatório nem completo; leia aos poucos e releia depois de projetos reais. [A]
2. Estude algoritmos e estruturas de dados (Cormen, Wirth; Knuth como referência profunda): frameworks escondem o que há por baixo e isso cobra seu preço em otimização, memória e segurança. [A]
3. Não desenhe o software inteiro em papel antes (RUP/UML pesado); o código é o design: comece com um design mínimo, construa, aprenda e refatore. [A]
4. Refatorar = mudar a estrutura interna sem mudar o comportamento externo, de forma disciplinada (com testes). [A]
5. Código que roda mas é sujo e difícil de manter é lixo; escreva código limpo: bons nomes, funções curtas, tratamento de erros, fronteiras claras. [A]
6. Design Patterns é um catálogo de repetições com nomes, para vocabulário comum — não manual de arquitetura nem "padrão oficial" (pattern ≠ standard). [A]
7. DDD dá vocabulário (linguagem ubíqua, bounded contexts, aggregates): use o mesmo nome para a mesma coisa entre usuários e código, e trate fronteiras entre subsistemas. [A]
8. Entenda o mínimo de negócio: software bom resolve problema real; comece por MVP e evite o "segundo sistema" perfeito. [A]
9. Para saber o que é ágil, leia os autores originais (Fowler, Beck, Martin, Thomas, Hunt), não derivados. [A]
10. Não invente sua linguagem por gosto de sintaxe; estude design de linguagens e compiladores primeiro. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Se for ler um só livro de processo: *Extreme Programming Explained* (Beck) | Base do ágil real | Atemporal | Sim |
| Mínimo para ser bom profissional: código limpo como Bob Martin ensina | Profissionalismo | 2021 | Sim, com bom senso (há críticas a regras extremas do livro) [C] |
| Elixir/Erlang é, para ele, mais orientado a objetos que funcional | Processos trocando mensagens (Alan Kay) | Opinião | Opinião técnica |
| Em 2021 quase ninguém deveria usar UML/RUP pesado | Burocracia | 2021 | Sim; UML sobrevive como notação de rascunho |
| A única coisa de Chomsky que importa ler é teoria de linguagens formais | Gramáticas livres de contexto | Opinião | — |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Cormen et al., *Introduction to Algorithms* | Algoritmos | Base | — | — | 4ª edição (2022) [C] |
| Wirth, *Algoritmos e Estruturas de Dados* | Introdução simples | Começo | — | — | Clássico |
| Knuth, *The Art of Computer Programming* | Referência profunda | Consulta | Primeira leitura | — | Volume 4B saiu em 2022; segue incompleta [C] |
| "Livro do Dragão" (compiladores), Lex/Flex, LLVM | Compiladores | Criar linguagem | — | — | Atuais |
| Stroustrup, *Design and Evolution of C++* | Design de linguagem | Curiosidade | — | — | Clássico |
| Booch, UML, *Unified Process*, *UML Distilled* (Fowler) | Modelagem OO | Vocabulário | Processo pesado | — | Histórico/vocabulário |
| *Refactoring* (Fowler), *XP Explained* (Beck), *Clean Code*/*Clean Coder* (Martin), *Pragmatic Programmer* | Engenharia | Base | — | — | Atuais (2ª ed. de Refactoring 2018 e Pragmatic 2019) [C] |
| *Design Patterns* (GoF), *DDD* (Evans), *The Lean Startup* (Ries) | Vocabulário e produto | Referência | Como receita | — | Atuais |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um documento completo do sistema antes de começar, ele faria um design mínimo e deixaria o resto emergir do código em uso. [A]
- Se alguém propuser "vamos aplicar os padrões X, Y, Z" de saída, ele perguntaria qual problema concreto pede isso. [A/D]
- Se o PM chamar a mesma coisa por nomes diferentes, ele unificaria o vocabulário (linguagem ubíqua). [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** design emergente, refatoração com testes, catálogos como vocabulário, fundamentos de algoritmos.
- **Complemento:** com LLMs gerando código, a disciplina de refatorar e manter código limpo fica ainda mais importante, porque o volume de código cresce rápido. [C]

## Correções
| No original | Correto |
|---|---|
| Cormen e coautores "escreveram o deles em 2009" | A 1ª edição é de **1990**; 2009 é a 3ª edição |

## Termos explicados para o PM
- **Design emergente:** a estrutura do sistema surge e melhora conforme ele é construído e usado.
- **Refatoração:** reorganizar o código sem mudar o que ele faz.
- **Design pattern:** solução recorrente com nome (ex.: Adapter, Singleton).
- **Linguagem ubíqua / bounded context:** mesmo vocabulário entre negócio e código / fronteira onde um modelo vale.
- **UML / RUP:** notação de diagramas / processo pesado de desenvolvimento dos anos 90.

## Ligações
- Akitando #23 - The MM-M (2018): https://akitaonrails.com/2018/11/01/akitando-23-the-mm-m-o-melhor-livro-de-software/
- Akitando #51 - Esqueça Metodologias "Ágeis" (2019): https://akitaonrails.com/2019/06/18/akitando-51-esqueca-metodologias-ageis-rated-r/
- Akitando #104 - Empreendendo do Jeito Errado (2021): https://akitaonrails.com/2021/09/28/akitando-104-rant-empreendendo-com-software-do-jeito-errado/
- Estimativas São Promessas ("o código é a planta", 2017): https://akitaonrails.com/2017/06/26/estimativas-sao-promessas-uma-metafora-melhor/
