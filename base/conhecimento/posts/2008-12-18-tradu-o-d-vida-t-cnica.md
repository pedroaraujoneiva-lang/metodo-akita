# Tradução: Dívida Técnica

- **Fonte:** https://akitaonrails.com/2008/12/18/tradu-o-d-vida-t-cnica/
- **Data:** 18/12/2008 · **Tipo:** tradução (Steve McConnell) com introdução do Akita
- **Situação em 2026:** Atemporal · a taxonomia de dívida técnica e o jeito de comunicá-la a não-técnicos são ferramentas de PM até hoje.
- **Marcação:** [A] o Akita diz ou endossa ao traduzir · [D] deduzido · [C] complemento seu

## Em uma frase
Atalho técnico é empréstimo: pode ser boa decisão de negócio se for consciente, rastreado e pago; a dívida de "cartão de crédito" (mil pequenos atalhos) deve ser evitada.

## Quando a LLM deve consultar este cartão
- O PM pede "faz rápido, depois a gente arruma".
- Decidir se vale cortar testes ou qualidade para cumprir prazo.
- Explicar ao PM (ou à diretoria) por que o time está lento ou precisa de tempo para "arrumar a casa".
- Sistema legado em que manter custa mais que evoluir.

## Regras práticas
1. Quando tomar um atalho por prazo, registre-o como item rastreável (no backlog ou no sistema de bugs) com estimativa de esforço para pagar. [A]
2. Se o atalho é pequeno demais para valer um registro, não o tome: só são aceitáveis atalhos que se pode rastrear e consertar depois. [A]
3. Pague a dívida de curto prazo logo: dedique a primeira iteração depois de um lançamento a ela. [A]
4. Dívida pendente há mais de 90 dias deve virar prioridade crítica (prática citada de uma empresa). [A]
5. Evite dívida "cartão de crédito": nomes genéricos, sem testes, sem convenções, classes inchadas; ela não se paga nem no curto prazo. [A]
6. Dívida estratégica de longo prazo é legítima (ex.: "só uma plataforma pelos próximos 5 anos"). [A]
7. Quanto menos dívida acidental (trabalho ruim) o time cria, mais dívida estratégica ele pode assumir com segurança. [A]
8. Acompanhe a velocidade do time: quando cair por causa da dívida, pare e reduza a dívida. [A]
9. Seja mais rigoroso com dívida quando o custo de corrigir depois é alto (firmware, app instalado, dados); em web, corrigir é barato. [A]
10. Ao falar com não-técnicos, fale em dinheiro e porcentagem do orçamento ("40% do time só mantém o legado"), não em funcionalidades. [A]
11. Funcionalidade adiada ou cortada não é dívida (não cobra juros). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Pouca gente discute dívida técnica e todos erram nisso | Experiência | 2008 | Hoje o termo é comum; o erro continua [C] |
| Empréstimo não é do mal; o problema é o exagero | Analogia financeira | 2008 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Product Backlog (Scrum) / bug tracker | Registrar dívida | Sempre que tomar atalho | — | GitHub Issues, Jira, Linear [C] | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM disser "lança sujo agora", a LLM aceita só se o atalho for registrado com plano de pagamento, e recusa pequenos desleixos (sem testes, nomes ruins). [A/D]
- Se o time desacelera, ele mostraria quanto tempo vai para "pagar juros" e proporia uma iteração de limpeza. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** integralmente; é das ideias mais úteis para um PM.
- **Complemento:** código gerado por LLM acelera a criação de dívida tipo "cartão de crédito" (duplicação, sem testes); revisão e testes automáticos são o "limite do cartão". [C]

## Termos explicados para o PM
- **Dívida técnica:** custo futuro de um atalho tomado hoje, como juros de um empréstimo.
- **Serviço da dívida:** o tempo gasto só para manter o sistema de pé por causa dos atalhos antigos.
- **Legado:** sistema antigo que ainda está em uso.
- **Velocidade do time:** quanto trabalho o time entrega por ciclo.

## Ligações
- [Off-Topic] O Mito do "Legado" — https://akitaonrails.com/2012/08/15/off-topic-o-mito-do-legado/
- Tradução: Contar é Perda de Tempo — https://akitaonrails.com/2007/09/01/traduo-contar-perda-de-tempo/
