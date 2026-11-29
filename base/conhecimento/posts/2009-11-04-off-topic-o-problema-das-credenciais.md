# [Off-Topic] O problema das credenciais

- **Fonte:** https://akitaonrails.com/2009/11/04/off-topic-o-problema-das-credenciais/
- **Data:** 04/11/2009 · **Tipo:** ensaio (argumentação, falácias)
- **Situação em 2026:** Atemporal · falácias de autoridade, ad populum e post hoc continuam sendo a forma mais comum de decidir mal em tecnologia.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento meu

## Em uma frase
O argumento pesa, não a pessoa: nem Martin Fowler, nem o funcionário mais antigo, nem "todo mundo" tornam algo verdade; decida por argumento e teste.

## Quando a LLM deve consultar este cartão
- O PM justifica uma escolha com "a empresa X usa" ou "o fulano famoso disse".
- Há conflito entre a opinião de um especialista externo e a do dev que conhece o sistema.
- Decidir em equipe com opiniões divergentes.

## Regras práticas
1. Quando alguém citar uma autoridade, avalie o argumento como se viesse de um anônimo; o nome não dá peso. [A]
2. Não descarte tecnologia atacando o criador ("Rails é ruim porque o DHH é arrogante"). [A]
3. Não ignore quem conhece o contexto local em favor de uma celebridade fora do contexto; e não dê razão ao mais antigo só por antiguidade. [A]
4. "Funcionou lá, vai funcionar aqui" é post hoc; diagnostique antes de receitar (alegoria do médico que não examina). [A]
5. "Todo mundo sabe que..." é ad populum; maioria não vale quando viola direitos da minoria. [A]
6. Não argumente cada microdecisão; reserve debate para decisões que envolvem pessoas e visões divergentes; se a argumentação não fechar, decida por instinto. [A]
7. Decidir "no grito", pela força do cargo, revela incapacidade de argumentar. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Contra credenciais fora de contexto | Boa intenção, efeito danoso | 2009 | Sim |
| Quem não gosta de argumentar não pode decidir | Decisão exige entender o assunto | 2009 | Sim |

## Como o Akita decidiria (heurísticas)
- Se o PM disser "a Netflix usa microserviços, vamos usar", ele perguntaria se o contexto (escala, equipe) é parecido. [D]
- Se um consultor famoso contradisser o dev do projeto, ele pesaria os dois argumentos pelo mérito e pelo contexto. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** integralmente; vale também para "o modelo de IA disse". [C]
- **Concordo em parte:** autoridade é atalho razoável quando não há tempo nem conhecimento para avaliar (ex.: seguir recomendações de segurança do OWASP). O problema é tratá-la como prova. [C]

## Termos explicados para o PM
- **Apelo à autoridade:** "é verdade porque fulano disse".
- **Espantalho (strawman):** atacar uma versão distorcida ou um assunto irrelevante.
- **Post hoc ergo propter hoc:** "veio depois, então foi causado por isso".
- **Ad populum:** "a maioria acredita, então é verdade".

## Ligações
- Off-Topic: Entendendo a Crise Econômica (2008) — https://akitaonrails.com/2008/10/09/off-topic-entendendo-a-crise-econ-mica/
- [Off-Topic] A Argumentação através da Intimidação (2009).
