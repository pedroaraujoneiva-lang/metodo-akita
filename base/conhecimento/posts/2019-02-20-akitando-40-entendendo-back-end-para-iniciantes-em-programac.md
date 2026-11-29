# [Akitando] #40 - Entendendo Back-End para Iniciantes em Programação (Parte 1) | Série "Começando aos 40"

- **Fonte:** https://akitaonrails.com/2019/02/20/akitando-40-entendendo-back-end-para-iniciantes-em-programacao-parte-1-serie-comecando-aos-40/
- **Data:** 20/02/2019 · **Tipo:** transcrição Akitando #40
- **Situação em 2026:** Atemporal · fundamentos (compilador x interpretador x VM, ligação estática x dinâmica, processo x thread, fork, CGI/FastCGI, JIT) não mudaram; alguns detalhes históricos têm erros (ver Correções).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para escolher e usar uma tecnologia de back-end, entenda o contexto que a criou e o que acontece por baixo: CPU e syscalls, compilador ou interpretador ou máquina virtual, bibliotecas estáticas ou dinâmicas, e concorrência por processos (fork) ou por threads.

## Quando a LLM deve consultar este cartão
- Explicar ao PM por que uma linguagem "roda" diferente de outra (Go, Java, Python, Ruby, C#).
- Escolher como distribuir um programa (binário único x dependências instaladas).
- Problemas de concorrência (threads, locks), consumo de memória de servidores.
- Rodar linguagem interpretada no Windows x Linux.

## Regras práticas
1. Na dúvida sobre uma tecnologia, descubra por que ela foi criada; não existe ferramenta que resolve tudo. [A]
2. Escreva código para humanos entenderem; otimizar é trabalho do compilador. Se a linguagem exige otimizar à mão o tempo todo, ela é defeituosa. [A]
3. Ligação estática dá um binário único fácil de copiar (estilo Go); ligação dinâmica economiza espaço e permite corrigir uma falha de segurança numa biblioteca só, atualizando todos os programas de uma vez. Escolha pelo contexto. [A]
4. Instalar do código-fonte: `./configure` (checa dependências), `make` (compila), `make install` (copia para uma pasta do PATH). [A]
5. Processos com fork são isolados (um não estraga a memória do outro); threads são baratas mas compartilham memória e exigem locks — esquecer de soltar um lock causa deadlock. [A]
6. Linguagens interpretadas (Perl, PHP, Python, Ruby) foram feitas para Linux/Unix e dependem de bibliotecas do sistema; prefira Linux ou Mac para desenvolvê-las. [A]
7. Não espere que algo complexo feito num sistema rode igual em outro: "compila nos dois" não é "roda igual nos dois". [A]
8. Bindings para bibliotecas nativas que não são thread-safe podem travar o paralelismo do interpretador. [A]
9. A JVM rende mais como processo único dono da máquina, com threads dentro; não é boa para scripts curtos de linha de comando (inicialização lenta). [A]
10. Você não precisa da máquina mais potente para aprender; precisa tirar o máximo da que tem. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Toda reserva de mercado é erro | Brasil perdeu a era dos micros nos anos 80 | Histórico | Opinião |
| mod_perl/mod_php são "gambiarra" e risco de segurança | Bug no interpretador expõe o servidor | Histórico | Sim; hoje PHP roda via PHP-FPM (FastCGI) [C] |
| Fork é barato no Linux e caro no Windows | API e requisitos diferentes | Atemporal | Sim |
| Multi-thread é das coisas mais difíceis de programar | Locks, memória compartilhada | Atemporal | Sim |
| Java = portabilidade; .NET = desempenho só no Windows | Origens diferentes | Histórico | .NET hoje é multiplataforma e open source [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| C / Assembly | Binário nativo | Sistemas, desempenho extremo | App de negócio | Qualquer | Atuais |
| Go | Binário estático | Ferramentas, servidores, CLI | — | Qualquer | Atual |
| Java / JVM (Scala, Clojure, Kotlin) | VM com JIT | Servidores grandes, enterprise, Android | Scripts curtos | Qualquer | Atual; GraalVM native-image reduz o boot [C] |
| C# / .NET | VM (CLR) | Ecossistema Microsoft e além | — | Windows, Linux, macOS | Atual (.NET 8/9/10) [C] |
| Perl, PHP, Python, Ruby | Interpretadas | Web, scripts | — | Preferir Linux/macOS | Atuais |
| CGI / FastCGI / ISAPI / mod_php | Integrar programas ao servidor web | — | — | — | CGI/ISAPI legados; FastCGI vive no PHP-FPM [C] |
| gerenciadores de pacotes (apt, yum/dnf, pacman) | Instalar software | Sempre que houver pacote | — | Linux | Atuais |

## Receitas e comandos
- `./configure && make && sudo make install` para instalar do código-fonte. [A]
- `LD_LIBRARY_PATH` indica onde procurar bibliotecas dinâmicas instaladas à mão. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "qual linguagem para o back-end?", ele primeiro explicaria o contexto de cada uma e o tipo de problema, não daria um ranking. [A]
- Se o PM quiser distribuir uma ferramenta simples para outras máquinas, ele consideraria um binário estático (Go). [D]
- Se o PM desenvolver em Python/Ruby no Windows, ele recomendaria ambiente Linux. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a abordagem "contexto e o que há por baixo" é o coração do Método Akita.
- **Concordo em parte:** binários Go de "200 MB ou mais" — normalmente têm de 5 a 50 MB. [C]
- **Complemento:** containers (Docker) resolveram boa parte do problema de dependências dinâmicas entre máquinas. [C]

## Correções
| No original | Correto |
|---|---|
| Itautec e "Microsiga" faziam clones de PC | A Microsiga era empresa de **software** (ERP, hoje TOTVS); clones de Sinclair (TK-90) eram da Microdigital |
| "o CPU tem uma coisa chamada agendador ou scheduler" | O escalonador de threads é do **sistema operacional**, não da CPU |
| OS X "saiu em 1999" | O Mac OS X 10.0 saiu em **2001** (houve o Mac OS X Server 1.0 em 1999) |
| No J++ a Microsoft criou uma alternativa ao JNI "chamada RMI" | A da Microsoft era **RNI/J/Direct**; RMI é o Remote Method Invocation da própria Sun |
| "o Mono foi renomeado como .NET Core" | O .NET Core foi um projeto novo da Microsoft (2016); o Mono continuou separado e os dois convergiram no .NET 5+ |
| Perl usa ".PLX pro pré-compilado" | Perl não tem um formato pré-compilado padrão; `.plx` é só uma extensão alternativa de script |
| "Ruby e Javascript não têm pré-compilação" | Ruby tem bytecode (YARV, cacheado por ferramentas como bootsnap) e o V8 tem cache de código |

## Termos explicados para o PM
- **Compilador:** traduz o código inteiro para a linguagem da máquina antes de rodar.
- **Interpretador:** lê e executa o código na hora, toda vez.
- **Máquina virtual (JVM, CLR):** um "computador simulado" que roda bytecode igual em qualquer sistema.
- **JIT:** compilar para código de máquina durante a execução, só o que está sendo usado.
- **Biblioteca estática x dinâmica:** embutida no programa x compartilhada no sistema (.dll/.so).
- **Processo x thread:** programa isolado na memória x linha de execução dentro dele.
- **Fork:** clonar um processo em execução.
- **Lock / deadlock:** trava para escrever em memória compartilhada / duas partes esperando uma pela outra para sempre.

## Ligações
- Parte 2 (#41): https://akitaonrails.com/2019/02/27/akitando-41-entendendo-back-end-para-iniciantes-em-programacao-parte-2-serie-comecando-aos-40/
- Akitando #38 - Conhecimentos Básicos (2019): https://akitaonrails.com/2019/02/06/akitando-38-conhecimentos-basicos-para-iniciantes-em-programacao-serie-comecando-aos-40/
- Akitando #24/#25 - Sua Linguagem É Especial? (2018)
- Cartão akitando-080 (como o computador funciona por dentro)
