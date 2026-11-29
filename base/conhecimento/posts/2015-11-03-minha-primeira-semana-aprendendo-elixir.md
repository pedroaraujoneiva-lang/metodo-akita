# Minha primeira semana aprendendo Elixir

- **Fonte:** https://akitaonrails.com/2015/11/03/my-first-week-learning-elixir/
- **Data:** 03/11/2015 · **Tipo:** relato de aprendizado / roteiro de estudo
- **Situação em 2026:** Datado · o roteiro conceitual (FP básica → processos, links e monitors → OTP → Phoenix/Channels) vale; materiais mudaram (Elixir Sips encerrado; GenEvent e GenFSM foram depreciados em favor de GenStage/gen_statem; Poison deu lugar a Jason).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Elixir dá sintaxe parecida com Ruby ao motor do Erlang/OTP; em ~42 horas de estudo dá para assentar os conceitos: imutabilidade, pattern matching, processos leves e supervisão.

## Quando a LLM deve consultar este cartão
- Montar um plano de estudos de uma linguagem nova.
- Avaliar Elixir para sistema concorrente e tolerante a falhas.

## Regras práticas
1. Para aprender linguagem nova: um livro feito de exercícios (Programming Elixir) + documentação oficial + screencasts curtos, praticando tudo. [A]
2. Ordem de conceitos: sintaxe e FP (pattern matching, recursão, imutabilidade, Maps, pipe) → processos, nós, links e monitors → OTP (GenServer, supervisores) → Phoenix e Channels. [A]
3. Espere APIs estáveis antes de investir pesado numa tecnologia; correr atrás de alvo móvel é difícil para iniciante. [A]
4. Cuidado com material antigo: versões anteriores têm APIs diferentes. [A]
5. O difícil em concorrência não é disparar processos, é coordenar, supervisionar, atualizar sem parar e lidar com falhas — é isso que o OTP resolve. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Aprender OTP para ser produtivo é "muito fácil" | Meia dúzia de módulos | 2015 | Básico sim; dominar exige mais [C] |
| Esperou Elixir 1.0 e Phoenix estável antes de investir | Alvo móvel | 2015 | Boa heurística |
| Elixir + BEAM: "não tem combinação melhor" | — | 2015 | Entusiasmo de época |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Elixir, Mix, Hex.pm | Linguagem, build, pacotes | Sistemas concorrentes | — | — | Atuais |
| OTP (GenServer, Supervisor) | Concorrência e tolerância a falhas | Sempre em Elixir | — | BEAM | Atual (GenEvent/GenFSM depreciados) [C] |
| Phoenix (Channels), Ecto | Web, WebSockets, banco | Apps web | — | — | Atuais |
| Elixir Sips, Programming Elixir | Aprendizado | — | Elixir Sips encerrado [C] | — | — |
| HTTPoison, Floki, Poison, Arc, Scrivener | Bibliotecas | — | Poison → Jason; Arc → Waffle [C] | — | Variados |

## Como o Akita decidiria (heurísticas)
- Se o PM precisar de algo muito concorrente e resiliente, ele estudaria Elixir/OTP, mas esperaria versões estáveis e começaria por projeto pequeno. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o roteiro de conceitos.

## Correções
| No original | Correto |
|---|---|
| "green threads, estratégia NxM" | Processos BEAM são leves e agendados pela VM (M:N); não são green threads de SO [C] |

## Termos explicados para o PM
- **Imutabilidade:** dados não mudam depois de criados; cria-se uma cópia nova.
- **Pattern matching:** comparar a forma de um dado para decidir o que fazer.
- **OTP / supervisor:** biblioteca do Erlang para organizar processos que se reiniciam sozinhos quando falham.

## Ligações
- How Fast is Elixir/Phoenix? — https://akitaonrails.com/2015/10/27/how-fast-is-elixir-phoenix/
- Elixir 101 - Apresentando a Sintaxe — https://akitaonrails.com/2015/11/25/elixir-101-introducing-the-syntax/
