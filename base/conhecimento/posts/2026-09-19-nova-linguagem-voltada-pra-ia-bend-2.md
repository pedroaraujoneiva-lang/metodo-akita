# Nova linguagem voltada pra IA acabou de ser lançada: Bend 2

- **Fonte:** https://akitaonrails.com/2026/09/19/nova-linguagem-voltada-pra-ia-bend-2/
- **Data:** 19/09/2026 · **Tipo:** review + experimento prático
- **Situação em 2026:** Atual · review do 2º dia de vida da linguagem; o critério dele para escolher linguagem (ecossistema) e o padrão "guarda provada" são duráveis; o estado do Bend muda rápido.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Bend 2 (Victor Taelin) promete velocidade de C, GPU e provas formais contra erros de IA; portando projetos reais, ele achou o checker excelente e o padrão "provar uma guarda pequena" útil, mas stdlib e ecossistema de brinquedo; linguagem se escolhe pelo ecossistema, e por isso ele segue em Rust.

## Quando a LLM deve consultar este cartão
- PM pergunta por linguagem "feita para IA" ou se vale adotar linguagem nova.
- Partes críticas que testes cobrem mal (alocadores, quotas, rate limiters, regras de jogo, parsers com round-trip, merge de CRDT, políticas de acesso).
- Integrar código com bibliotecas em C (FFI) e entender onde garantias acabam.

## Regras práticas
1. Escolha linguagem pelo tamanho do ecossistema que você não precisa escrever à mão, não pela elegância; com LLM escrevendo, sintaxe ruim (Rust) é tolerável em troca de desempenho, garantias e crates. [A]
2. Não adote linguagem recém-lançada para projeto real: espere stdlib, bibliotecas e uma "killer app". [A]
3. Para provar algo em código real, isole uma guarda pequena que não confia no algoritmo não provado (o algoritmo propõe, a guarda corta o excesso); a lei vale mesmo se a proposta for lixo. [A]
4. Faça teste de mutação para medir se seus testes pegam bugs: um off-by-one passou nos exemplos e só a prova pegou. [A]
5. Garantias acabam na fronteira do FFI/`unsafe`: o código C do outro lado é "ato de fé"; mantenha essa fronteira mínima. [A]
6. Feedback rápido (checker de 0,1 s com linha exata) é o formato ideal para agentes iterarem. [A]
7. Leia benchmarks com cuidado: o port fazia menos coisas; nenhum número mostrou Bend mais rápido que Rust no mesmo trabalho. [A]
8. Para desempenho puro, hoje é mais fácil ir direto para C com LLM escrevendo do que adotar linguagem nova. [A]
9. Cada lacuna num ecossistema novo é oportunidade de contribuição open source de impacto. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Ótimo um brasileiro fazendo design sério de linguagem | pouca pesquisa de ponta no Brasil | — | Opinião |
| Bend 2 é verificação de software (perto de Dafny/F*/Liquid Haskell), não assistente de prova para matemática | sem táticas, sem mathlib, `Type : Type` | — | Sim |
| Falta stdlib (TLS, HTTP, DNS, stdin, hora de parede), ABI de efeitos estável, saída como biblioteca | precisou de 8 efeitos em C escritos à mão | set/2026 | Datado (pode mudar) |
| Críticas externas aos benchmarks são sérias | Nezk (checker pula elaboração), Liam Powell (SPARK prova o mesmo automaticamente) | — | Sim |
| Taelin deveria reescrever software popular em Bend para provar valor | before/after real vale mais que demos | sugestão dele | Opinião |
| Zig sofre por falta de construção de ecossistema e autor difícil | — | opinião | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Bend 2 (v2.0.16) | Núcleos puros provados, GPU | Experimentos, kernels verificados | Apps comuns, webapp, mobile | clang, Metal, CUDA | Recém-lançado |
| Rust | Linguagem principal dele para ferramentas | Ferramentas, CLI, sistemas | — | — | Atual |
| Lean 4, Rocq/Coq, Isabelle | Assistentes de prova | Matemática | Aplicações | — | Atual |
| Dafny, F*, Liquid Haskell, SPARK/Ada | Verificação de software | Código crítico | — | — | Atual |
| mise | Fixar versão de ferramentas | Sempre | — | — | Atual |

## Receitas e comandos
- Divisão `LAWS.bend` (humano escreve invariantes) / `PROOF.bend` (IA escreve provas); `bend PROOF.bend` como portão de commit. "LAWS.bend é um AGENTS.md com respaldo matemático" (pitch do Bend). [A]

## Como o Akita decidiria (heurísticas)
- Se o PM quiser escrever o produto numa linguagem nova "feita para IA", ele usaria uma linguagem com ecossistema maduro e talvez isolaria um núcleo crítico. [A]
- Se uma regra de negócio é crítica e testes cobrem mal, ele consideraria uma guarda verificável/isolada. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** ecossistema decide; guarda isolada; teste de mutação; fronteira de FFI.
- **Concordo em parte:** para o PM, verificação formal é exagero na maioria dos casos; testes de propriedade (property-based) dão parte do benefício com ferramentas maduras. [C]
- **Discordo / alternativa:** nada. Bend 2 é posterior ao meu conhecimento; conferir estado atual.

## Termos explicados para o PM
- **Prova formal:** demonstração matemática, checada por programa, de que o código respeita uma regra.
- **Invariante / lei:** regra que deve valer sempre (ex.: o orçamento nunca é ultrapassado).
- **FFI:** ponte para chamar código de outra linguagem (geralmente C).
- **Teste de mutação:** introduzir bugs de propósito para ver se os testes percebem.
- **Stdlib:** biblioteca padrão que vem com a linguagem.

## Ligações
- Repositório do experimento: https://github.com/akitaonrails/bend-tests
- Cartão 2026-10-11 (existem linguagens melhores para programar com LLMs?).
