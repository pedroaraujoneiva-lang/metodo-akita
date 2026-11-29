# Entendendo a suposta prova da hipótese de Riemann

- **Fonte:** https://akitaonrails.com/2026/11/25/entendendo-a-suposta-prova-da-hipotese-de-riemann/
- **Data:** 25/11/2026 · **Tipo:** ensaio (IA, verificação formal, ceticismo científico)
- **Situação em 2026:** Atual · notícia de nov/2026 ainda em aberto; a lição "compilar não basta: audite o enunciado" é atemporal.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
A prova da Hipótese de Riemann que Levent Alpöge (Anthropic) fez com o Claude (17,4 milhões de linhas de Lean 4) passou em vários verificadores independentes e usa só os axiomas padrão, então mecanicamente quase certamente vale; a acusação de fraude de Nielsen (`anyGeometry := True`) confunde código morto com circularidade; mas o trabalho científico só termina quando a ideia for extraída em matemática legível e reprodutível, e ciência não se decide por torcida nem por autoridade.

## Quando a LLM deve consultar este cartão
- O PM vê manchete de "IA provou X" e pergunta se é verdade ou o que muda.
- Avaliar código gerado por IA que "compila e passa nos testes" mas pode estar vazio (testes `assert true`, predicados sempre verdadeiros).
- Explicar verificação formal (Lean) e a diferença entre checar lógica e checar a especificação.

## Regras práticas
1. "Compilou em Lean" (ou "passou nos testes") não prova nada sozinho: audite as definições e o enunciado; uma premissa impossível escondida prova qualquer coisa. [A]
2. Ao verificar uma prova formal, confira três coisas: zero `sorry`, `#print axioms` mostrando só os axiomas padrão (`propext`, `Classical.choice`, `Quot.sound`) e que o enunciado provado é idêntico à definição oficial (ferramentas de comparação). [A]
3. Se um teorema não recebe hipótese de entrada e prova o tipo pedido sem axiomas extras, partes triviais (`True`, `rfl`) no meio são gordura morta, não fraude; já um "exemplo" que recebe a própria conclusão como premissa é circular. [A]
4. Código de IA gerado em longas iterações acumula andaimes abandonados e código morto; um artefato correto ainda precisa ser podado e compreendido. [A]
5. Não trate provar Riemann como risco para RSA/Bitcoin: RSA depende de fatorar `p × q`, não de contar primos; a ameaça real é computação quântica (Shor). [A]
6. Julgue por clareza e reprodutibilidade, não por autoridade nem por maioria: "ou a explicação é clara, transparente e reprodutível, ou o trabalho ainda não terminou". [A]
7. Reprodutibilidade forte inclui build independente em sandbox sem rede reproduzindo o artefato byte a byte e múltiplos verificadores independentes. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Mecanicamente, a prova quase certamente vale | Vários kernels/verificadores independentes; enunciado igual ao da Mathlib | nov/2026 | Em aberto (depende da comunidade) |
| Nielsen acertou a sujeira e errou a conclusão | O próprio apêndice dela precisa de `(hRH : RiemannHypothesis)` como premissa | nov/2026 | Sim, pelo argumento técnico |
| O comportamento de Alpöge (piada das 250 mil páginas) piorou a recepção | — | nov/2026 | Opinião |
| Na prática, provar Riemann muda quase nada no curto prazo | Torna incondicionais teoremas que "assumem RH/GRH" | Atemporal | Sim |
| Próximo passo é engenharia reversa da caixa-preta para matemática legível | Citando Buzzard, Tao, guias de leitura | nov/2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Lean 4 + Mathlib | Linguagem funcional e assistente de provas (teoremas = tipos, provas = programas) | Verificação formal | Achar que compilar garante a especificação | Qualquer | Atual |
| `#print axioms`, `lake build` | Listar axiomas usados; build reprodutível | Auditar provas | — | — | Atual |
| nanoda, con-leche, con-ron, lean4lean, comparator | Verificadores/checadores independentes | Confirmar provas grandes | — | Rust/Lean | Atual |

## Receitas e comandos
Exemplo dele de prova "válida" de bobagem por premissa impossível [A]:
```lean
def TodoPrimoEhPar : Prop :=
  ∀ n : Nat, (n > 2 ∧ n < 2) → n % 2 = 0
theorem provei_que_todo_primo_eh_par : TodoPrimoEhPar := by
  intro n h
  omega
```
Compila sem `sorry` e sem axiomas; o truque está na definição.

## Como o Akita decidiria (heurísticas)
- Se o PM trouxer manchete de "IA resolveu problema famoso", ele separaria o que foi verificado mecanicamente do que ainda falta (compreensão, revisão por pares). [A]
- Se um agente entregar testes que passam, ele olharia se os testes de fato verificam algo (sem `assert true`, sem premissa vazia). [D, ligando ao caso Sonnet 5.5 do v4]
- Diante de briga de autoridades, ele iria aos artefatos e à reprodutibilidade. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a distinção entre lógica verificada e enunciado auditado é a lição mais útil para programação com IA (testes vazios, especificações erradas).
- **Concordo em parte:** "quase certamente vale" depende de a definição na Mathlib estar certa; ele mesmo reconhece que nunca é literalmente zero.
- **Discordo / alternativa:** este evento é posterior ao meu conhecimento (jun/2026); trate os fatos como relatados e acompanhe a recepção da comunidade matemática. [C]

## Termos explicados para o PM
- **Hipótese de Riemann:** conjectura de 1859 sobre onde ficam os zeros de uma função ligada à distribuição dos números primos.
- **Lean:** linguagem em que o computador confere demonstrações matemáticas passo a passo.
- **`sorry`:** atalho no Lean que pula uma parte da prova (proibido numa prova válida).
- **Axioma:** verdade aceita sem prova; usar axiomas inventados invalida a prova.
- **Tautologia/circularidade:** "provar" algo assumindo o próprio resultado.
- **Curry-Howard:** a ideia de que provas são programas e teoremas são tipos.

## Ligações
- Por que não fazemos provas formais definitivas pra ter código sem bug? — https://akitaonrails.com/2026/10/24/por-que-nao-fazemos-provas-formais-definitivas-de-codigo-sem-bug/
- LLM Benchmark v4: o veredito de open source (seção "Matemática não é programação") — https://akitaonrails.com/2026/10/22/llm-benchmark-v4-o-veredito-de-open-source-ate-out-2026/
