# [Akitando] #136 - Python? Java? Rust? Qual a Diferença? | Discutindo Linguagens

- **Fonte:** https://akitaonrails.com/2023/01/18/akitando-136-python-java-rust-qual-a-diferenca-discutindo-linguagens/ · vídeo https://www.youtube.com/watch?v=MI9cdxETA4c
- **Data:** 18/01/2023 · **Tipo:** transcrição Akitando #136
- **Situação em 2026:** Atemporal na tese (cada linguagem tem seu nicho; por baixo tudo é C/C++; maturidade > novidade) · vários detalhes técnicos estão errados (ver Correções).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Linguagens de script (Python, JavaScript, Ruby, PHP) são "cola" sobre bibliotecas em C/C++/Fortran; conversar entre linguagens custa memória (marshalling); escolha a linguagem pela camada do problema (sistemas, ferramentas, distribuídos, aplicações comerciais, mobile, ML) e prefira maturidade a novidade.

## Quando a LLM deve consultar este cartão
- Escolher linguagem/stack para um projeto novo.
- O PM perguntar "por que não fazemos tudo em Rust/Go para ser mais rápido?".
- Integrar código de linguagens diferentes (extensão em C/Rust, FFI).
- Escolher banco de dados ou fila para sistema muito grande.
- Explicar por que Python domina ciência de dados.
- Decidir entre app nativo e React Native/Flutter.

## Regras práticas
1. Escolha a linguagem pela camada do problema [A]:
   - **Sistemas** (kernel, drivers, pilha de rede): C, C++, Rust (ou Nim, D).
   - **Ferramentas de linha de comando e infraestrutura:** Go ou Rust (binário único e rápido, sem script por cima). Ex.: Docker em Go.
   - **Sistemas distribuídos e big data:** ecossistema Java da Apache (Kafka, Cassandra, Spark, ZooKeeper) ou Erlang/Elixir.
   - **Aplicações comerciais (web):** a linguagem mais produtiva para a equipe (Rails, Django, Laravel, Spring Boot/Kotlin, Express/TypeScript).
   - **Mobile simples:** React Native ou Flutter; partes críticas em Swift/Kotlin nativos.
   - **Ciência de dados e ML:** Python como interface; o desempenho vem de C/C++/Fortran, CUDA e GPU.
