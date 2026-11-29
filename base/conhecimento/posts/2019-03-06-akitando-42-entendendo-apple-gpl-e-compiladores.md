# [Akitando] #42 - Entendendo Apple, GPL e Compiladores

- **Fonte:** https://akitaonrails.com/2019/03/06/akitando-42-entendendo-apple-gpl-e-compiladores/ (vídeo: https://www.youtube.com/watch?v=suSvMnNwV-8)
- **Data:** 06/03/2019 · **Tipo:** transcrição Akitando #42 (série "Começando aos 40")
- **Situação em 2026:** Atemporal na tese (política e licenças moldam linguagens e ferramentas) e na arquitetura do LLVM; Datado nos detalhes de mercado (WebAssembly "ainda no começo", Crystal "quase voluntário", emulador Android lento).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
A escolha de linguagens e compiladores não é só técnica: a briga da Apple com a GPLv3 fez nascer o Clang/LLVM, e o LLVM modular virou a base de Swift, Rust, Crystal, JITs, shaders de GPU e WebAssembly.

## Quando a LLM deve consultar este cartão
- Explicar ao PM por que licença (GPL × MIT/BSD) importa na escolha de uma dependência ou ferramenta.
- Explicar o que é compilador, front-end/back-end, IR, JIT, AOT, transpiler, WebAssembly.
- Decidir entre Swift/Objective-C (Apple) e Kotlin/Java (Android) para app nativo.
- Avaliar Rust × Crystal × Go para código nativo.
- Entender por que o macOS vem com ferramentas GNU antigas (Bash velho) e por que se usa Homebrew.

## Regras práticas
1. Ao escolher uma ferramenta ou biblioteca, olhe a licença e quem controla o projeto: interesses comerciais e políticos mudam o rumo das linguagens. [A]
2. Empresas que vendem hardware/software fechado tendem a evitar GPLv3 (cláusula anti-"tivoização"); prefira entender isso antes de embutir código GPL em produto fechado. [D]
3. Para app nativo Apple, use Swift (Objective-C é legado compatível); exige macOS e Xcode. [A/D]
4. Para Android, Kotlin é o caminho moderno sobre a plataforma Java/ART. [A/D]
5. No macOS, instale ferramentas GNU atualizadas via Homebrew; as que vêm no sistema são antigas por causa da GPLv3. [A]
6. Não compare linguagens só por velocidade: o compilador por trás (LLVM, GCC, JVM) e o ecossistema pesam mais. [A/D]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Política influencia a evolução de linguagens e ferramentas | GPLv3 → Apple e FreeBSD saem do GCC → Clang/LLVM | Atemporal | Sim |
| LLVM tem design mais moderno e modular que o GCC | Front-end → IR → otimização → back-end, reutilizável | 2019 | Sim; GCC continua forte no Linux [C] |
| Rust tem problema de "ergonomia": exige mais do dev que Swift ou Kotlin | Foco em memória e segurança | 2019 | Sim, mas Rust virou mainstream em sistemas (kernel Linux, ferramentas) [C] |
| Rust é mais adequado como substituto de C; Crystal se parece mais com Go (runtime e GC maiores) | Comparação de runtime | 2019 | Sim |
| Gosta pessoalmente de Crystal: quase copia-e-cola de Ruby, ergonomia melhor que Rust | Curva de aprendizado para rubistas | 2019 | Sim como opinião; Crystal segue nicho [C] |
| Crystal anda devagar por ser esforço quase voluntário, sem um Google por trás | Comparação com Go | 2019 | Sim (nicho) [C] |
| Simulador iOS (x86 nativo) era muito melhor que o emulador Android | Arquitetura | 2019 | Datado: emuladores Android x86/ARM com aceleração são bons hoje; ele próprio fez errata [A/C] |
| WebAssembly abre a possibilidade de escrever web em qualquer linguagem, mas "ainda estamos no começo" | Emscripten, asm.js, Binaryen | 2019 | WebAssembly é padrão estável e usado (Figma, ferramentas), mas não substituiu JavaScript [C] |
| Critica a "síndrome de not-invented-here" (Mozilla, Google) | Binaryen reescrito do zero | Opinião | — |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| GCC | Compilador C/C++ (GPL) | Linux, embarcados | Produto que não pode lidar com GPLv3 [D] | Linux principalmente | Atual |
| LLVM / Clang / LLDB | Infraestrutura de compiladores modular | Base de novas linguagens, JIT, toolchain Apple | — | macOS (padrão no Xcode), Linux, Windows | Atual |
| Objective-C | Apps Apple legados | Manter código antigo | Projeto novo | macOS/Xcode | Legado |
| Swift | Apps nativos Apple | iOS/macOS novos | Fora do ecossistema Apple [D] | macOS + Xcode | Atual |
| Java/Dalvik/ART, Kotlin | Apps Android | Kotlin em projeto novo | — | Qualquer SO com Android Studio | Atual |
| Rust | Código nativo rápido e seguro, substituto de C | Baixo nível, desempenho, segurança de memória | Time que precisa de produtividade imediata [D] | Qualquer (LLVM) | Atual, em alta |
| Crystal | Sintaxe Ruby compilada em binário nativo | Rubista que quer binário rápido | Projeto que depende de ecossistema grande [D] | Linux/macOS (LLVM) | Nicho |
| Go | Binário nativo com GC | Infraestrutura | — | Qualquer | Atual |
| Julia, PostgreSQL JIT, llvmpipe, CUDA | Usos de JIT/back-end do LLVM | — | — | — | Atuais |
| V8 / JavaScriptCore | Motores JavaScript com JIT | — | — | Chrome / Safari | Atuais |
| Emscripten, asm.js, Binaryen, WebAssembly | Compilar C/C++ etc. para rodar no navegador | Portar código nativo para web | Página web comum [D] | Navegador | WebAssembly atual; asm.js superado [C] |
| Homebrew | Pacotes GNU atualizados no Mac | Sempre no macOS | — | macOS | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "Rust ou Crystal?" para um rubista, ele apontaria Crystal pela ergonomia e Rust se a necessidade é substituir C com código leve. [A]
- Se o PM quiser um app iPhone, ele diria que precisa de Mac, Xcode e Swift. [D]
- Se o PM perguntar "posso usar essa biblioteca GPL no produto fechado?", ele mandaria entender a licença primeiro. [D]
- Se o PM perguntar por que o terminal do Mac tem Bash antigo, ele explicaria a GPLv3 e indicaria Homebrew. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a tese de que licenças e interesses comerciais moldam as ferramentas; a explicação do LLVM é didática e continua correta.
- **Concordo em parte:** "ergonomia ruim" do Rust. Continua mais difícil, mas o ecossistema amadureceu e LLMs ajudam a lidar com o borrow checker. [C]
- **Discordo em parte:** o diagnóstico sobre WebAssembly ficou otimista quanto a "qualquer linguagem na web"; ele é usado em nichos de alto desempenho, não como substituto geral de JavaScript. [C]
- **Complemento:** desde o macOS Catalina (2019) o shell padrão é zsh, justamente pela mesma questão de licença do Bash. A Apple também migrou para chips ARM próprios (2020), o que o modelo de back-ends do LLVM facilitou. [C]

