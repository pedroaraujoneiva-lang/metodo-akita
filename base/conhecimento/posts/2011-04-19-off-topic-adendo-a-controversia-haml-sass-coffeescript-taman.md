# [Off-Topic] Adendo à controvérsia HAML, SASS, Coffeescript: Tamanho do Documento

- **Fonte:** https://akitaonrails.com/2011/04/19/off-topic-adendo-a-controversia-haml-sass-coffeescript-tamanho-do-documento/
- **Data:** 19/04/2011 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · a parte comercial (escolher tecnologia pensando em quem vai manter, definir em contrato o que será entregue) é muito útil; as ferramentas citadas são só exemplo.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Brigas "a minha ferramenta é maior" são insegurança; numa entrega a cliente, escolha tecnologia pensando em quem vai manter o sistema e deixe isso escrito no contrato.

## Quando a LLM deve consultar este cartão
- Escolher stack para um sistema que outra pessoa/empresa vai manter.
- Contratar fornecedor ou entregar projeto a cliente.
- Manutenção pontual em código legado ruim.

## Regras práticas
1. Se você mesmo vai manter, ou o sistema é descartável (hotsite), pode escolher as ferramentas que quiser (respeitando políticas do cliente). [A]
2. Se o cliente ou outra empresa vai manter, prefira tecnologias que o mercado e a equipe dele dominam; front-end especialmente deve ser fácil de mexer. [A]
3. Defina em contrato quais tecnologias serão usadas e o que será entregue. [A]
4. Recomende a tecnologia que resolve o problema do cliente, mesmo que não seja a sua favorita (ele já recomendou PHP, Java, .NET, WordPress no lugar de Rails). [A]
5. Em manutenção pontual de código ruim, com prazo curto, entenda o fluxo necessário, resolva o essencial e entregue; não reescreva tudo. [A]
6. Software que não satisfaz o cliente é ruim por definição, por melhor que seja o algoritmo. [A]
7. Distinga prova de evidência: comparação de produtividade entre dois devs é evidência fraca, não prova. [A]
8. Não fique em cima do muro entre comida e veneno; a tolerância vale para escolhas entre alternativas válidas (maçã ou laranja). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Ruby só é bom porque Lisp, C, Perl e Python vieram antes | Evolução | 2011 | Sim |
| Paciência em manutenção ASP rendeu projeto de 2 anos depois | Relacionamento | 2011 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| HAML, SASS, Less, ERB, CoffeeScript | Front-end | Conforme time que mantém | Entregar a quem não conhece | — | CoffeeScript e Less em declínio; ERB e SASS atuais [C] |
| WordPress | Site/CMS | Site de conteúdo | App complexo | PHP | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM vai entregar o sistema a um fornecedor ou TI interna depois, a LLM deve escolher tecnologias comuns e documentadas, e registrar a escolha. [A/D]
- Se o PM pedir correção rápida num sistema legado ruim, faça o mínimo seguro que resolve, sem reescrever. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** integralmente; é a base do "boring technology" para projetos de cliente.

## Termos explicados para o PM
- **Prova vs evidência:** prova encerra a questão; evidência só aponta numa direção.
- **Escopo e tempo fechados:** contrato com entrega e prazo fixos.

## Ligações
- Evolução pela Concorrência — https://akitaonrails.com/2006/09/27/evolução-pela-concorrência/
- A Controvérsia CoffeeScript — https://akitaonrails.com/2011/04/16/a-controversia-coffeescript/
