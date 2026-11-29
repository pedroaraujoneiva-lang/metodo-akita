# CodeClimate, Qualidade de Código e os Rubistas Sádicos

- **Fonte:** https://akitaonrails.com/2014/01/30/codeclimate-qualidade-de-codigo-e-os-rubistas-sadicos/
- **Data:** 30/01/2014 · **Tipo:** post / recomendação de ferramenta
- **Situação em 2026:** Datado · análise estática automática a cada push continua essencial; as ferramentas mudaram (Code Climate pivotou e encerrou o produto de qualidade; hoje RuboCop, Reek, Brakeman, SimpleCov, Qlty/SonarQube rodando em GitHub Actions).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Rode análise estática de qualidade, segurança e cobertura a cada push; a nota não prova que o código é bom, só mostra o óbvio que uma máquina detecta — por isso é o mínimo, não o teto.

## Quando a LLM deve consultar este cartão
- Configurar CI de um projeto.
- Avaliar código herdado e mostrar ao cliente "o tamanho do buraco".
- Revisar código gerado (inclusive por LLM).

## Regras práticas
1. Ligue análise estática automática (complexidade, duplicação, segurança, cobertura) a cada push, avisando o time quando a nota cai. [A]
2. Ao receber código de terceiros, rode a análise primeiro para mostrar a situação em números que o cliente entende. [A]
3. Mantenha a qualidade "conhecida" alta desde o início e conserte imediatamente quando cair; código opaco, que ninguém mede, é o pior jeito de desenvolver. [A]
4. Trate a nota como mínimo: aponta "code smells", que podem ser falso-positivos; não substitui revisão humana. [A]
5. "Machuque" o código: use ferramentas de complexidade (Flog), duplicação (Flay), segurança (Brakeman), cobertura (SimpleCov) e perfil (ruby-prof). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Nota 2 ou menor é vergonhosa | Projetos de resgate | 2014 | Opinião |
| O certo é 100% de qualidade conhecida, segurança conhecida e cobertura | Meta | 2014 | 100% de cobertura é meta discutível; foque nas partes críticas [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Code Climate | Nota de qualidade SaaS | — | Produto de qualidade descontinuado (2024-2025); conferir [C] | Web | Datado |
| Flog, Flay | Complexidade, duplicação Ruby | Análise local | — | Ruby | Ativas, menos usadas |
| Brakeman | Segurança Rails | Sempre | — | Ruby | Atual |
| SimpleCov | Cobertura | Sempre | — | Ruby | Atual |
| Travis-CI, Jenkins | CI | — | Hoje GitHub Actions [C] | — | Datados |
| RuboCop | Estilo e lint Ruby | Sempre | — | Ruby | Atual (não citado) [C] |

## Como o Akita decidiria (heurísticas)
- Se a LLM entregar código, deve rodar linter, scanner de segurança e testes antes de dizer "pronto". [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** automação de qualidade no CI.

## Correções
| No original | Correto |
|---|---|
| Links: Flay aponta para a página do Flog e vice-versa | Trocados [D] |
| "Aaron Petterson" | Aaron Patterson |

## Termos explicados para o PM
- **Análise estática:** programa que lê o código sem executá-lo e aponta problemas.
- **Code smell:** sinal de que algo pode estar mal feito.
- **Cobertura de testes:** quanto do código é exercitado pelos testes.

## Ligações
- Machucando Código por Diversão e Lucro — https://akitaonrails.com/2008/06/14/machucando-c-digo-por-divers-o-e-lucro/
- Quais são algumas das piores práticas para aplicações Ruby on Rails? — https://akitaonrails.com/2013/03/24/quais-sao-algumas-das-piores-praticas-para-aplicacoes-ruby-on-rails--2/
