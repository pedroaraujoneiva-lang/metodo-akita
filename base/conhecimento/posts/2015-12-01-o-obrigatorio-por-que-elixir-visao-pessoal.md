# O Obrigatório "Por Que Elixir?" - Visão Pessoal

- **Fonte:** https://akitaonrails.com/2015/12/01/o-obrigatorio-por-que-elixir-visao-pessoal/
- **Data:** 01/12/2015 · **Tipo:** ensaio (opinião fundamentada)
- **Situação em 2026:** Datado em parte · os argumentos centrais (imutabilidade, processos isolados, scheduler preemptivo, supervisão, "não programe defensivamente") continuam válidos; o panorama de linguagens mudou (JS tem async/await desde 2017, a BEAM ganhou JIT em 2021, o Elixir está adotando tipagem gradual, RubyMotion e Node-Webkit perderam relevância).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para web com muita concorrência, tempo real e necessidade de confiabilidade, Erlang/OTP tem a melhor base (dados imutáveis, processos isolados, scheduler que reparte CPU sozinho, supervisores, hot swap), e o Elixir torna isso acessível; mas não é exclusivo: Rails continua para o site comum e Elixir entra onde há concorrência.

## Quando a LLM deve consultar este cartão
- Escolher linguagem/plataforma para um projeto (web, mobile, desktop, games, ferramentas de linha de comando).
- O PM quer chat, notificações em tempo real, muitos usuários simultâneos.
- Discutir tipagem estática × dinâmica.
- Decidir como tratar erros (try/catch em tudo × deixar falhar).
- Avaliar uso de Rails junto com outra tecnologia.

