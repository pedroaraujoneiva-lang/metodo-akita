# [Akitando] #34 - Você não sabe nada de Enterprise. Conhecendo a SAP!

- **Fonte:** https://akitaonrails.com/2018/12/26/akitando-34-voce-nao-sabe-nada-de-enterprise-conhecendo-a-sap/
- **Data:** 26/12/2018 · **Tipo:** transcrição Akitando #34
- **Situação em 2026:** Atemporal nas lições (tipos de domínio definidos uma vez, não copiar código do fornecedor, conhecer o negócio antes de "revolucioná-lo"); o retrato do mercado SAP é Histórico (anos 2000; hoje o foco é S/4HANA e o fim do suporte ao ECC em 2027).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O mundo enterprise (SAP) ensina o que startups ignoram: modelagem de dados séria com tipos de domínio reutilizáveis, regras de negócio complexas (preço, impostos, localização), manutenção de décadas — e que ninguém revoluciona um setor sem tê-lo vivido por dentro.

## Quando a LLM deve consultar este cartão
- Modelar dados de um sistema de negócio (preço, impostos, cadastro, e-mail, códigos).
- Integrar com ERP (SAP, TOTVS) ou lidar com regras fiscais brasileiras (SPED, REINF).
- Customizar um sistema de terceiros.
- O PM quer criar um produto para um setor que não conhece.

## Regras práticas
1. Defina tipos de domínio uma vez (ex.: PREÇO, E-MAIL, CENTRO DE CUSTO) com tipo primitivo, validação, conversão e rótulo traduzido; todo campo usa o tipo, e mudar o tipo muda o sistema inteiro. [A]
2. Normalize entradas no domínio: e-mail sem espaços e em minúsculas; códigos com zeros à esquerda padronizados ("1000" = "0001000"). [A]
3. Manter programa é muito mais difícil que escrever; desenhe pensando em décadas de evolução. [A]
4. Não modele "produto com um preço": preço real depende de variantes, cliente, região, centro de distribuição, impostos e campanhas. Pergunte ao PM quais dimensões existem. [A]
5. Localização não é só tradução: são regras fiscais, contábeis e trabalhistas do país. [A]
6. Não copie código do fornecedor para alterar duas linhas (o "Z/3"): as cópias ficam para trás e impedem atualizar. Use os pontos de extensão oficiais. [A]
7. Para quem quer empreender: sem experiência no setor (ou um sócio do setor), não tente "revolucioná-lo". [A]
8. Bom consultor resolve com menos tempo e recursos; quem só reclama não resolve problemas. [A]
9. Processo em segundo plano (headless) não pode abrir diálogo que espera clique: trava o job. [A]
10. Análise de grande volume (vendas do mundo todo com drill down) exige modelagem analítica (dimensões, estrela, cubos, OLAP), não "uma query SQL qualquer". [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Comparado ao SAP, a modelagem típica de devs é "hello world" | Dicionário de dados, domínios, elementos de dados | 2018 | Sim, como alerta |
| Não há como ser autodidata em SAP | Base de conhecimento fechada, certificação cara | 2018 | Em parte: hoje há mais material aberto (SAP Learning) [C] |
| Começar como trainee nas grandes consultorias | Porta de entrada | 2018 | Sim |
| Muitos processos da empresa dele vieram do mundo SAP | Experiência prática | Pessoal | — |
| Recém-formado que "vai revolucionar a medicina" sem conhecer o setor é loteria | Domínio de negócio | Atemporal | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| SAP R/3 → ECC → S/4HANA | ERP | Grandes empresas | Pequenos negócios (custo) | Servidor | ECC com fim do suporte padrão em 2027; S/4HANA é o atual [C] |
| ABAP | Linguagem do SAP | Customizar SAP | — | SAP | Atual (ABAP Cloud) |
| SAP HANA | Banco em memória, colunar, OLTP + OLAP | Ecossistema SAP | — | — | Atual |
| SAP NetWeaver / Enterprise Portal | Camada web/Java (anos 2000) | — | — | — | Legado |
| SAP Business One | ERP para empresas menores | PME | — | — | Atual |
| Fiori | Interface web do SAP | — | — | — | Atual |
| Domínios / tipos definidos pelo usuário | Tipos reutilizáveis | Sempre | — | Postgres `CREATE DOMAIN`, value objects no código [C] | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir uma tabela de produtos com "preço", ele perguntaria quais fatores mudam o preço e modelaria isso, em vez do jeito ingênuo. [A/D]
- Se o PM quiser alterar um sistema de terceiros, ele buscaria extensão oficial em vez de copiar e modificar. [A]
- Se o PM quiser lançar produto para um setor (ex.: saúde, logística), ele exigiria conhecimento real do setor ou um sócio de lá. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** tipos de domínio, manutenção de longo prazo, regra de não forkar fornecedor, conhecimento do negócio.
- **Concordo em parte:** idealizar o SAP; ele também é famoso por projetos caros e lentos. Copie as ideias (dicionário de dados, domínios), não a complexidade. [C]
- **Complemento técnico:** em código moderno, o equivalente é "value object" (ex.: classe `Email` que normaliza e valida) e `CREATE DOMAIN` no Postgres. [C]

## Correções
| No original | Correto |
|---|---|
| Sistema de 1973 "lançado como R/98" | O primeiro sistema foi o **R/1** (1973) |
| R/3 em 1995 | O R/3 foi lançado em **1992** |
| ECC = "Enterprise Core Components" | ECC = **ERP Central Component** |
| Atos Origin "foi adquirida pela KPMG em 2002" | Foi o contrário: a Atos Origin comprou a KPMG Consulting do Reino Unido e Holanda em 2002 |
| Fiori como forma de "estender sem clonar em Z" | Fiori é a interface; a extensão sem cópia é feita por enhancements/BAdIs e, no S/4, pela extensibilidade "clean core" |
| "Hasso Platner"; "Remini Street" | Hasso Plattner; Rimini Street |

## Termos explicados para o PM
- **ERP:** sistema que integra finanças, vendas, compras, estoque e RH de uma empresa.
- **Dicionário de dados / domínio:** catálogo central que define cada tipo de dado e suas regras.
- **OLTP x OLAP:** OLTP registra transações do dia a dia; OLAP analisa grandes volumes por várias dimensões.
- **Drill down:** descer do total para o detalhe (ano → país → loja).
- **Localização (tropicalização):** adaptar um sistema às leis e impostos de um país.
- **Headless/job:** programa rodando em segundo plano, sem tela.

## Ligações
- Akitando #24 - Sua Linguagem É Especial? Parte 1 (2018): https://akitaonrails.com/2018/11/06/akitando-24-sua-linguagem-e-especial-parte-1-em-2001/
- Akitando #104 - Empreendendo com Software do Jeito Errado (2021): https://akitaonrails.com/2021/09/28/akitando-104-rant-empreendendo-com-software-do-jeito-errado/
