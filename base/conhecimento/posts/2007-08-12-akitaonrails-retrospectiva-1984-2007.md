# AkitaOnRails, Retrospectiva 1985-2007

- **Fonte:** https://akitaonrails.com/2007/08/12/akitaonrails-retrospectiva-1984-2007/
- **Data:** 12/08/2007 · **Tipo:** ensaio (autobiográfico)
- **Situação em 2026:** Pessoal · a trajetória é história pessoal, mas as lições sobre aprendizado contínuo e decisão sem dogma são atemporais.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Experiência vem de muito tempo de esforço consciente para aprender de tudo, sem dogma de tecnologia; o que o contrataram para Rails foi o acúmulo de 22 anos, não o ano de Rails.

## Quando a LLM deve consultar este cartão
- O PM pergunta "qual tecnologia é a certa?" ou propõe escolher algo por moda ou por torcida.
- Avaliar um termo de mercado que parece novo (SOA, ESB, "Ajax", "Web Services") e pode ser nome novo para coisa velha.
- Integrar sistemas de fornecedores diferentes (SAP, Java, sistemas legados).
- Explicar ao PM por que conhecer fundamentos (protocolos, endianness, regex, SQL, Unix) paga dividendos.

## Regras práticas
1. Escolha o caminho analisando os fatos que você conhece; ao aprender algo novo, refaça a análise e revise o caminho. [A]
2. Não descarte tecnologia por preconceito ou "time": a função é resolver o problema dentro das restrições dadas, qualquer que seja a plataforma. [A]
3. Desconfie de sigla nova para coisa velha. Integração (EAI) existe desde o segundo computador; trocar o nome não resolve o problema. [A]
4. Aprenda fundamentos que se repetem: SQL, expressões regulares, Unix, protocolos, ordem de bytes, criptografia. Eles voltam em todo projeto. [A exemplos · D regra]
5. Restrição ensina a otimizar: com pouco recurso você aprende a não desperdiçar. [A]
6. Em segurança, "nunca é demais ser paranoico". [A]
7. Integração entre sistemas híbridos falha mais por falta de vontade de aprender o lado do outro do que por tecnologia. Quem integra precisa estudar os dois lados. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Dogmas são inúteis | Racionalidade e disciplina aumentam as chances de acerto | 2007 | Sim |
| SOA/ESB são "bullshit de vendedor" | Integração sempre existiu; é renomeação | Auge do SOA corporativo (2005-2007) | Em parte: a crítica ao marketing vale; mensageria e barramentos ainda têm uso real [C] |
| Certificação PMP/CMMi foi perda de tempo para ele | Não gosta do método nem de "muita conversa" | Pessoal | Opinião pessoal |
| Não ter estudado C/Assembler foi "grave erro" | Falta de base de baixo nível | 2007 | Coerente com o Akitando #80 (2020) [D] |
| Não vai estagnar no Ruby | Quem só sabe meia dúzia de pratos é autômato, substituível | 2007 | Sim; ele depois estudou Elixir, Crystal, Go etc. no próprio blog [D] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Subversion (SVN) | Controle de versão | Era a aposta dele em 2004 | Hoje, use Git [C] | Qualquer | Superado pelo Git |
| Clipper, dBase, FoxPro, Delphi, ASP, VB/DCOM, ABAP | Linguagens da trajetória | Só contexto histórico/legado | Projeto novo | DOS/Windows/SAP | Legado |
| Regex | Busca e transformação de texto | Sempre que houver texto estruturado | Quando um parser real é mais claro [C] | Qualquer | Atual |
| Linux (RedHat) / Unix | Servidor e ferramental | Base de servidor | — | Linux | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para adotar algo porque "todo mundo está falando", ele perguntaria quais fatos sustentam a escolha e se é coisa velha com nome novo. [D]
- Se o PM pedir para integrar dois sistemas de fornecedores diferentes, ele estudaria os protocolos de ambos em vez de esperar um "especialista" de cada lado. [D]
- Se o PM perguntar se precisa de certificação para contratar alguém, ele daria mais peso a experiência prática do que a certificados. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** aprendizado contínuo, decisão por fatos, desconfiança de buzzword.
- **Concordo em parte:** "certo e errado é cara ou coroa" é retórico; com dados e testes dá para errar bem menos que 50%.
- **Discordo / alternativa:** a crítica a métodos de gestão é pessoal; para um PM que coordena equipe, práticas leves de gestão (backlog, entregas curtas) têm valor real. [C]

## Termos explicados para o PM
- **EAI / SOA / ESB:** nomes corporativos para "fazer sistemas diferentes conversarem", geralmente via um barramento central de mensagens.
- **Big/Little Endian:** a ordem em que os bytes de um número são gravados; sistemas diferentes podem usar ordens opostas.
- **BBS:** sistemas de mensagens por modem, antes da internet popular.

## Ligações
- Akitando #61 - Meus Primeiros 5 Anos (1990-1995): https://akitaonrails.com/2019/09/12/akitando-61-meus-primeiros-5-anos-1990-1995/
- [Off-Topic] Disney, História do Computador e o Encarte Perdido: https://akitaonrails.com/2011/09/25/off-topic-disney-historia-do-computador-e-o-encarte-perdido/
- Retrospectiva on Rails - 10 Anos: https://akitaonrails.com/2014/08/26/retrospectiva-on-rails-10-anos-e-muito-mais/
