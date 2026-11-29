# [Akitando] #75 - O que vem DEPOIS do COVID-19?

- **Fonte:** https://akitaonrails.com/2020/03/24/akitando-75-o-que-vem-depois-do-covid-19/ · vídeo https://www.youtube.com/watch?v=Hrg0MnyE2jM
- **Data:** 24/03/2020 · **Tipo:** transcrição Akitando #75 (ensaio de economia)
- **Situação em 2026:** Histórico · as previsões de prazo falharam (bolsa americana se recuperou em meses, vacina chegou em 9 meses), mas os conceitos (exponencial, alavancagem, liquidez, valuation, oferta e procura) e a lição de "caixa e eficiência" continuam úteis.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Em crise, quem sobrevive é quem tem caixa, pouca dívida e é eficiente; valor é o que alguém paga, não o que você acha; e profissionais com base sólida ganham quando a maré baixa.

## Quando a LLM deve consultar este cartão
- O PM discute orçamento, caixa e prioridades de um produto em momento de incerteza.
- Decidir o que cortar num roadmap quando o dinheiro aperta (recursos experimentais vs. o que gera resultado).
- Explicar ao PM juros compostos / crescimento exponencial (ex.: crescimento de usuários, custo de nuvem).
- Avaliar uma startup/fornecedor que vive de rodadas de investimento sem lucro.
- Conversas de carreira em mercado de demissões.

