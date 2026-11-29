# [Akitando] #23 - The MM-M: O Melhor Livro de Software?

- **Fonte:** https://akitaonrails.com/2018/11/01/akitando-23-the-mm-m-o-melhor-livro-de-software/ · vídeo https://www.youtube.com/watch?v=wcGGklDfHM4
- **Data:** 01/11/2018 · **Tipo:** transcrição Akitando #23
- **Situação em 2026:** Atemporal · resume "O Mítico Homem-Mês" (Brooks, 1975/1995), base de como o Akita gere projetos.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Quase tudo que se vende como "ágil moderno" (equipes pequenas, construção incremental, testes de regressão, builds diários, MVP, integridade de produto) já estava em Brooks; os projetos continuam falhando pelos mesmos motivos: comunicação, organização e excesso de gente.

## Quando a LLM deve consultar este cartão
- Organizar equipe ou dividir um sistema grande.
- Projeto atrasado; tentação de adicionar gente (ou agentes).
- Decidir quem tem a palavra final sobre o produto e o que entra.
- Escolher livros ou fontes para estudar engenharia de software.
- Reescrita de sistema ou "segunda versão".

## Regras práticas
1. Adicionar gente a projeto atrasado atrasa mais: é preciso redividir tarefas, treinar os novos, e os canais de comunicação crescem em n(n−1)/2 (10 pessoas = 45 canais; 15 = 105; 20 = 190). [A]
2. Equipes pequenas (no máximo ~10), multidisciplinares e com líder claro ("equipe cirúrgica"); sistemas grandes se dividem em subsistemas, um por equipe. [A]
3. Comunique-se de todas as formas possíveis; falta de comunicação é a principal causa de fracasso (Torre de Babel). [A]
4. Deixe todo o trabalho visível para todos: revisão pública melhora a qualidade (já era assim no OS/360). [A]
5. Integridade conceitual acima de tudo: melhor omitir funcionalidades do que juntar boas ideias descoordenadas. Alguém (hoje o Product Owner) decide o que entra; produto não é democracia. [A]
6. Arquiteto que não sabe programar não serve; deve conseguir mostrar uma implementação de cada coisa que propõe. [A]
7. Arquitetura serve ao **uso** do sistema, não a si mesma. [A]
8. Planeje jogar a primeira versão fora (de uma vez ou aos poucos) e prepare a gestão para aceitar mudança como regra. [A]
9. Cuidado com o segundo sistema: tende a ser super-projetado. [A]
10. Corrigir um bug tem 20–50% de chance de criar outro; rode a suíte inteira de testes após cada correção. [A]
11. Tenha uma agenda com marcos concretos, específicos e mensuráveis (definição de "pronto"); para cumprir a data, mude equipes, arquitetura ou backlog, não a data. "Um projeto atrasa um ano um dia de cada vez." [A]
12. Construa de forma incremental: primeiro o esqueleto que roda, depois preencha função por função; em todo estágio deve haver um sistema funcionando e testado. [A]
13. Escolha livros que passaram pelo teste do tempo (10, 30, 50 anos); desconfie de livros recentes de autores "celebridades". [A]
14. Não leia Brooks como doutrina; leia como conversa com alguém experiente. Ciência não é dogmática. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Lista de melhores livros sem Brooks no topo não é confiável | Teste do tempo | Atemporal | Sim |
| "Waterfall era tudo que existia antes do ágil" é falácia | Royce (1970) já tinha feedback; Brooks (1995) propõe incremental | Histórico | Sim |
| O jeito dele de trabalhar deriva mais de Brooks que do "Agile moderno" | Experiência desde os anos 80 | Pessoal | Sim (explica outros cartões) |
| Não existe bala de prata | Software não tem uma "Lei de Moore" de produtividade | 1986/1995 | Sim; mesmo com IA, ganhos não são uma ordem de grandeza para todo o trabalho — debate em aberto [C] |
| As alegrias do ofício: fazer, ser útil, quebra-cabeça, aprender sempre, meio maleável | Brooks cap. "Joys of the Craft" | Atemporal | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Livros: MM-M, Peopleware, Pragmatic Programmer, Clean Code | Fundamentos | Estudo | — | — | Atuais (Pragmatic Programmer teve 2ª edição em 2019) [C] |
| Jira, Trello, Slack, Basecamp, GitHub | Exemplos de software de coordenação | — | — | SaaS | Atuais |
| Nightly builds (Microsoft, anos 90) | Antecessor do CI | — | — | — | Evoluiu para CI a cada commit |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser colocar mais pessoas ou mais agentes num projeto atrasado, ele cortaria escopo e reorganizaria, não aumentaria o número. [A/D]
- Se aparecerem muitas ideias boas para o produto, ele manteria uma visão única e cortaria o que não encaixa. [A]
- Se o PM pedir uma arquitetura "grandiosa", ele perguntaria se serve ao uso e se alguém consegue implementá-la. [A]
- Se a pergunta for "o que ler?", ele indicaria clássicos antes de modismos. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** praticamente todo o conteúdo.
- **Concordo em parte:** "livros com menos de 10 anos raramente servem" — bom filtro para fundamentos, ruim para tecnologia específica (ex.: documentação de ferramentas atuais). [C]
- **Complemento PM + LLM:** a integridade conceitual é exatamente o papel do PM; a LLM deve recusar "juntar tudo" e propor cortes. [C]

## Correções
| No original | Correto |
|---|---|
| "MVP ou Most Viable Product" | **Minimum** Viable Product; termo de Frank Robinson (2001), popularizado por Eric Ries (*The Lean Startup*, 2011) |
| "No Silver Bullet" é paper "de 1995" | O ensaio é de **1986**; foi incluído na edição de aniversário de 1995 |
| Lei de Moore: "poder de processamento dobraria a cada 12 a 18 meses" | Moore falou do número de transistores, dobrando a cada ~2 anos (revisão de 1975); os "18 meses" vêm de uma estimativa de desempenho atribuída a David House |
| "Fred Brook's" | Fred Brooks |
| "Nicklaus Wirth" | Niklaus Wirth |

## Termos explicados para o PM
- **Pessoa-mês (man-month):** trabalho de uma pessoa em um mês; o erro é achar que pessoas e meses são intercambiáveis.
- **Integridade conceitual:** o sistema parecer feito por uma só cabeça, coerente.
- **Equipe cirúrgica:** equipe pequena com um líder que decide e especialistas de apoio.
- **Encapsulamento (Parnas):** esconder os detalhes internos de uma parte do sistema e expor só o necessário.
- **Build noturno / CI:** compilar e testar automaticamente a versão mais recente.

## Ligações
- A Economia do Desenvolvimento de Software (2017): https://akitaonrails.com/2017/06/22/a-economia-do-desenvolvimento-de-software/
- Akitando #11 - Projetos: Aprendendo a Priorizar (2018): https://akitaonrails.com/2018/09/18/akitando-11-projetos-aprendendo-a-priorizar/
- Akitando #24 e #25 - Sua Linguagem É Especial? (2018): https://akitaonrails.com/2018/11/06/akitando-24-sua-linguagem-e-especial-parte-1-em-2001/
- Akitando #51 - Esqueça Metodologias "Ágeis" (2019): https://akitaonrails.com/2019/06/18/akitando-51-esqueca-metodologias-ageis-rated-r/
