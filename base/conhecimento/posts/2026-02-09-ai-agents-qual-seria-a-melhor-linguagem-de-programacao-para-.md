# AI Agents: Qual seria a melhor Linguagem de Programação para LLMs?

- **Fonte:** https://akitaonrails.com/2026/02/09/ai-agents-qual-seria-a-melhor-linguagem-de-programacao-para-llms/ · protótipo: https://github.com/akitaonrails/pact-lang
- **Data:** 09/02/2026 · **Tipo:** ensaio (experimento mental, maior parte gerada pelo Claude)
- **Situação em 2026:** Atual (como especulação) · ideia exploratória; a parte prática útil hoje é "especificação forte + tipos + efeitos explícitos + testes dão melhor feedback ao agente".
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita · [IA] texto gerado pelo Claude/GPT que ele publicou

## Em uma frase
Se humanos não vão mais escrever código, vale mais investir em especificação detalhada (o que e por quê) e em linguagens com tipos fortes, efeitos explícitos, retornos exaustivos e contratos, que dão feedback verificável ao agente; o Claude até gerou um protótipo de compilador (PACT) em Rust.

## Quando a LLM deve consultar este cartão
- Escolher linguagem para um projeto que será escrito majoritariamente por agentes.
- Escrever especificação para o agente (o PM como "autor de restrições").
- Justificar ao PM por que tipos, testes e contratos ajudam a IA.

## Regras práticas
1. Com geração de código barata, invista na especificação: domínio, campos e validações, entradas e saídas de cada endpoint (incluindo erros com códigos), restrições (latência, leitura/escrita, idempotência), qualidade e rastreabilidade (testes exigidos). [A ideia · IA exemplo YAML]
2. A especificação descreve o quê e o porquê, não o como (sem banco, framework, estrutura de arquivos). [IA]
3. Prefira, para agentes, linguagens com feedback forte de máquina: tipos estáticos, `Result`/retornos explícitos com `match` exaustivo, efeitos explícitos (Rust, Haskell, F*, Lean, Dafny); dinâmicas com convenções implícitas exigem mais simulação mental do modelo. [A intuição · IA ranking]
4. Evite comportamento oculto (conversões implícitas, sobrecarga ambígua, "mágica" de convenção) quando o objetivo é o agente raciocinar corretamente. [IA]
5. Rastreabilidade ajuda: ligar cada parte do código ao requisito e ao teste que a justificam. [IA]
6. Fazer um compilador não é feito impressionante; é matéria de faculdade. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| A linguagem ideal para máquinas é a de pior ergonomia para humanos (funcional, tipada, verbosa) | Intuição confirmada por Claude e GPT ("achismo" do modelo) | Fev/2026 | Especulação |
| Parece inevitável no longo prazo humanos escreverem especificações e a IA, o código | Gerar código ficou trivial | 2026 | Especulação |
| Não testou o compilador PACT; só deixou o Claude fazer e publicou | — | 2026 | Protótipo não verificado |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Lean 4, F*, Idris 2, Dafny | Verificação formal/especificação | Pesquisa, sistemas críticos | Projeto comum (curva íngreme) | — | Atual |
| Rust, Haskell | Tipos fortes, retornos explícitos | Agentes com feedback do compilador | — | — | Atual |
| Elixir/Erlang (OTP) | Supervisão, `{:ok,_}/{:error,_}` | Sistemas concorrentes | — | — | Atual |
| Ada/SPARK, Scala 3 | Contratos / efeitos | Nichos | — | — | Atual |
| PACT (protótipo) | Linguagem "para LLMs" → gera Rust | Curiosidade | Qualquer uso real | Rust | Não testado |

## Como o Akita decidiria (heurísticas)
- Se o projeto do PM será feito por agentes, ele valorizaria linguagem com compilador/linters/testes fortes para dar feedback (como escolheu Go no TV Clipboard). [D]
- Se o PM quiser começar algo novo com IA, ele pediria uma especificação clara antes. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** especificação forte e feedback de máquina ajudam agentes.
- **Concordo em parte:** linguagens obscuras de verificação têm pouco material de treino, o que piora o desempenho do modelo (lição do próprio Akita com Zig); o meio-termo prático é linguagem popular com tipos fortes (TypeScript, Rust, Go, Kotlin) [C].
- **Discordo / alternativa:** grande parte do post é texto do Claude, não opinião do Akita; não atribuir as afirmações [IA] a ele.

## Termos explicados para o PM
- **AST:** árvore que representa a estrutura do código para o compilador.
- **Efeitos:** o que uma função faz além de calcular (ler rede, gravar banco).
- **Função total:** sempre termina e sempre retorna, sem travar ou quebrar.
- **Especificação formal:** descrição precisa que uma máquina consegue checar.

## Ligações
- RANT: IA acabou com os programadores? · https://akitaonrails.com/2026/02/08/rant-ia-acabou-com-programadores/
- Vibe Code: TV Clipboard (escolha de Go pelo feedback) · https://akitaonrails.com/2026/01/28/vibe-code-eu-fiz-um-appzinho-100-com-glm-4-7-tv-clipboard/
