# Tentando igualar o Fast Blank em C usando Crystal

- **Fonte:** https://akitaonrails.com/2016/07/06/tentando-igualar-fast-blank-em-c-usando-crystal/
- **Data:** 06/07/2016 · **Tipo:** benchmark + tutorial de extensão nativa
- **Situação em 2026:** Datado (as ferramentas) · Atemporal (a lição) · Crystal para extensões Ruby não vingou; o caminho atual é Rust (rb-sys/magnus) ou o próprio Ruby com YJIT; a lição sobre custo de cópia na fronteira entre linguagens vale sempre.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Reescrever a extensão C `fast_blank` em Crystal deu código bem mais legível, mas ficou 2–3× mais lento que a versão C, porque cada chamada copia a string do Ruby para o Crystal; para funções pequenas chamadas milhões de vezes, o custo da fronteira domina, e C direto (ou nem extensão) ganha.

## Quando a LLM deve consultar este cartão
- O PM pergunta se vale reescrever um trecho lento de Ruby/Python em linguagem compilada.
- Escolher entre extensão C, FFI, Rust ou Crystal.
- Interpretar benchmarks sintéticos (benchmark-ips, sistemas operacionais diferentes).

## Regras práticas
1. Extensão em C que opera direto na memória do Ruby sempre tem vantagem sobre FFI/ponte, que precisa copiar dados. [A]
2. Bons candidatos a extensão nativa: poucas chamadas, dados em lote, processamento caro por chamada. Maus candidatos: muitas chamadas pequenas com dados pequenos (ex.: `blank?`). [A]
3. Antes de ir para nativo, veja se um atalho em Ruby puro resolve: `String#empty?` antes do regex já ficou na mesma faixa da versão Crystal. [A]
4. Desconfie de benchmark sintético: compilador (Clang vs GCC) e SO mudam os números; compare na mesma máquina e na plataforma de produção. [A]
5. Use benchmark-ips (iterações por segundo, com aquecimento e margem de erro) e só declare diferença fora da margem. [A]
6. Linguagem fácil de escrever permite prova de conceito rápida e descarte barato se a medição não justificar. [A]
7. Para reduzir cópia, trabalhe com bytes/ponteiros em vez de converter para a String da outra linguagem (dica do criador do Crystal). [A]
8. Mantenha fallback: a gem compila Crystal se disponível, senão usa C, e os specs garantem paridade. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Crystal pode ser a solução ideal para acelerar gems Ruby | Sintaxe parecida com Ruby | 2016 | Não se confirmou; Rust virou o padrão para extensões [C] |
| Escolher fast_blank foi erro como prova de conceito | Algoritmo trivial demais | 2016 | Sim |
| Maior erro do Google foi não apostar em LLVM (Go no Android) | Reinventar a roda | 2016 | Opinião; Android NDK adotou Clang/LLVM desde ~2016 [C] |
| Ele evita FFI por overhead, mas não é expert em C | Humildade declarada | 2016 | — |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Extensão C (mkmf, extconf.rb) | Código nativo em gem Ruby | Hot paths muito chamados | Se Ruby puro resolve | Linux/macOS (Windows com DevKit) | Atual |
| Crystal (lib_ruby/crystalized_ruby) | Extensão Ruby em Crystal | — | Hoje | macOS/Linux | Experimental, sem adoção [C] |
| Rust (faster_path via FFI) | Extensão nativa | Lógica pesada | Chamadas mínimas | Qualquer | Rust via rb-sys/magnus é o caminho atual [C] |
| fast_blank (Sam Saffron) | `String#blank?` rápido | Apps com muito `blank?` | — | Ruby | Mantida; ganho menor com Ruby 3 [C] |
| benchmark-ips | Benchmark por iterações/segundo | Microbenchmarks | — | Ruby | Atual |
| LLVM / llvm-config | Backend do Crystal | — | — | macOS via brew; Linux | Atual |

## Receitas e comandos
```ruby
# extconf.rb: escolhe Crystal se houver crystal e llvm-config; senão C
if ENV['VERSION'] != "C" && find_executable('crystal') && find_executable('llvm-config')
  # copia o Makefile do Crystal
end
create_makefile 'fast_blank'
```
```bash
export PATH=$(brew --prefix llvm)/bin:$PATH   # macOS
crystal build --cross-compile --release --target $(llvm-config --host-target) fast_blank.cr  # Linux: gera .o, depois gcc -shared
```

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para "reescrever em C/Rust para ficar rápido", ele perguntaria quantas chamadas e quanto dado cruzam a fronteira, e mediria um protótipo antes. [A]
- Se um atalho em Ruby puro der ganho parecido, ele ficaria com Ruby. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** custo de fronteira; medir antes; protótipos descartáveis.
- **Concordo em parte:** "Rust tem curva alta": ainda é verdade, mas o ecossistema rb-sys/magnus tornou extensões Rust a opção mais segura e popular para Rubyistas. [C]
- **Discordo / alternativa:** em 2026, com YJIT (Ruby 3.x), muitos hot paths simples ficam rápidos o bastante sem extensão; e o próprio Rails já faz `empty? ||` antes do regex em `blank?`. [C]

## Correções
| No original | Correto |
|---|---|
| Implementação de `blank?` do Rails mostrada (com `encoding_aware?`) | Era a versão antiga; o Rails 5+ usa `empty? || BLANK_RE.match?(self)`, mais rápido [C] |
| Código Crystal e Makefile em blocos marcados como `ruby`/`C` | São Crystal e Makefile |

## Termos explicados para o PM
- **Extensão nativa:** pedaço de uma biblioteca Ruby escrito em C (ou outra linguagem compilada) para rodar mais rápido.
- **FFI:** ponte para chamar funções de outra linguagem; prática, mas cada travessia custa.
- **Benchmark sintético:** teste artificial que mede uma operação isolada; não representa a aplicação inteira.
- **LLVM:** infraestrutura de compiladores usada por Clang, Swift, Rust e Crystal.

## Ligações
- [Manga-Downloadr] Melhorando o Crystal/Ruby de rajadas para fluxo de pool: https://akitaonrails.com/2016/06/07/manga-downloadr-melhorando-o-crystal-ruby-de-rajadas-para-fluxo-de-pool/
- O Obrigatório "Por Que Elixir?" (Rust para bibliotecas nativas): https://akitaonrails.com/2015/12/01/o-obrigatorio-por-que-elixir-visao-pessoal/
