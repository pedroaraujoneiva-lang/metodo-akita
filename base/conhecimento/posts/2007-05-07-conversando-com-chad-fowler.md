# Conversando com Chad Fowler

- **Fonte:** https://akitaonrails.com/2007/05/07/conversando-com-chad-fowler/
- **Data:** 07/05/2007 · **Tipo:** entrevista
- **Situação em 2026:** Histórico · contexto da adoção de Ruby/Rails (Ruby Central, Ruby 2.0/YARV, JRuby); os conselhos de carreira e o alerta sobre comunidades fechadas seguem atemporais.
- **Marcação:** [A] o Akita diz (ou o entrevistado, indicado) · [D] deduzido · [C] complemento seu

## Em uma frase
Chad Fowler vê programação como ofício entre arte e engenharia, admite que Rails é superestimado mas poderoso, critica decisões corporativas baseadas em medo e alerta que a comunidade Ruby pode virar tão fechada quanto a Java.

## Quando a LLM deve consultar este cartão
- PM com receio de escolher tecnologia "fora do padrão corporativo" (ex.: Rails em vez de Java).
- Conversa sobre carreira e escolha de área.
- Contexto histórico do Ruby 2.0 e da VM YARV.

## Regras práticas
1. Ao avaliar tecnologia, separe propaganda de mérito: algo pode ser superestimado e ainda assim muito poderoso. [A, Chad]
2. Desconfie de decisões tomadas para "não ser demitido" (ninguém é demitido por comprar IBM/Java): elas evitam falhar, mas raramente ganham. [A, Chad e Akita]
3. Bom livro de receitas ensina composições que você não saberia fazer, não passos triviais; o mesmo vale para documentação do projeto. [A, Chad]
4. Comunidade de tecnologia que vive na defensiva tende a se fechar; mantenha a mente aberta a ideias de fora. [A, Chad]
5. Escolha a carreira pela paixão e assuma o risco de mudar; nunca é tarde. [A, Chad e Akita]

## Decisões e opiniões
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Rails é superestimado, mas a propaganda é boa | Ferramenta poderosa | 2007 | Sim |
| Uso "desinteressante" (intranets) indica maturidade | Saída da vanguarda | 2007 | Sim |
| Adoção de Ruby depende da economia da região | Países em desenvolvimento focam em custo e volume | 2007 | Em parte [D] |
| Ruby 2.0 = nova VM (YARV) + nova linguagem | — | 2007 | Histórico: YARV entrou no Ruby 1.9 (2007) [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby / Rails | Web, apps grandes e pequenos | Produtividade | — | Linux/Mac [C] | Ativos |
| YARV | VM do Ruby | — | — | — | É a VM do CRuby desde 1.9; YJIT em cima dela [C] |
| JRuby | Ruby na JVM | Integração com Java | — | JVM | Ativo, nicho [C] |
| Smalltalk, Squeak, Seaside | Linguagem/frameworks de nicho | Estudo | — | — | Nicho |

## Como o Akita decidiria (heurísticas)
- Se o PM disser "vamos de Java porque é o seguro", ele questionaria se é escolha por mérito ou por medo. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** crítica às decisões por medo; carreira por paixão (com a ressalva de que nem todos podem arriscar, que o próprio Akita reconhece).
- **Concordo em parte:** a explicação "economia define adoção" é plausível mas não comprovada.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "Charler Nutter" | Charles Nutter [C] |
| "senso de jurisprudência" | provável erro de tradução de "entitlement" (senso de direito adquirido) [C] |

## Termos explicados para o PM
- **VM (máquina virtual):** programa que executa o código da linguagem.
- **Vaporware:** produto anunciado que demora muito ou nunca sai.

## Ligações
- "Conversando com David Black" (mesmo lote); "Quick and Clean" (cita a palestra do Chad).