2. Em aplicação comercial, otimize para produtividade, não desempenho: "hora de gente é mais cara que hora de CPU". Faça 80% na linguagem produtiva e só o trecho pesado em C/Go/Rust, integrado por extensão/FFI. [A]
3. Não reescreva sistema maduro só porque surgiu linguagem "melhor". Maturidade é mais importante que novidade. [A]
4. Ao integrar linguagens diferentes (ou chamar APIs, microserviços, banco), lembre que cada fronteira converte dados e duplica memória (marshalling). Muitas chamadas pequenas entre fronteiras custam caro. [A] Agrupe chamadas e passe lotes. [D]
5. Não reinvente criptografia: use bibliotecas maduras (OpenSSL, libsodium). [A]
6. Sistema distribuído tipo Cassandra é para petabytes, não para startup pequena. [A]
7. Antes de tratar ML como "só Python", saiba que o motor é C++/CUDA; para entender ou otimizar, é preciso descer. [A]
8. Para busca com relevância e recomendação simples, considere Elasticsearch/Solr antes de pensar em IA generativa. [A]
9. Atenção às duas famílias de sintaxe: regex estilo Perl × ICU, e formato de data `strftime` (`%d/%m/%Y`) × ICU (`dd/MM/yyyy`). Confira qual sua linguagem usa. [A]
10. Conhecer várias linguagens e o baixo nível aumenta o valor profissional; "lealdade" a uma linguagem não ajuda. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Python estava no lugar certo na hora certa | Perl 6 atrasou anos; Python ocupou o espaço | 2023 | Sim, como leitura histórica |
| Tudo de Python/Node "é C" por baixo | numpy, scipy, TensorFlow, PyTorch, libuv | 2023 | Sim |
| Java foi a escolha certa (talvez a única) para distribuídos | C++ masoquista, C# preso ao Windows na época | 2023 | Sim como história; hoje Go também tem ecossistema (etcd, CockroachDB, Kubernetes) [C] |
| Erlang foi oportunidade perdida; Elixir chegou tarde | BEAM já tinha o que a Apache recriou | 2023 | Opinião dele |
| Se precisar de sistema distribuído, olharia o ecossistema Apache | Maturidade | 2023 | Sim |
| Mobile simples em React Native/Flutter | Produtividade; celulares têm RAM sobrando | 2023 | Sim |
| Ninguém fora das big techs vai treinar um GPT | Custo astronômico | jan/2023 | Sim para modelos de ponta; em 2026, ajustar (fine-tune) e rodar modelos abertos ficou acessível [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Python | Cola, scripts, ciência de dados | Dados, automação, web | Drivers, código de alta performance puro | Todos | Atual |
| JavaScript/TypeScript, Node.js | Web, cola | Web | Sistemas | Todos | Atual |
| Java/JVM, Kotlin, Scala | Grandes sistemas, distribuídos | Big data, corporativo | — | Todos | Atual |
| Erlang/Elixir | Distribuídos, alta concorrência | Chats, filas, tempo real | — | Todos | Atual |
| Go | CLIs, infraestrutura | Ferramentas, serviços | — | Todos | Atual |
| Rust | Sistemas, CLIs, performance com segurança de memória | Sistemas, extensões | App comercial simples (produtividade) | Todos | Atual; também no kernel Linux |
| C/C++ | Kernels, drivers, motores | Baixo nível | Aplicação comercial | Todos | Atual |
| Perl | Scripts, regex | Legado | Projetos novos [D] | Unix | Legado |
| numpy, scipy, pandas | Computação científica | Dados | — | Todos | Atual |
| TensorFlow, PyTorch, TF.js | ML | ML | — | Todos (GPU) | Atual (PyTorch dominante [C]) |
| libuv | Event loop do Node | — | — | Todos | Atual |
| Postgres, MariaDB, MongoDB, Redis | Bancos (C/C++) | — | — | — | Atual |
| Kafka, Cassandra, Spark, Hadoop, Solr, ZooKeeper | Ecossistema Apache | Dados massivos | Startup pequena | JVM | Atual (Kafka já dispensa ZooKeeper, com KRaft [C]) |
| RabbitMQ | Filas (Erlang) | Filas confiáveis | — | — | Atual |
| React Native, Flutter | Mobile multiplataforma | Apps comuns | Apps muito exigentes | iOS/Android | Atual |
| Alacritty, exa, procs, fd | Ferramentas de terminal em Rust | Uso diário | — | Linux/macOS | exa foi abandonado; use eza [C] |
| Oniguruma, RE2, ICU | Motores/sintaxes de regex | — | — | — | Atual |

## Receitas e comandos
- `man strftime`, `man libuv`: documentação de funções C no Linux. [A]
- Os trechos de código do post (extensão C para Python, Cython, Rust com `extern "C"`) são ilustrativos e não compilam como estão (ver Correções). Para criar extensões hoje, prefira PyO3/maturin (Rust → Python) ou `ctypes`/`cffi`. [C]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "um app web/SaaS", ele escolheria uma linguagem e framework produtivos e maduros, não a mais rápida. [A]
- Se o PM pedir "reescreve em Rust para ficar rápido", ele perguntaria onde está o gargalo e otimizaria só esse pedaço. [A/D]
- Se o PM pedir uma ferramenta de linha de comando, ele tenderia a Go ou Rust. [A]
- Se o PM pedir algo para "big data" em escala real, ele olharia o ecossistema Apache; se não for escala real, Postgres basta. [A/D]
- Se o PM pedir recomendação de produtos, ele começaria por estatística/relevância (Elastic), não por LLM. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a divisão por camadas, produtividade em app comercial, maturidade > novidade, custo de marshalling.
- **Concordo em parte:** "Go ainda não se provou em distribuídos". Em 2026 já se provou em infraestrutura (Kubernetes, etcd, CockroachDB), embora o ecossistema de big data siga sendo Java.
- **Discordo / alternativa:** vários detalhes técnicos estão errados; a LLM deve usar a tabela de Correções e não repetir esses pontos.

## Correções
| No original | Correto |
|---|---|
| O `re` do Python e o `RegExp` do JavaScript são cascas da Oniguruma | O `re` do Python tem motor próprio em C (sre); o V8 usa o Irregexp. Oniguruma (via Onigmo) é o motor do Ruby |
| C#, C++ e Go usam a RE2 | Go usa sintaxe RE2 com implementação própria em Go; .NET e `std::regex` do C++ têm motores próprios. RE2 é uma biblioteca C++ do Google |
| `preg_*` do PHP usa sintaxe ICU | `preg_*` usa PCRE (estilo Perl) |
| `java.util.regex` é sintaxe ICU | A sintaxe do Java é próxima da do Perl; foi a ICU que se baseou na do Java |
| `match` do Python age como se a regex começasse com "crase" | com circunflexo (`^`), âncora de início |
| Deno importa as funções da libuv | O Deno usa o runtime assíncrono Tokio (Rust), não a libuv |
| libuv é "casca em C++" | libuv é escrita em C |
| DataStax é Cassandra escrito em C++ | DataStax é empresa que distribui Cassandra (Java); o compatível em C++ é o ScyllaDB |
| Código de extensão C usa `PyBytes_AsString` num `str` | Para `str` use `PyUnicode_AsUTF8`; o exemplo também falta registrar o módulo |
| Exemplos em Rust | Faltam importações (`CStr`, `c_char`) e `s.as_ref()` não gera `&[c_char]`; use `as_bytes()` |
| Formato de data do PHP e JavaScript é ICU | `date()` do PHP tem letras próprias (`d/m/Y`); no JS, a API `Intl` usa ICU por baixo, mas sem strings de formato. Simplificação |

## Termos explicados para o PM
- **Linguagem "cola":** linguagem fácil que chama bibliotecas rápidas escritas em outra linguagem.
- **ABI:** acordo binário de como funções e dados ficam na memória; se duas linguagens seguem a mesma ABI, conversam sem conversão.
- **Marshalling:** converter dados de um formato para outro ao atravessar uma fronteira (como traduzir um documento); duplica memória.
- **FFI:** mecanismo para uma linguagem chamar funções de outra.
- **JIT:** compilador que gera código de máquina durante a execução.
- **Kernel:** núcleo do sistema operacional, que fala com o hardware.
- **Sistema distribuído:** sistema que roda em várias máquinas coordenadas como se fosse uma.

## Ligações
- [Akitando] #145 - 16 Linguagens em 16 Dias (linguagens na prática): https://akitaonrails.com/2023/09/20/akitando-145-16-linguagens-em-16-dias-minha-saga-da-rinha-de-backend/
