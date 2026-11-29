# [Akitando] #66 - Entendendo Supremacia Quântica

- **Fonte:** https://akitaonrails.com/2019/11/06/akitando-66-entendendo-supremacia-quantica/ · vídeo https://www.youtube.com/watch?v=uaKWBl49mUI
- **Data:** 06/11/2019 · **Tipo:** transcrição Akitando #66
- **Situação em 2026:** Datado · os conceitos (bit, portas lógicas, qubit, superposição, entrelaçamento, decoerência, Shor, Grover) continuam corretos; o estado da arte mudou: o NIST padronizou criptografia pós-quântica em 2024 (ML-KEM, ML-DSA), o Google apresentou o chip Willow (105 qubits, 2024) com avanços em correção de erros, e as estimativas de qubits para quebrar RSA-2048 caíram.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
A "supremacia quântica" do Google (2019, 53 qubits) não ameaçava a criptografia: quebrar RSA exige milhares de qubits lógicos estáveis, a decoerência é o grande obstáculo, criptografia simétrica (AES) resiste, e um computador quântico será um acelerador especializado (QPU) ao lado da CPU, não um substituto; e "quântico" no mundo macroscópico é pseudociência.

## Quando a LLM deve consultar este cartão
- O PM pergunta se computação quântica torna a criptografia do sistema insegura.
- Avaliar promessas "quânticas" em produtos ou notícias.
- Explicar ao PM bits, portas lógicas, por que GPU não substitui CPU.
- Planejar criptografia de longo prazo (dados que precisam ficar secretos por décadas).

## Regras práticas
1. Desconfie de manchetes: mídia vende drama; vá à fonte (paper) e às respostas de especialistas. [A]
2. O ônus da prova é de quem afirma; correlação anedótica não é prova. "Quântico" aplicado a energia, consciência ou coaching é bobagem. [A]
3. Criptografia assimétrica baseada em fatoração (RSA) é a vulnerável ao algoritmo de Shor; simétrica (AES) não é quebrada por Shor, e Grover só reduz a margem (use chaves de 256 bits). [A + C 256 bits]
4. A barreira real é ruído/decoerência; sem correção de erros em larga escala, não há quebra prática. [A]
5. Pense em QPU como GPU: acelerador para tarefas específicas, coordenado pela CPU. [A]
6. Nem todo trabalho paraleliza (Lei de Amdahl); mais núcleos têm limite de ganho. [A]
7. Estude lógica booleana e aritmética binária: são a base de tudo (NAND constrói todas as outras portas; somador = XOR + AND). [A]
8. Para experimentar, use simuladores (Qiskit, IBM Quantum). [A]
9. Para sistemas com dados que precisam permanecer secretos por muitos anos, planeje migrar para algoritmos pós-quânticos padronizados (risco "colher agora, decifrar depois"). [C]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Estamos a "algumas décadas" de computação quântica útil para quebrar criptografia | Ruído e decoerência | 2019 | Incerto; estimativas encurtaram (ex.: Gidney 2025: menos de 1 milhão de qubits físicos para RSA-2048, conferir), mas ainda não há máquina capaz [C] |
| A IBM respondeu que o Summit faria em 2,5 dias, não 10 mil anos | Escrever os 2^53 estados em disco | 2019 | Histórico |
| Opinião não tem valor; só o demonstrável cientificamente | Método científico | — | Sim |
| Computador quântico não vai rodar Linux nem substituir CPU | Hardware especializado | 2019 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Qiskit (Python) + OpenQASM | Programar/simular circuitos quânticos | Estudo | Produção comum | Qualquer (Python) | Atual (Qiskit 1.x/2.x) [C] |
| IBM Q Experience | Rodar em hardware quântico real | Estudo | — | Web | Atual (IBM Quantum Platform) [C] |
| RSA | Criptografia assimétrica | Legado | Novos sistemas de longo prazo (preferir ECC e planejar PQC) [C] | — | Atual, com prazo de migração |
| AES | Criptografia simétrica | Dados em repouso e em trânsito | — | — | Atual (AES-256) |
| ML-KEM / ML-DSA | Criptografia pós-quântica | Planejamento de longo prazo | — | — | Padrões NIST 2024 [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM se assustar com notícia de "supremacia quântica", ele explicaria que a criptografia atual não está quebrada e que o gargalo é a decoerência. [A]
- Se um fornecedor vender solução "quântica" para problema comum, ele exigiria demonstração. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** ceticismo com mídia e pseudociência; QPU como acelerador; AES resiste.
- **Concordo em parte:** "décadas de distância": a direção é certa, mas o risco para dados de longa vida justifica migração gradual para pós-quântico já (navegadores e mensageiros já adotam híbridos). [C]
- **Discordo / alternativa:** nada central.

## Correções
| No original | Correto |
|---|---|
| "O Brasil produz mais de 230 toneladas de arroz" | A produção é da ordem de 10–11 milhões de toneladas por ano; o cálculo seguinte fica errado [C] |
| Teste do Google como "gerador de números verdadeiramente aleatórios" | Foi amostragem de circuitos aleatórios (random circuit sampling) [C] |
| "4000 qubits" para quebrar RSA | Seriam ~4000 qubits **lógicos** (corrigidos), o que exige muito mais qubits físicos [C] |
| "Manipulamos a aleatoriedade do princípio da incerteza de Heisenberg" | A computação quântica usa superposição e interferência de amplitudes; o princípio da incerteza não é o mecanismo [C] |

## Termos explicados para o PM
- **Qubit:** bit quântico; pode estar em superposição de 0 e 1 até ser medido.
- **Superposição / entrelaçamento:** estado combinado / dois qubits correlacionados mesmo distantes (sem transmitir informação).
- **Decoerência:** o qubit perde o estado quântico por interferência do ambiente.
- **Algoritmo de Shor:** fatora números grandes rápido num computador quântico, ameaçando RSA.
- **Criptografia pós-quântica:** algoritmos clássicos que resistem a computadores quânticos.
- **Lei de Amdahl:** a parte que não paraleliza limita o ganho total.

## Ligações
- Akitando #67 - Entendendo Conceitos Básicos de CRIPTOGRAFIA (Parte 1): https://akitaonrails.com/2019/11/21/akitando-67-entendendo-conceitos-basicos-de-criptografia-parte-1-2/
- Como o Bitcoin Força Consenso entre os Generais Bizantinos?: https://akitaonrails.com/2017/11/01/como-o-bitcoin-forca-consenso-entre-os-generais-bizantinos/
- Akitando #80 (portas lógicas e CPU): cartão `conhecimento/akitando-080.md`