## Regras práticas
1. Escolha a linguagem pelo tipo de entrega, não por torcida: não há linguagem única; um bom artesão domina várias. [A]
2. Mapa do Akita (2015) [A]: desktop → Node-Webkit + nativo, .NET/Java no corporativo, GTK/Qt no Linux; mobile → nativo (Swift/Obj-C, Java Android), RubyMotion ou React Native; games → Unity/Unreal e C/C++; ferramentas/infra → Go, Rust, C; web → Ruby, Python, Node, PHP; concorrência/distribuído → Elixir/Erlang; computação bruta → Go ou Java; ciência de dados → Julia, R, Fortran. Atualize com o cenário de 2026 antes de usar (ver leitura crítica). [C]
3. Para um site de conteúdo comum, use Rails (ecossistema maduro: Devise, ActiveAdmin, Spree); acrescente Phoenix para WebSockets, tempo real e jobs mais eficientes. [A]
4. Prefira imutabilidade imposta pela linguagem a convenções do tipo "compartilhe pouco, mude pouco": a maioria não segue convenção que não é forçada. [A]
5. Dado mutável e estado compartilhado são otimização de desempenho, com custo em concorrência; trate como troca consciente. [A]
6. Não use threads do sistema operacional com locks na mão se puder evitar: a maioria erra. Prefira um runtime com scheduler (processos leves). [A]
7. Não programe defensivamente com try/catch genérico: ele engole erros e cria bugs lógicos silenciosos. Escreva o caminho que você pretende e deixe o supervisor tratar o inesperado. [A]
8. Teste comportamento, não tipos ("chicken typing"); testes não são opcionais nem em linguagem tipada. [A]
9. Para cache simples dentro da VM Erlang, use ETS. [A]
10. Não use Erlang/Elixir para cálculo numérico pesado, ferramentas de linha de comando de partida rápida, bibliotecas embutíveis (FFI) ou desktop. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Não está "trocando" Ruby por Elixir; Rails + Phoenix é o combo | Ecossistema Rails mais maduro | 2015 | Sim como estratégia; ele de fato usou os dois (ver Ex Pusher Lite) [D] |
| Go é um "Java/C++ melhor"; goroutines não são coroutines de verdade | Herança C++ | 2015 | Opinião |
| Akka (Scala) e Quasar (Clojure) chegam perto do OTP, mas não igualam | Limitações da JVM | 2015 | Em parte; JVM ganhou virtual threads (Java 21) [C] |
| Tipagem dinâmica dá mais flexibilidade (ex.: hot swap granular) | Assinaturas estáticas criam dependências | 2015 | Controverso; o próprio Elixir adota tipagem gradual desde 1.17/1.18 [C] |
| Compilador dá falsa sensação de segurança; testes são melhores | Bug de comportamento passa no tipo | 2015 | Em parte; os dois se somam [C] |
| JavaScript é "design muito pobre"; Promises nunca chegam a consenso | Proliferação de bibliotecas | 2015 | Superado: Promise e async/await são padrão desde ES2015/2017 [C] |
| Haskell é estrito demais para o programador médio | Monads | 2015 | Opinião |
| Erlang não é rápido; mais que Ruby/Python, menos que Go/Java | HiPE ajuda pouco | 2015 | Em parte; JIT BeamAsm (OTP 24, 2021) melhorou [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Elixir / Erlang OTP | Concorrência, tempo real, tolerância a falhas | Chat, notificações, muitos usuários, integrações demoradas | Cálculo pesado, CLI, desktop, FFI | BEAM | Atual |
| Rails | Web comum | Sites de conteúdo, CRUD, e-commerce | Tempo real massivo | Ruby | Atual |
| Phoenix | Web/tempo real em Elixir | WebSockets, jobs | — | BEAM | Atual |
| ETS / Mnesia | Cache em memória / STM com transações | Cache local / estado distribuído pequeno | Dados grandes | BEAM | Atuais |
| Go | Ferramentas, daemons, rede | CLI, infra (Docker) | — | Qualquer | Atual |
| Rust | Bibliotecas nativas seguras, ferramentas | Extensões nativas para Ruby/Python, sistemas | — | Qualquer | Atual e crescente [C] |
| Scala+Akka, Clojure+Pulsar/Quasar | Actors na JVM | Times JVM | — | JVM | Akka mudou de licença (2022); Quasar parado [C] |
| RubyMotion | Apps nativos com Ruby | — | Hoje | iOS/Android | Nicho/declínio [C] |
| Node-Webkit (NW.js) | Desktop com web | — | Hoje | Desktop | Electron/Tauri dominam [C] |
| node-fibers | Fibras em Node | — | Hoje | Node | Obsoleto (async/await) [C] |

## Receitas e comandos
```elixir
table = :ets.new(:my_fancy_cache, [:set, :protected])
:ets.insert(table, {"some_key", some_value})
:ets.lookup(table, "some_key")
```
Hot swap: o callback `code_change(OldVsn, State, Extra) -> {ok, NewState}` converte o estado antigo do processo para a nova estrutura. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um site/CRUD comum, ele usaria Rails. [A]
- Se o PM pedir chat ou notificação em tempo real junto de um app Rails, ele adicionaria um serviço Phoenix ao lado. [A]
- Se o PM pedir uma ferramenta de linha de comando ou utilitário de infraestrutura, ele tenderia a Go ou Rust. [A]
- Se o PM pedir processamento de dados científicos pesado, ele não usaria Elixir. [A]
- Se a LLM escrever `try/catch` genérico "por segurança", ele reprovaria: erro engolido é bug escondido. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** escolher por tipo de entrega; imutabilidade por padrão; não engolir erros; testar comportamento.
- **Concordo em parte:** "tipagem estática dá falsa segurança": tipos e testes se complementam; em 2026 o próprio Elixir caminha para checagem de tipos gradual, e TypeScript virou padrão no front-end. [C]
- **Discordo / alternativa:** o mapa de linguagens envelheceu: mobile multiplataforma hoje é Flutter ou React Native; desktop é Electron ou Tauri; JS tem async/await nativo. Para concorrência em 2026, Go e Java 21 (virtual threads) também são boas escolhas; Elixir ganha em supervisão e tempo real (LiveView). [C]

## Correções
| No original | Correto |
|---|---|
| "Erlang, similar a Java, passa valores por referência" | Dentro de um processo, termos imutáveis são compartilhados sem cópia; mas **mensagens entre processos são copiadas** (exceto binários grandes). Java passa referências por valor [C] |
| "modelo de Atores tipo CSP do Hoare" | Atores (Hewitt) e CSP (Hoare) são modelos diferentes; Erlang segue atores, Go segue CSP [C] |
| Ruby 2.3 com "String imutável por padrão" | Não aconteceu; existe o comentário mágico `frozen_string_literal: true`; Ruby 3.4 começou avisos ("chilled strings") [C] |
| Limite de 2.000 reduções antes de suspender | Valor histórico; versões recentes do OTP usam cerca de 4.000 (detalhe de implementação, conferir) [C] |
| SMP no Erlang "desde o OTP R12B" | O suporte SMP surgiu no R11B (2006); conferir [C] |
| Query de exemplo "selectom orders" | Erro de digitação de "select * from orders" (veio do texto citado) [C] |

## Termos explicados para o PM
- **Imutabilidade:** dado que nunca muda depois de criado; para "mudar", cria-se uma cópia nova.
- **Scheduler preemptivo:** gerente que tira a vez de quem está demorando e passa a outro, sem o programador precisar ceder.
- **Corrotina / fibra:** função que pode pausar e continuar depois de onde parou.
- **Callback hell:** código com funções dentro de funções, difícil de ler, comum em JS antigo.
- **Hot swap:** trocar o código de um sistema sem desligá-lo.
- **Programação defensiva:** cercar tudo de verificações e try/catch "por medo".
- **Inferência de tipos:** o compilador descobre os tipos sozinho.

## Ligações
- "Yocto Services"! E o Meu Primeiro Mês com Elixir!: https://akitaonrails.com/2015/11/25/yocto-services-e-meu-primeiro-mes-com-elixir/
- Ex Pusher Lite - Parte 1 (Rails + Phoenix na prática): https://akitaonrails.com/2015/12/09/ex-pusher-lite-parte-1-phoenix-channels-e-aplicacoes-rails/
- Soluções para um Mundo Assíncrono/Concorrente (posição de 2013, antes da conversão): https://akitaonrails.com/2013/12/23/solucoes-para-um-mundo-assincrono-concorrente/
- Akitando #43/#44 - Concorrência e Paralelismo
