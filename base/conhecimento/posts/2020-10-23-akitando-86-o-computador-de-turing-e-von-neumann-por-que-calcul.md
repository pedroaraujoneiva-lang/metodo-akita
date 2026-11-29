# [Akitando] #86 - O Computador de Turing e Von Neumann | Por que calculadoras não são computadores?

- **Fonte:** https://akitaonrails.com/2020/10/23/akitando-86-o-computador-de-turing-e-von-neumann-por-que-calculadoras-nao-sao-computadores/ · vídeo https://www.youtube.com/watch?v=G4MvFT8TGII
- **Data:** 23/10/2020 · **Tipo:** transcrição Akitando #86
- **Situação em 2026:** Atemporal · Teoria da computação e arquitetura Von Neumann são a base de todo computador atual.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Computador é uma máquina universal de Turing que guarda programa e dados na mesma memória (arquitetura Von Neumann); calculadoras reconfiguráveis não são computadores, e "Turing completo" quer dizer capaz, não eficiente.

## Quando a LLM deve consultar este cartão
- Modelar estados de um processo (pedido, pagamento, cadastro, envio) como máquina de estados.
- Discussões do tipo "a linguagem X é Turing completa?" ou "dá para fazer isso em SQL/regex/HTML?".
- Escolher ferramenta: capacidade teórica x eficiência prática.
- Explicar ao PM o que é CPU, RAM, programa armazenado, emulação.

## Regras práticas
1. Quando um processo tem estados finitos e transições claras (ex.: pedido aguardando pagamento → pago → enviado → entregue), modele como máquina de estados finitos explícita, com tabela de estados e transições; toda linguagem tem bibliotecas para isso. [A conceito e exemplo · D regra]
2. Não escolha linguagem por ser "Turing completa": praticamente todas são. Escolha pela eficiência para o caso de uso. [A]
3. "Capaz" não é "eficiente": dá para emular um PC inteiro em JavaScript, mas isso não torna JavaScript a ferramenta certa para tudo. [A]
4. Não use expressão regular para estruturas que exigem contagem ou aninhamento (HTML, parênteses balanceados); regex é linguagem regular e só anda numa direção. [A base · D regra]
5. Discussão sobre "Turing completo" sem prova de memória ilimitada é perda de tempo; foque no problema real. [A]
6. Programa e dado são a mesma coisa na memória: isso permite emuladores, interpretadores e também ataques (dado tratado como código). [A base · D consequência de segurança]
7. Lembre que computador não representa todos os números: muitos só são aproximados (ponto flutuante). [A base · C ponto flutuante]
8. Para ter ídolo, mire alto (Von Neumann), não em CEO de startup ou influenciador. [A, opinião pessoal]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Babbage, ENIAC, Colossus, Z3 não são computadores, são "calculadoras glorificadas" | Não guardavam programa junto com os dados nem simulavam outra máquina | Histórico | Em parte: o ENIAC tinha desvio condicional e é considerado Turing completo em teoria, embora sem programa armazenado no início [C] |
| Turing e Von Neumann são os verdadeiros pais da computação | Turing deu o rigor matemático; Von Neumann, a arquitetura (EDVAC, 1945) | Atemporal | Sim, com ressalva de que a autoria do relatório do EDVAC é disputada (Eckert e Mauchly) [C] |
| Debate "é Turing completo?" é acadêmico | Para engenheiro importa eficiência | Atemporal | Sim |
| SQL, HTML, XML e regex não são Turing completos | Classes de linguagem mais restritas | 2020 | SQL com CTE recursiva (padrão SQL:1999) é Turing completo; HTML e regex não [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Turing Machine Visualization (site) | Simular máquinas de Turing | Estudo | — | Navegador | Conferir se ainda no ar |
| PCjs / emuladores em JavaScript | Rodar PC antigo no navegador | Demonstração, nostalgia | Produção | Navegador | Ativos |
| Bibliotecas de máquina de estado | Modelar fluxos de negócio | Pedidos, aprovações, workflows | Fluxo trivial de 2 estados [C] | Qualquer linguagem | Atuais (ex.: AASM em Ruby, XState em JS) [C] |
| Expressões regulares | Casar padrões de texto | Validar formatos simples, buscar | Analisar HTML/linguagens aninhadas | Qualquer | Atual |
| Brainfuck | Exemplo de "Turing tarpit" | Curiosidade | Sempre | — | Piada séria |

## Como o Akita decidiria (heurísticas)
- Se o PM descrever um fluxo com várias etapas e status, ele tenderia a desenhar a máquina de estados antes de codar. [D]
- Se alguém propuser trocar de linguagem porque "a outra consegue fazer mais", ele responderia que todas conseguem; a questão é eficiência. [A]
- Se o PM perguntar se dá para fazer algo em SQL ou regex, ele pensaria primeiro se a classe de problema cabe naquela ferramenta. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** máquina de estados para fluxos de negócio; capacidade ≠ eficiência; programa armazenado como definição prática de computador.
- **Concordo em parte:** a régua "não é computador" é rígida. Historiadores costumam chamar ENIAC e Z3 de computadores (de primeira geração); a distinção útil é "programa armazenado". [C]
- **Alternativa:** para o PM, a lição prática é só a das máquinas de estado e a de não brigar por rótulos; o resto é cultura geral. [C]

## Correções
| No original | Correto |
|---|---|
| Zuse "conterrâneo de Turing" | Contemporâneo (Zuse era alemão; Turing, britânico) |
| "Linear Bounded Automations" | Linear Bounded Automata (autômato linearmente limitado) |
| SQL não é Turing completo | SQL com CTE recursiva é Turing completo [C] |
| Turing ficou um ano em Princeton (1936-37) | Ficou de 1936 a 1938, onde fez o doutorado |
| ENIAC "não era computador" | Tinha desvio condicional; foi adaptado em 1948 para programa armazenado (opinião do Akita, não consenso) [C] |

## Termos explicados para o PM
- **Máquina de Turing:** modelo matemático mínimo de computador: uma fita, uma cabeça que lê/escreve e uma tabela de regras.
- **Máquina universal:** máquina que simula qualquer outra; é o que chamamos de computador.
- **Turing completo:** capaz de computar tudo que é computável (dado tempo e memória).
- **Arquitetura Von Neumann:** CPU (unidade lógica + controle), memória com programa e dados juntos, entrada e saída.
- **Máquina de estados finitos:** sistema com lista fechada de situações e regras de passagem entre elas; como os status de um pedido.
- **Expressão regular (regex):** padrão para buscar texto, ex.: "três dígitos, ponto, três dígitos".

## Ligações
- Akitando #80 (6502, CPU por dentro): https://akitaonrails.com/2020/06/04/akitando-80-o-guia-hardcore-de-introducao-a-computacao/
- Akitando #87 (Turing completo, emuladores, M1): https://akitaonrails.com/2020/11/27/akitando-87-turing-complete-emuladores-e-o-chip-arm-m1/
- Akitando #117 (compilada x interpretada): https://akitaonrails.com/2022/04/15/akitando-117-linguagem-compilada-vs-interpretada-qual-e-melhor/
