# Quick and Clean

- **Fonte:** https://akitaonrails.com/2007/02/21/quick-and-clean/
- **Data:** 21/02/2007 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · o alerta de que framework fácil não protege de programador despreparado (N+1, cache, SQL) vale igual hoje, inclusive para código gerado por IA.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Ruby e Rails são simples para quem já é bom programador; sem entender SQL, HTTP, ORM e cache, o "fácil" vira desastre, e só estudo contínuo permite ser rápido e limpo ao mesmo tempo.

## Quando a LLM deve consultar este cartão
- Escrever consultas com ORM (Active Record) que percorrem listas: risco de N+1.
- Onde colocar regra de negócio num app Rails (model × controller).
- Quando o PM acha que "framework fácil = qualquer um faz".

## Regras práticas
1. Ao percorrer uma lista de registros e acessar associações, carregue as associações juntas (no Rails atual `includes`/`preload`; em 2007 era `:include`) para evitar N+1 consultas. [A, nome atual C]
2. Use ORM sabendo qual SQL ele gera; se não sabe o que é um LEFT OUTER JOIN, estude antes de otimizar. [A]
3. Páginas com muitas pequenas consultas dinâmicas precisam de cache; conheça as técnicas de cache do framework. [A]
4. Regra de negócio, SQL e operações de banco ficam nos models; controllers seguem REST e simulam CRUD. Tabelas de relação muitos-para-muitos podem virar models próprios. [A]
5. Aprenda o "por quê" (HTTP, SQL, MVC) e não só o passo a passo da ferramenta. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Rails não protege a app de um mau programador | Chad Fowler viu código ruim de novatos | 2007 | Sim |
| Java e C# foram pensadas com proteções para evitar erros banais; Ruby, Python, Haskell, OCaml para quem sabe o que faz | Compilador pega erros triviais de tipo | 2007 | Em parte (ver crítica) |
| Quick'n clean é possível, mas exige estudo e treino | Experiência se adquire com esforço | 2007 | Sim |
| Não existe curso relâmpago que substitua estudo | Grandes programadores investiram tempo | 2007 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby on Rails | Web apps | Time que já domina web, SQL e HTTP | Time sem base, achando que é atalho | Linux/macOS [C] | Ativo (Rails 8) [C] |
| Active Record / Hibernate | ORM: esconder SQL | CRUD comum | Sem saber o SQL gerado | Qualquer | Atual |
| Java, C# | Linguagens com compilador que pega erros triviais | Times grandes com muitos júniores [D] | — | JVM / .NET | Ativas |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser contratar júniores baratos "porque Rails é fácil", ele alertaria que o custo aparece no médio prazo (desempenho, manutenção). [D]
- Se uma tela lista registros com dados relacionados, a LLM deve checar N+1 antes de entregar. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** N+1, cache e fundamentos. Ferramentas como Bullet ou o `strict_loading` do Rails ajudam a detectar N+1 [C].
- **Concordo em parte:** "Java para programadores idiotas" é provocação; tipos estáticos ajudam também profissionais experientes em sistemas grandes. E linguagens dinâmicas ganharam tipagem opcional.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "Sam Stepherson" | Sam Stephenson (criador do Prototype) [C] |
| "Miguel De Icasa" | Miguel de Icaza [C] |
| "1 + N" | Hoje o nome usual é "N+1" (mesmo problema) [C] |

## Termos explicados para o PM
- **ORM:** camada que traduz objetos do código para tabelas do banco, escrevendo SQL por você.
- **N+1:** buscar uma lista (1 consulta) e depois fazer uma consulta extra para cada item (N), deixando a página lenta.
- **CRUD:** criar, ler, atualizar, apagar.
- **REST:** jeito de organizar URLs e ações HTTP em torno de recursos.

## Ligações
- "Conversando com Chad Fowler" (2007, mesmo lote).
