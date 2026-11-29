# Guilda de Programadores - Religião e Esportes

- **Fonte:** https://akitaonrails.com/2017/05/14/guilda-de-programadores-religiao-e-esportes/
- **Data:** 14/05/2017 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · fala de comportamento humano e viés na escolha de tecnologia; o cenário mudou (hoje a "torcida" é por modelos de IA e frameworks JS), o fenômeno não.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Desenvolvedores escolhem tecnologia como torcedores escolhem time — por identidade e viés de confirmação — e chamam isso de racional; o profissional assume que tudo é troca e se responsabiliza pela própria escolha.

## Quando a LLM deve consultar este cartão
- O PM pergunta "qual a melhor linguagem/framework?".
- Alguém defende uma tecnologia com benchmark sintético, ranking (TIOBE) ou "a comunidade é mais legal".
- Decidir entre opções parecidas sem cair em discussão infinita.

## Regras práticas
1. Não escolha tecnologia por "mais rápida", "mais elegante", "mais produtiva" ou "comunidade mais simpática" sozinhos; esses argumentos, isolados, não decidem nada. [A]
2. Trate toda escolha como conjunto de trocas: cada "-bilidade" (escalabilidade, manutenibilidade, confiabilidade) que você quer custa algo. "Quer mais, paga mais." [A]
3. Desconfie de benchmark sintético e ranking de popularidade como prova. [A]
4. Não entre em guerra de argumentos online: ninguém muda de lado, é perda de tempo. [A]
5. Assuma a responsabilidade pela escolha em vez de delegar ao "grupo" ("ninguém foi demitido por escolher IBM"). [A]
6. Escolha pelo que você quer construir ("vou fazer um Zelda com isso?"), não pela especificação técnica. [A]
7. Não deixe a tecnologia virar sua identidade; crítica a ela não é ataque a você. [A/D]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Devs parecem mais torcedores que religiosos | Pertencimento, desindividuação, viés de confirmação | Resposta ao keynote do DHH na RailsConf 2017 | Sim |
| Se velocidade importasse mesmo, todos usariam C | Ninguém otimiza só um eixo | Retórico | Sim, como argumento |
| Se segurança importasse mesmo, ninguém baixaria bibliotecas de desconhecidos | Idem | 2017 | Sim; ataques à cadeia de dependências (npm, xz em 2024) reforçam [C] |
| Elegância, velocidade e segurança puxam em direções opostas | Trocas | Atemporal | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Rails Doctrine / Zen do Python | Filosofias de comunidade | Entender valores de uma ferramenta | Como prova técnica | — | Existem |
| TIOBE | Ranking de popularidade | Curiosidade | Decidir tecnologia | — | Existe |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "Python ou Ruby ou JavaScript?", ele perguntaria o que vai ser construído e quais trocas importam, e não aceitaria "é mais rápido" como motivo. [A/D]
- Se a discussão no time virar torcida, ele cortaria e pediria uma decisão com dono e responsabilidade. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** tudo é troca; responsabilidade individual; desconfiar de benchmark e de identidade tribal.
- **Concordo em parte:** "não há obrigação de fazer 'a' escolha" — num projeto real é preciso escolher uma stack; o ponto é escolher sem fanatismo e com critérios do projeto (time, contratação, ecossistema). [C]
- **Para o PM com LLM:** a LLM também tem "torcida" (vieses do treino, preferência por stacks populares). Peça a ela as trocas explícitas, não um veredito. [C]

## Termos explicados para o PM
- **Viés de confirmação:** procurar só o que confirma o que já acreditamos.
- **Desindividuação:** perder o senso de responsabilidade individual dentro de um grupo.
- **Benchmark sintético:** teste artificial de velocidade que pouco diz sobre o seu caso real.
- **Trade-off (troca):** ganhar algo abrindo mão de outra coisa.

## Ligações
- Por que Falar Mal do Ruby on Rails é Simplesmente Preguiça (2017): https://akitaonrails.com/2017/08/03/por-que-falar-mal-do-ruby-on-rails-e-simplesmente-preguica/
- Akitando #24 e #25 - Sua Linguagem É Especial? (2018)
- Post sobre a onda de programação funcional (2015): http://www.akitaonrails.com/2015/10/28/personal-thoughts-on-the-current-functional-programming-bandwagon
