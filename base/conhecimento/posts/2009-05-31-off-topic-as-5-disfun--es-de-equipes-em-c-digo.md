# [Off-Topic] As 5 disfunções de equipes em código

- **Fonte:** https://akitaonrails.com/2009/05/31/off-topic-as-5-disfun--es-de-equipes-em-c-digo/
- **Data:** 31/05/2009 · **Tipo:** tradução (Mark Needham) + desabafo do Akita
- **Situação em 2026:** Atemporal · ler problemas de equipe a partir dos sintomas no código continua um diagnóstico útil.
- **Marcação:** [A] o Akita diz ou endossa ao traduzir · [D] deduzido · [C] complemento seu

## Em uma frase
Defeitos recorrentes no código são sintomas de disfunções de equipe e de organização: falta de confiança vira checagem de null por toda parte; medo de conflito vira duplicação; falta de responsabilidade vira código sem teste.

## Quando a LLM deve consultar este cartão
- Revisar um código e entender o que ele revela sobre o time ou fornecedor.
- O PM pergunta por que a qualidade não melhora mesmo com "boas práticas".
- Definir convenções de time.

## Regras práticas
1. Leia o código como diagnóstico do time: [A, via Needham]
   - checagens de null por toda parte → falta de confiança no código dos colegas;
   - duplicação e vários frameworks fazendo a mesma coisa → medo de conflito (ninguém discute qual usar);
   - erros básicos e renomeações pela metade → falta de comprometimento;
   - código sem testes no repositório → evitar responsabilidade (falta de respeito com o time);
   - código "esperto" que só o autor entende, ou fuga das convenções → interesse individual acima do time.
2. Escolha uma ferramenta por problema para o time inteiro; discuta e decida, em vez de cada um usar a sua. [A]
3. Não aceite código sem teste no repositório. [A]
4. Escreva código que qualquer colega entenda; siga as convenções combinadas ou mude-as em acordo com o time. [A]
5. 99% dos problemas de um projeto são de comunicação (respeito, confiança, empatia); muitos se resolvem numa conversa de 30 segundos. [A]
6. Feedback honesto e diário; guardar críticas para meses depois é covardia de gestor. [A]
7. Técnicas locais (pair programming, TDD, refatoração) não funcionam se a organização continua igual. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Quase todo problema de equipe mora no gerente | Comando e controle, carteirada, microgestão | 2009 | Generalização forte; útil como hipótese a verificar [C] |
| Anos de casa não podem virar imunidade | Vícios e "jeitinhos" | 2009 | Sim |
| "Quer mudar? Mude tudo. Ou nem se dê ao trabalho" | Sistema define comportamento | 2009 | Exagero retórico; mudanças incrementais também funcionam [C] |

## Tecnologias, ferramentas e linguagens citadas
Nenhuma ferramenta específica; práticas XP citadas (pair programming, TDD, refatoração) e o livro "Os 5 Desafios das Equipes" (Lencioni).

## Como o Akita decidiria (heurísticas)
- Se a LLM encontrar o mesmo problema resolvido de três jeitos no código, ela deve propor ao PM escolher um padrão único. [D]
- Se o PM perguntar por que a equipe X entrega mal, ele olharia primeiro para a gestão e a comunicação, não só para os devs. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** sintomas no código como sinal de problemas humanos; testes obrigatórios.
- **Concordo em parte:** checagens de null também vêm de linguagens sem tipos opcionais; hoje tipos não-nulos (Kotlin, TypeScript strict) resolvem parte disso tecnicamente. [C]

## Termos explicados para o PM
- **Checagem de null:** testar "isso existe?" antes de usar; em excesso, indica desconfiança.
- **Anti-padrão:** jeito comum, porém ruim, de resolver algo.
- **Microgerenciar:** controlar cada detalhe do trabalho dos outros.

## Ligações
- Off-Topic: O Manifesto Ágil, ou Como se Tornar o Google — https://akitaonrails.com/2008/10/07/off-topic-o-manifesto-gil-ou-como-se-tornar-o-google/
- [Off-Topic] Autoridade vs Responsabilidade — https://akitaonrails.com/2009/07/05/off-topic-autoridade-vs-responsabilidade/
