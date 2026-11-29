# Interviewed by FiveRuns

- **Fonte:** https://akitaonrails.com/2008/04/04/interviewed-by-fiveruns/
- **Data:** 04/04/2008 · **Tipo:** entrevista (o Akita é o entrevistado; em inglês)
- **Situação em 2026:** Histórico · opiniões do Akita em 2008 sobre Rubinius ("Ruby feito do jeito certo"), JRuby e adoção de Rails; várias previsões não se confirmaram, mas os princípios (sem bala de prata, aprenda a ferramenta, adoção de baixo para cima) seguem.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
O Akita conta como saiu de Java/SAP para Rails, diz que Rails não é bala de prata, que adoção começa pelos desenvolvedores de dentro da empresa, que Rubinius seria o projeto mais importante do Ruby e que JRuby é chave para levar Rails a servidores Java corporativos.

## Quando a LLM deve consultar este cartão
- PM quer introduzir Rails numa empresa conservadora.
- Avaliar JRuby para rodar Rails em infraestrutura Java existente.
- Opinião do Akita (2008) sobre Rails em projetos que "não cabem".

## Regras práticas
1. Ao trocar de linguagem, aprenda o jeito dela; escrever Ruby como se fosse Java/C# gera código feio e frustração. [A]
2. Adoção de tecnologia em empresa começa por dentro: desenvolvedores mudam primeiro e convencem colegas e chefes, aos poucos. [A]
3. Não há bala de prata (Fred Brooks): alguns projetos não servem para Rails, e isso não diminui o Rails. [A]
4. Programador precisa entender processos e como a empresa opera, não só código; comunicação com o cliente é chave, e projeto sem comunicação falha em qualquer tecnologia. [A]
5. Clientes tradicionais querem preço baixo e qualidade alta ao mesmo tempo; explique e negocie antes de prometer "Getting Real". [A]
6. Para rodar Rails em servidor de aplicação Java existente (acesso a legado Java), use JRuby; desenvolva no MRI e faça deploy no JRuby. Custo: inicialização lenta da JVM. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Rubinius é "Ruby done right" e o projeto mais importante | Ruby em Ruby, Smalltalk VM, RSpec, Git | 2008 | Não se confirmou; Rubinius parou [C] |
| JRuby é o 2º projeto mais importante | Maduro, roda em servidores Java | 2008 | JRuby segue vivo, nicho [C] |
| Descartar Java é erro, como descartar C | Plataforma com ótimas bibliotecas | 2008 | Sim |
| O melhor do Ruby/Rails é a comunidade | Preencheu lacunas rapidamente (RSpec) | 2008 | Sim |
| Brasileiros dão menos valor ao prazer no trabalho; querem ser contratados | País em desenvolvimento | 2008 | Generalização da época; mercado mudou [C] |
| Rails ainda não tem sua killer app; GitHub pode ser | — | 2008 | GitHub e Shopify viraram vitrines de Rails [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Rails | Web apps | Problemas para os quais foi feito (web CRUD, produtos) | Projetos que não se encaixam | Linux/Mac | Ativo |
| JRuby | Rails em servidores Java | Empresas com legado Java | Quando tempo de inicialização importa | JVM | Ativo [C] |
| Rubinius | VM Ruby | — | Hoje | — | Parado [C] |
| RSpec | Testes | Projetos Ruby | — | Qualquer | Ativo |
| Conector Rails–SAP (Piers Harding) | Integração com SAP | — | — | — | Obsoleto [C] |
| Google Reader | Ler RSS | — | — | — | Fechado em 2013 [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM quer Rails numa empresa Java, começar com um projeto interno e, se preciso, rodar em JRuby no servidor existente. [D]
- Se o projeto não é web/CRUD, questionar se Rails é a ferramenta. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** sem bala de prata; aprender a ferramenta; comunicação.
- **Concordo em parte:** a aposta em Rubinius; o CRuby (YARV/YJIT) é que evoluiu.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "FireRuns" | FiveRuns [C] |
| "Pier Harding" | Piers Harding [C] |
| "Merb/Runinius" | Merb/Rubinius [C] |
| "Ruby's only real downside is its lethargic start-up time" | Refere-se ao JRuby, não ao Ruby [C] |

## Termos explicados para o PM
- **Bala de prata:** solução mágica que resolve tudo (não existe).
- **Servidor de aplicação Java:** programa (Tomcat, JBoss) que roda sistemas Java nas empresas.

## Ligações
- "Conversando com Evan Phoenix", "Conversando com Ola Bini" (mesmo lote).
