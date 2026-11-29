# [Akitando] #22 - Blockchains servem pra Eleições?

- **Fonte:** https://akitaonrails.com/2018/10/30/akitando-22-blockchains-servem-pra-eleicoes/ · vídeo https://www.youtube.com/watch?v=KXG-upUkSZE
- **Data:** 30/10/2018 · **Tipo:** transcrição Akitando #22
- **Situação em 2026:** Atemporal · a análise (blockchain garante integridade, não sigilo; não existe bala de prata; resolva o problema, não encaixe a tecnologia) não envelheceu; o contexto eleitoral de 2018 é histórico.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Blockchain é "um banco de dados primitivo e glorificado" que troca desempenho por consistência e imutabilidade; serve para votações privadas com voto público (ex.: acionistas), não para eleições públicas com voto secreto, e querer encaixar a tecnologia no problema é o erro clássico.

## Quando a LLM deve consultar este cartão
- O PM propõe usar blockchain (ou qualquer tecnologia da moda) em um processo.
- Escolher banco de dados avaliando trade-offs (consistência x escala x desempenho).
- Projetar sistemas de votação, auditoria, registro ou cartório digital.
- Avaliar "especialistas" e notícias técnicas.

## Regras práticas
1. Comece pelo problema e escolha a solução adequada, mesmo que não seja a tecnologia preferida; "para quem só conhece martelo, todo problema é prego". [A]
2. Não existe bala de prata; desconfie de pacotes que juntam todos os hypes (ele cita a stack MEAN como "abominação"). [A]
3. Toda arquitetura é troca: NoSQL trocou consistência por escala; blockchain troca desempenho por consistência e imutabilidade. Diga o que se perde. [A]
4. Use blockchain quando precisar de registro imutável, com consenso e sem um dono único (ex.: substituir cartório, voto de acionistas). Para dados comuns, um banco tradicional resolve. [A + D]
5. Imutabilidade não garante que o dado entrou correto: se a origem estiver comprometida (malware, erro), o registro errado fica para sempre. [A, citando o FAQ de Diego Aranha]
6. Registros append-only com timestamp e endereços rastreáveis quebram sigilo; nunca use blockchain onde o anonimato é requisito. [A]
7. Em processos críticos e raros (eleição a cada 4 anos), se houver dúvida razoável, volte ao método mais confiável e compreensível por qualquer pessoa (no caso, ele defende o voto em papel). [A]
8. "Especialista" é quem outros reconhecem após anos de estudo, publicação e resultados irrefutáveis; ninguém deveria se autointitular. [A]
9. Compare fontes, inclusive versões da Wikipedia em idiomas diferentes; as diferenças revelam lacunas. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Blockchain é um NoSQL com objetivo diferente | Alta consistência em troca de desempenho | 2018 | Sim, ótima analogia [C] |
| Blockchain não serve para eleição pública com voto secreto | Integridade sim, sigilo não | 2018 | Sim |
| O problema da urna é o processo, não só a máquina | Quem garante que o binário é o do código auditado? | 2018 | A discussão continua; é opinião técnica dele com base em Aranha [D] |
| Voto em papel é o método confiável | Compreensível por qualquer cidadão | 2018 | Opinião; tema politizado no Brasil, tratar com neutralidade [C] |
| Hype de blockchain lembra o de NoSQL em 2010 | Nomes pomposos, balas de prata | 2018 | Sim; e o de IA em 2023-26 também [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Blockchain (proof of work) | Registro imutável com consenso | Propriedade digital, registros sem dono único | Dados comuns, sigilo, alto volume | — | Nicho maduro [C] |
| Ethereum/Solidity, IOTA (DAG), Cardano, Tezos, Lightning, Plasma, Omni/Tether | Variações de blockchain | — | — | — | Ethereum e Lightning seguem; vários outros perderam força [C] |
| MongoDB, Redis, CouchDB, Riak, Cassandra | NoSQL | Casos específicos (cache: Redis) | Como substituto padrão de SQL | — | Redis e MongoDB seguem; Riak/CouchDB nicho [C] |
| Stack MEAN | Mongo+Express+Angular+Node | — | Escolha por hype | — | Em desuso [C] |
| PostgreSQL, MySQL | Bancos SQL | Padrão para a maioria dos sistemas | — | Qualquer | Atuais [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "vamos colocar isso em blockchain", ele perguntaria: precisa de imutabilidade sem dono único? Os dados podem ser públicos? Se não, banco tradicional com trilha de auditoria. [A/D]
- Se o PM trouxer um "especialista" autointitulado, ele pediria publicações e resultados verificáveis. [A]
- Se uma decisão crítica tiver dúvida razoável, ele escolheria o método mais simples e verificável. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a distinção integridade x sigilo e o princípio "problema primeiro, tecnologia depois".
- **Concordo em parte:** "banco de dados primitivo" subestima avanços (provas de conhecimento zero, layer 2), mas para sistemas de negócio comuns a conclusão continua certa. [C]
- **Discordo / alternativa:** a parte sobre urnas brasileiras é tema politizado; a LLM deve se limitar ao argumento técnico e não tomar posição política. [C]

## Correções
| No original | Correto |
|---|---|
| "Bozonaro" | Grafia jocosa do nome Bolsonaro; usar o nome correto [C] |
| "não-fungibilidade" usada como sinônimo de propriedade única e imutabilidade | Correto em espírito; tecnicamente, Bitcoin é fungível; não fungíveis são tokens únicos (NFTs). O ponto dele é a escassez digital verificável [C] |

## Termos explicados para o PM
- **Append-only:** só se acrescenta registro novo, nunca se altera o antigo (como um livro-caixa a caneta).
- **Consenso bizantino / proof of work:** forma de muitos computadores concordarem sem confiar uns nos outros.
- **ACID:** garantias de banco de dados (atomicidade, consistência, isolamento, durabilidade).
- **Bala de prata:** solução mágica que resolveria tudo; não existe.

## Ligações
- [Akitando] #20 - Malta: A Ilha do Blockchain: https://akitaonrails.com/2018/10/23/akitando-20-malta-a-ilha-do-blockchain/
- Entrevista com Jan Lehnardt e Chris Anderson do CouchDB (2008, a fase NoSQL): https://akitaonrails.com/2008/11/19/entrevista-com-jan-lehnardt-e-chris-anderson-do-couchdb/
