# Quando LLMs não Funcionam pra Programar? Um caso de uso mais real.

- **Fonte:** https://akitaonrails.com/2025/05/01/quando-llms-nao-funcionam-pra-programar-um-caso-de-uso-mais-real/
- **Data:** 01/05/2025 · **Tipo:** relato de experimento
- **Situação em 2026:** Atual (lições) / Histórico (resultado) · o diagnóstico "LLM falha onde há pouco material de treino (linguagem nova, versão nova, API C++ pouco documentada)" segue válido; ele próprio refaz o desafio de Zig em jan/2026 com resultado muito melhor.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Fazer um chat em Zig usando llama.cpp (C++/CUDA) com Aider + Gemini 2.5 Pro: scripts comuns saíram fácil, mas Zig novo e API pouco documentada travaram o modelo, que custou mais de US$ 50 em 4-5 horas sem código funcionando.

## Quando a LLM deve consultar este cartão
- O PM quer usar linguagem/biblioteca muito nova ou pouco popular.
- Decidir quando parar de insistir com o agente.
- Dar ao agente a documentação que ele não tem.
- Nomear um projeto.

## Regras práticas
1. Espere falhas onde há pouco material de treino: linguagens novas (Zig), versões recentes de bibliotecas, APIs C/C++ sem exemplos públicos. O modelo insiste em sintaxe obsoleta. [A]
2. Nesses casos, compile/rode, leia o erro, ache a página da documentação oficial e dê a URL/trecho ao agente. [A]
3. Diga ao agente caminhos exatos de arquivos que ele precisa ler (ex.: `vendor/llama.cpp/include/llama.h`); ele chuta caminhos e entra em laço. [A]
4. Ao fazer bindings (FFI), peça só as funções que vai usar; o modelo tende a mapear o header inteiro e errar tipos (`c_int` vs `i32`). [A]
5. "Compila" não é "funciona": erros de execução só aparecem rodando. Testes são fundamentais. [A]
6. Peça blocos pequenos, incrementais, testando cada um, e diga para não mexer no que já funciona (ele vai mexer mesmo assim; vigie). [A]
7. Se você está repetindo "o que está errado, conserta" sem progresso, pare: ele não vai conseguir. Conte com ~US$ 10/h de tentativa e erro. [A]
8. Leia o stack trace e diga ao modelo o que ignorar e o que focar. [A]
9. Não dê ao projeto nome parecido com projeto famoso (ex.: "my-react"); o modelo confunde com o que viu no treino. [A]
10. Alternativas para ensinar o que o modelo não sabe: RAG com o código-fonte da biblioteca ou LoRA; ajudam, não resolvem. [A]
11. Linguagem instável (Zig em 2025) não é recomendada para projeto de verdade. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Benchmarks como LiveBench testam coisas "idiotas" (comparar CSVs) | Régua baixa | Mai/2025 | Crítica válida a benchmarks simples [C] |
| LLM é bom em "cola" do que viu no treino | Leet Code sai fácil | 2025 | Em parte; modelos de 2026 generalizam melhor, mas a dependência de dados permanece [C] |
| Código de verdade do mercado é fechado; no treino só há código aberto básico e ruim | Risco de processo | 2025 | Opinião discutível [C] |
| "Se a LLM resolve seu problema, seu problema é simples" | — | Mai/2025 | Revisto em 2026, quando ele faz projetos não triviais com agentes [D] |
| Modelos "thinking" comem créditos | Pensamento longo | 2025 | Sim, custo continua relevante |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Zig | Linguagem de sistemas | Experimentos | Produção (instável em 2025) | Linux | Ainda pré-1.0 em 2026, conferir [C] |
| llama.cpp | Biblioteca C/C++ de inferência (GGUF) | Rodar LLM sem Python | — | CUDA | Atual |
| GGUF | Formato de modelo quantizado | llama.cpp/Ollama | — | — | Atual |
| Aider + Gemini 2.5 Pro | Agente + modelo | — | — | OpenRouter | Superados |

## Como o Akita decidiria (heurísticas)
- Se o PM escolher uma tecnologia nova e pouco documentada, ele avisaria que a IA vai render muito menos e que o custo de tentativa e erro sobe. [A]
- Se o agente patinar, ele traria a documentação certa para o contexto ou desistiria cedo. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o diagnóstico de material de treino, caminhos explícitos, bindings mínimos, parar cedo, testes.
- **Concordo em parte:** o desfecho; em jan/2026 ele refaz um "desafio de Zig" com vários LLMs e alguns resolvem (ver cartão "Comparando as principais LLM de 2026").
- **Discordo / alternativa:** a generalização "pesquisadores não sabem como programadores trabalham" é opinião sem dado.

## Correções
| No original | Correto |
|---|---|
| llama.cpp "biblioteca em C" | Núcleo em C/C++ (ggml), com API C (`llama.h`) |
| `int32` em Zig | O tipo em Zig é `i32` |

## Termos explicados para o PM
- **FFI / binding:** ligação para uma linguagem chamar código de outra (ex.: Zig chamando C).
- **Header (`.h`):** arquivo que lista as funções disponíveis numa biblioteca C.
- **Erro de execução (runtime):** erro que só aparece ao rodar, não ao compilar.

## Ligações
- Rant - LLMs vão evoluir pra sempre? · https://akitaonrails.com/2025/05/01/rant-llms-vao-evoluir-pra-sempre-desmistificando-llms-na-programacao/
- Ensinando Zig mais recente pra sua LLM - Treinando LoRas · https://akitaonrails.com/2025/05/03/ensinando-zig-mais-recente-pra-sua-llm-treinando-loras-quase/
- AI Agents: Comparando as principais LLM no Desafio de Zig (2026) · https://akitaonrails.com/2026/01/11/ai-agents-comparando-as-principais-llm-no-desafio-de-zig/