## Regras práticas
1. Quando algo cresce por porcentagem (casos, usuários, custo, juros), calcule em termos exponenciais (valor futuro = presente × (1+taxa)^n), não linear. Cada ponto percentual a menos na taxa muda o resultado em ordens de grandeza. [A]
2. Em crise ou incerteza, priorize ficar líquido: caixa disponível, adiar gastos grandes não essenciais. "Cash is king". [A]
3. Quando o caixa aperta, primeiro corte o desenvolvimento experimental que não contribui direto para o resultado; depois as posições não essenciais. [A] Para o PM: em roadmap apertado, mantenha só o que gera receita ou retenção. [D]
4. Não confunda valuation (quanto se acha que vale) com valor real (quanto alguém paga agora). Valor de mercado não é dinheiro em conta. [A]
5. Desconfie de negócio que não dá lucro e depende de nova rodada ou de emitir dívida cara: quando o mercado vira, ele fica sem fôlego. [A]
6. Alavancagem (investir com dinheiro emprestado) multiplica ganho e perda; numa queda de 40%, quem usou 50% de empréstimo perde quase tudo e ainda deve (chamada de margem). [A]
7. Startups que levantaram rodada recente têm ~2 anos de fôlego para ficar eficientes; quem precisava de rodada no meio da crise sofre primeiro. [A]
8. Em mercado com muita demissão, o profissional medíocre perde valor (muita oferta) e o bem preparado ganha (pouca oferta); use a pausa para construir base sólida. [A]
9. Depois da queda, a oportunidade é comprar empresas com bons fundamentos: pouca dívida, pouca alavancagem, nicho que se recupera primeiro. [A] (Não é recomendação de investimento; o próprio Akita avisa. [A])
10. Duvide de tudo que vem por grupo de WhatsApp; para cada informação útil chegam dez inúteis. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| A recessão já era inevitável; a COVID só antecipou | Exuberância irracional desde 2009 | Mar/2020 | Parcialmente; houve recessão curta e recuperação rápida via estímulos [C] |
| Recuperação do emprego em ~2 anos, da bolsa em 4-5 anos | "Chute" declarado | Mar/2020 | Não: S&P 500 voltou ao pico em ago/2020 [C] |
| Netflix estava num jogo de só queimar dinheiro e podia morrer | Junk bonds, perda de catálogo licenciado | 2020 | Não se confirmou: a Netflix ficou lucrativa e parou de emitir dívida cara [C] |
| Valuation de startup não vale mais muita coisa | Só o dólar tinha valor na crise de liquidez | Mar/2020 | Errou o momento: 2020-2021 foi o auge do dinheiro fácil; a correção veio em 2022 (ver #132) [C] |
| Intervenção do FED adia e aumenta a próxima crise | Visão de escola austríaca | 2020 | Em parte: houve inflação alta em 2021-2022 [C] |
| Startups vão ser obrigadas a ser eficientes | Fim do dinheiro fácil | 2020 | Veio em 2022-2023 [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| HP-12C (PV, i, n, FV) | Calcular juros compostos/crescimento | Qualquer projeção exponencial | — | Calculadora; em código, `pv * (1 + i) ** n` [C] | Atemporal |

## Receitas e comandos
- Exemplo dele: 1.500 casos, 15% ao dia, 60 dias → ~6,6 milhões; a 10% → ~456 mil; a 5% → ~28 mil. Em Python: `1500 * 1.15 ** 60`. [A números · C código]

## Como o Akita decidiria (heurísticas)
- Se o PM propuser um gasto grande num momento incerto, ele tenderia a adiar e manter caixa. [A]
- Se o PM tiver de cortar escopo, ele cortaria primeiro o experimental e manteria o que sustenta o resultado ("bottom line"). [A]
- Se o PM avaliar uma empresa parceira, ele olharia lucro, dívida e dependência de investimento, não o valuation. [A]
- Se o PM se sentir "atrasado" para entrar no mercado, ele diria que crise é tempo de estudar fundamentos; competente sempre tem vaga. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** caixa, eficiência, desconfiar de valuation, pensar exponencial, base sólida para a carreira.
- **Concordo em parte:** o diagnóstico de bolha estava certo, mas o timing errou; os estímulos de 2020-2021 inflaram ainda mais startups antes da correção de 2022. Lição: acertar a direção não é acertar a data. [C]
- **Discordo / alternativa:** a menção a hidroxicloroquina como tratamento não se sustentou: estudos clínicos de 2020 mostraram que não funciona contra a COVID-19. [C] Os trechos de política (FED, socialismo, "não é capitalismo") são opinião dele, não regra técnica.

## Correções
| No original | Correto |
|---|---|
| APPL | AAPL (errata do próprio vídeo) |
| 60.000 × 25% = 5.000 | 15.000 (errata do vídeo) |
| "o vírus é o COVID" | COVID-19 é a doença; o vírus é o SARS-CoV-2 (errata do vídeo, completada) |
| Contamina "imediatamente" | Leva alguns dias de incubação (errata do vídeo) |
| Liberty Bonds financiaram a Guerra Civil de 1861 | Liberty Bonds financiaram a Primeira Guerra Mundial (1917-1918) [C] |
| O FED fez o TARP e comprou os MBS | O TARP foi do Tesouro americano, aprovado pelo Congresso (até US$ 700 bi autorizados); a compra de MBS foi o QE do FED [C] |
| "Dow Jose", "Merryl Linch", "Bear Sterns", "junk bons" | Dow Jones, Merrill Lynch, Bear Stearns, junk bonds |
| CDS de US$ 47 tri "da ordem da dívida dos EUA" | A dívida americana em 2008 era ~US$ 10 tri; o volume nominal de CDS chegou a ~US$ 60 tri [C, conferir] |

## Termos explicados para o PM
- **Liquidez:** facilidade de virar dinheiro na mão. Uma casa vale muito, mas não paga a conta do mês.
- **Alavancagem:** investir com dinheiro emprestado; aumenta ganho e perda.
- **Chamada de margem:** a corretora exige mais dinheiro quando seu investimento alavancado cai demais.
- **Valuation:** estimativa de quanto a empresa valeria se fosse vendida hoje.
- **Junk bonds:** títulos de dívida de empresas arriscadas, que pagam juros altos.
- **Circuit breaker:** pausa automática da bolsa quando cai demais num dia.
- **Quantitative easing:** banco central "cria" dinheiro comprando títulos para injetar liquidez.
- **Cisne negro:** evento raro e imprevisível de grande impacto (Nassim Taleb).

## Ligações
- [Akitando] #77 - A COVID-19 matou minha Startup? (continuação direta): https://akitaonrails.com/2020/04/15/akitando-77-a-covid-19-matou-minha-startup-entendendo-criptomoedas/
- [Akitando] #100 - Mercado Financeiro Pós-Pandemia: https://akitaonrails.com/2021/06/22/akitando-100-mercado-financeiro-pos-pandemia-a-tempestade-perfeita/
- [Akitando] #132 - A Bolha de Startups Estourou?: https://akitaonrails.com/2022/11/22/akitando-132-rant-a-bolha-de-startups-estourou/
- Citados: "Programação não é Fácil", "Não Terceirize suas Decisões".
