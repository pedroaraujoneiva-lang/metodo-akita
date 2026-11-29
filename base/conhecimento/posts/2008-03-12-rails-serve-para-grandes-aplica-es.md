# Rails serve para grandes aplicações?

- **Fonte:** https://akitaonrails.com/2008/03/12/rails-serve-para-grandes-aplica-es/
- **Data:** 12/03/2008 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · o núcleo (não subestime processos de negócio; não pergunte "a tecnologia X serve?" sem a planta da obra; compre commodity, construa o que é crítico) vale hoje. Datado: a avaliação do Rails como "só front-end" e as apostas em JRuby/Rubinius.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Antes de perguntar se uma tecnologia serve para um sistema "grande", entenda o negócio: ERP é integração de processos maduros, e o difícil é o processo, não o código.

## Quando a LLM deve consultar este cartão
- O PM quer construir um sistema de gestão (ERP, estoque, financeiro, RH) ou integrar vários sistemas.
- Decidir entre comprar pronto e desenvolver internamente.
- Empresa pequena querendo automatizar processos ainda caóticos.
- Pergunta do tipo "a linguagem X aguenta um sistema grande?".

## Regras práticas
1. Não pergunte "a tecnologia X serve para minha grande aplicação?" sem ter a "planta baixa": processos levantados, lacunas, recursos (custo, tempo, pessoas) e objetivos. Só depois escolha o conjunto de tecnologias. [A]
2. Não automatize processo que ainda não existe ou é caótico; empresa começando deve usar o básico (contabilidade, planilha) até o processo amadurecer. [A]
3. Compre pronto o que é commodity e desenvolva internamente só o que é crítico/diferencial para o negócio. [A]
4. Evite vários sistemas com dados duplicados (cliente cadastrado em 10 lugares); o valor de um ERP é integração. [A]
5. Em sistema grande feito em Rails: divida em módulos/aplicações, defina como se comunicam, e mande processamento pesado para background. [A]
6. Use uma aplicação web leve como front-end de um back-end pesado já existente (ERP), enviando os dados para lá processar. [A]
7. Na dúvida sobre a viabilidade, a resposta curta é "não"; a longa é "talvez, se...". Comece com aplicações pequenas para uma necessidade imediata, aprenda os pontos fortes e fracos, e decida. [A]
8. Decida por custo-benefício (inclui motivação do time e riscos); "o lado empreendedor sempre tem que falar mais forte que o lado programador". [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Rails não serve para ERP (resposta curta) | ERP exige integração e domínio profundo de processos | 2008 | Em parte: há ERPs e sistemas grandes em Rails hoje (Shopify, GitHub); o alerta sobre processos vale [C] |
| Rails é só front-end, equivale a Spring+Hibernate | Faltavam background jobs e integração | 2008 | Datado: Rails ganhou Active Job, Action Cable, APIs [C] |
| O melhor programador provavelmente é um péssimo analista de negócios | Conhecimentos diferentes | 2008 | Sim |
| Um bom programador Java leva 2 anos para se formar | Muito a aprender | 2008 | Opinião de época |
| Empresas públicas estão entre as mais ineficientes | Abundância gera preguiça | 2008 | Opinião política, fora do escopo técnico |
| Excel é talvez o melhor produto da Microsoft | Muitas empresas dependem dele | 2008 | Opinião; ainda verdade prática [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| SAP, Oracle, Microsiga (TOTVS), Datasul | ERPs prontos | Empresa com processos maduros | Empresa começando | — | Atuais (Microsiga/Datasul hoje TOTVS) [C] |
| Excel | Controle simples | Empresa pequena, processo imaturo | Como banco de dados multiusuário | Windows/macOS/web | Atual |
| Clipper, Delphi, VB, FoxPro | Sistemas internos antigos | Manter legado | Projeto novo | Windows | Obsoletos (Delphi ainda vive em nicho) [C] |
| Ruby on Rails | App web | Front-end, mini-ERP com time bom | Time júnior em ERP complexo | Linux | Atual |
| BackgrounDRb / cron | Processamento em background | — | Hoje Solid Queue, Sidekiq [C] | Linux | BackgrounDRb obsoleto |
| JRuby / Rubinius | Ruby no ambiente corporativo / performance | JRuby: integrar com Java | Rubinius: morto | — | — |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "um sistema que controla tudo da empresa", ele pediria primeiro o mapeamento dos processos e diria que o difícil não é o código. [A]
- Se o PM perguntar "faço ou compro?", ele separaria commodity (compra) de diferencial (faz). [A]
- Se a empresa já tem um ERP, ele faria só uma camada web leve conversando com ele. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** processos antes de tecnologia; comprar commodity; não duplicar dados.
- **Concordo em parte:** "Rails não é enterprise" envelheceu; hoje o limite é mais o time e o domínio do que o framework.
- **Discordo / alternativa:** para pequena empresa em 2026, um SaaS de gestão pronto (ERP em nuvem) costuma ser melhor que mini-ERP próprio; desenvolva só a parte que diferencia o negócio. [C]

## Termos explicados para o PM
- **ERP:** sistema que integra finanças, estoque, vendas, RH etc. num só lugar, com dados únicos.
- **CRM / SRM:** gestão do relacionamento com clientes / com fornecedores.
- **Commodity:** algo que todo mundo precisa e é igual em toda parte (folha de pagamento); não vale reinventar.
- **Front-end / back-end:** a tela que o usuário vê / o motor que processa por trás.
- **Background job:** tarefa que roda "nos bastidores", sem o usuário esperar.

## Ligações
- David Hansson e Opinionated Software — https://akitaonrails.com/2006/12/05/david-hansson-e-opinionated-software/
- A Falácia do Custo Perdido — https://akitaonrails.com/2007/08/19/a-falcia-do-custo-perdido/