## Correções
| No original | Correto |
|---|---|
| "SpiderMonkey" como motor JavaScript do Safari | O motor do Safari é **JavaScriptCore** (SpiderMonkey é do Firefox); o próprio Akita corrigiu |
| "General Protection License" | GNU **General Public License** (errata do próprio Akita) |
| Emulador Android só emula ARM, por isso é lento | Já existiam imagens x86 com aceleração (VT-x); errata do próprio Akita |
| "Eben Mogler" | Eben **Moglen** |
| "software livra" | software livre |
| GCC removido do Xcode no 4.1 | Foi removido de vez no Xcode 4.2 (2011) [C — conferir] |
| "Brynaryen", "Enscripten" | **Binaryen**, **Emscripten** |

## Termos explicados para o PM
- **Compilador:** transforma código escrito por gente em instruções que a máquina executa.
- **Front-end / IR / back-end (de compilador):** lê a linguagem → representação intermediária → gera código para cada processador.
- **JIT:** compila durante a execução as partes mais usadas. **AOT:** compila antes de rodar.
- **Transpiler:** converte uma linguagem em outra (TypeScript → JavaScript).
- **GPL / copyleft:** quem distribui software derivado precisa liberar o código. **Tivoização:** usar código GPL mas impedir que o usuário rode versões modificadas no aparelho; a GPLv3 proíbe isso.
- **WebAssembly:** formato binário que o navegador executa perto da velocidade nativa.

## Ligações
- Akitando #39 História do Front-end: https://akitaonrails.com/2019/02/13/akitando-39-a-historia-do-front-end-para-iniciantes-em-programacao-serie-comecando-aos-40/
- Akitando #43 Concorrência e Paralelismo: https://akitaonrails.com/2019/03/13/akitando-43-concorrencia-e-paralelismo-parte-1-entendendo-back-end-para-iniciantes-em-programacao-parte-3/
- Akitando #7 Licenças open source (cartão do lote, 2018).
