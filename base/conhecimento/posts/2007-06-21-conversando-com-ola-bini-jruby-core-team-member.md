# Conversando com Ola Bini (JRuby Core Team Member)

- **Fonte:** https://akitaonrails.com/2007/06/21/conversando-com-ola-bini-jruby-core-team-member/
- **Data:** 21/06/2007 · **Tipo:** entrevista
- **Situação em 2026:** Histórico · bastidores do JRuby 1.0 (Goldspike, Mingle, ThoughtWorks); a defesa de aprender várias linguagens e as críticas ao threading do Ruby seguem relevantes.
- **Marcação:** [A] o Akita diz (ou o entrevistado, indicado) · [D] deduzido · [C] complemento seu

## Em uma frase
Ola Bini explica por que trocou Java por Ruby (Ruby é argila, Java é mármore), o que foi difícil em portar Ruby para a JVM e insiste que ninguém vira bom programador sabendo uma linguagem só.

## Quando a LLM deve consultar este cartão
- Avaliar JRuby (Ruby rodando na JVM) para integrar com sistemas Java.
- Explicar limitações históricas do Ruby (threads, GC, Unicode).
- Plano de estudos: que linguagens aprender além da principal.

## Regras práticas
1. Aprenda linguagens de estilos diferentes (Lisp, Smalltalk, Erlang, Ruby) para programar melhor na sua principal. [A, Bini e Akita]
2. Se o ambiente é Java (servidor de aplicação, bibliotecas Java), JRuby permite rodar Rails dentro da JVM e usar bibliotecas Java. [A]
3. Ao portar ou reimplementar uma linguagem/sistema, o mais difícil são os comportamentos não especificados (casos de borda) e as extensões em C. [A, Bini]
4. Ferramenta (IDE) fraca não é motivo racional para não migrar de linguagem. [A, Bini]

## Decisões e opiniões
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Java é verboso, refatorar aumenta linhas [Bini] | Sistema de tipos inconsistente, generics não ajudaram | 2007 | Em parte: Java 8–21 trouxe lambdas, records, `var` [C] |
| Threads e GC do Ruby MRI são fracos; lock global atrapalha [Bini] | — | 2007 | Em parte: GVL continua, mas Ruby 3 tem Ractors, Fibers e GC geracional [C] |
| Faltam IDEs fortes para Ruby [Akita] | Barreira para quem vem de Java/.NET | 2007 | Superado: RubyMine, VS Code + Ruby LSP [C] |
| Aprender inglês é obrigatório [Akita] | Língua da tecnologia | 2007 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| JRuby | Ruby na JVM, threads reais | Integração com Java, ambiente corporativo JVM | Quando depende de gems com extensão C [D] | JVM (qualquer SO) | Ativo (JRuby 9.4/10) [C] |
| Goldspike, Mongrel na JVM | Rodar Rails em servidor Java | — | — | JVM | Obsoletos; hoje Warbler/Puma [C] |
| Mingle | Gestão ágil (ThoughtWorks) em JRuby | — | — | — | Descontinuado [C] |
| Common Lisp, Emacs | Linguagem/editor do Bini | Estudo; gosto pessoal | — | Qualquer | Nicho |
| NetBeans, Eclipse, IntelliJ | IDEs com suporte a Ruby | — | — | — | Hoje RubyMine/VS Code [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM estiver numa empresa "Java só", JRuby pode ser a porta de entrada para Ruby. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** poliglotismo e inglês.
- **Concordo em parte:** críticas ao Java valem para o Java de 2007; o Java moderno é bem menos verboso.
- **Discordo / alternativa:** —

## Termos explicados para o PM
- **JVM:** máquina virtual do Java; roda Java e outras linguagens (JRuby, Kotlin, Clojure).
- **GC (coletor de lixo):** parte da linguagem que libera memória não usada.
- **Lock global (GIL/GVL):** trava que deixa só uma thread executar código Ruby por vez.

## Ligações
- "Conversando com Evan Phoenix" (Rubinius); "Conversando com John Lam" (IronRuby), mesmo lote.
