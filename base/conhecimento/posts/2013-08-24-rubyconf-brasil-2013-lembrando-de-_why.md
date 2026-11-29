# Rubyconf Brasil 2013: Lembrando de _Why. Engenharia vs Arte

- **Fonte:** https://akitaonrails.com/2013/08/24/rubyconf-brasil-2013-lembrando-de-_why/
- **Data:** 24/08/2013 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · reflexão de valores sobre criação, propriedade do próprio trabalho e valor; o anúncio do documentário é histórico.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Programação também é expressão: o engenheiro evolui em passos pequenos e mensuráveis, o artista vira tudo do avesso e às vezes dá saltos; valor não é medido em horas de trabalho, e o criador tem direito sobre o que criou, inclusive de apagá-lo.

## Quando a LLM deve consultar este cartão
- Entender por que o Akita valoriza criar acima de consumir ou só copiar.
- Discutir com o PM como medir valor de uma funcionalidade (horas x disposição a pagar).
- Avaliar o risco de depender de projetos open source de uma única pessoa.
- Decidir entre melhoria incremental e uma proposta radicalmente diferente.

## Regras práticas
1. Ao estimar valor, não confunda esforço (horas, linhas de código, número de usuários) com valor, que é quanto alguém está disposto a pagar. [A]
2. Crie, não apenas copie e ajuste detalhes; de tempos em tempos vale propor algo fora do padrão em vez de só evoluir em passos pequenos. [A]
3. Boas interfaces e APIs podem inspirar mais que código tecnicamente perfeito (o código do _why não era modelo, mas as APIs inspiraram Sinatra, Nokogiri, Psych). [A]
4. Faça o trabalho bem feito primeiro para você; se outros se beneficiarem, é consequência. [A]
5. Quem usa projeto open source de terceiros não é dono dele; o autor pode retirá-lo. Planeje para isso: fixe versões, mantenha cópia local (vendoring/espelho) de dependências críticas. [D a partir do caso · C técnica]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| _why tinha direito de apagar seus projetos | É propriedade dele; quem usava não ganhou a posse | 2013 (caso de 2009) | Opinião de valores, ligada a Ayn Rand; juridicamente, licenças abertas permitem que forks continuem [C] |
| "Quando você não cria, é definido pelos gostos, não pelas habilidades" | Citação de _why que ele destaca | 2013 | Ecoa no Manifesto Anti-Parasita (2018) [D] |
| Mitologia relevante é de quem mudou o modo de pensar | Turing, Backus, McCarthy, Ritchie | 2013 | Sim |
| Só nós mesmos podemos nos motivar | Trabalho diário é pesado e cinza | 2013 | Valor pessoal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Sinatra, Nokogiri, Psych | Projetos inspirados nas APIs do _why | Sinatra para apps web pequenas; Nokogiri para HTML/XML | — | Qualquer | Ativos [C] |
| Shoes, Hpricot, Camping | Projetos do _why | — | Projetos novos | — | Abandonados/arquivados [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM medir sucesso por horas trabalhadas ou linhas de código, ele redirecionaria para valor percebido pelo usuário. [D]
- Se uma dependência crítica for mantida por uma pessoa só, ele trataria isso como risco e teria plano B. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** valor ≠ esforço; criar em vez de só copiar; boas APIs importam.
- **Concordo em parte:** o "direito de apagar" é defensável moralmente, mas o caso left-pad (npm, 2016) mostrou o estrago; os registros de pacotes passaram a restringir remoções. [C]
- **Discordo / alternativa:** nada além da ressalva acima.

## Termos explicados para o PM
- **API:** a "tomada" que um programa oferece para outros usarem.
- **Vendoring:** guardar uma cópia das bibliotecas usadas dentro do próprio projeto.
- **Fork:** cópia de um projeto open source que segue vida própria.

## Ligações
- [Off-Topic] The Fountainhead: Defesa de Howard Roark (2011): https://akitaonrails.com/2011/02/04/off-topic-the-fountainhead-defesa-de-howard-roark/
- [Akitando] #31 - Manifesto Anti-Parasita: Seja um Criador (2018): https://akitaonrails.com/2018/12/05/akitando-31-manifesto-anti-parasita-seja-um-criador/
