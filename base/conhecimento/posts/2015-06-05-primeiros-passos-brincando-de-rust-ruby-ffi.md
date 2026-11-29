# [Primeiros Passos] Brincando de Rust + Ruby/FFI

- **Fonte:** https://akitaonrails.com/2015/06/05/primeiros-passos-brincando-de-rust-ruby-ffi/
- **Data:** 05/06/2015 · **Tipo:** tutorial + benchmark (código em github.com/akitaonrails/rust_ruby_exercise_1)
- **Situação em 2026:** Datado · Rust 1.0 recém-lançado; APIs mudaram (`captures.at` → `get`, `connect` → `join`, `rustup.sh` → rustup.rs), e o crate `regex` hoje é dos mais rápidos do mercado. Hoje extensões Rust para Ruby usam `magnus`/`rb-sys` (suporte oficial no Bundler). A lição sobre medir antes de presumir desempenho é atemporal.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Reescrever um trecho em linguagem compilada não garante ganho: o Ruby (com I/O e regex em C) venceu a primeira versão em Rust, que só ficou 3,7× mais rápida ao trocar a biblioteca de regex imatura; meça sempre.

## Quando a LLM deve consultar este cartão
- Pensar em extensão nativa (Rust/C) para acelerar Ruby ou Python.
- Comparar desempenho entre linguagens.
- Expor função Rust via FFI.

## Regras práticas
1. Antes de reescrever em linguagem "rápida", meça: tarefas dominadas por I/O e regex podem já rodar em C dentro do Ruby. [A]
2. Ao comparar, isole o tempo de inicialização (arquivo pequeno distorce) e use dados de tamanho realista. [A]
3. O desempenho depende muito da maturidade das bibliotecas (no caso, a regex). [A]
4. Para estender Ruby com código nativo, considere Rust em vez de C pelo gerenciamento seguro de memória; exponha via FFI com `#[no_mangle] extern "C"`. [A] Hoje: `magnus`/`rb-sys`. [C]
5. Leia arquivos grandes em streaming (linha a linha), sem carregar tudo na memória. [A]
6. Linguagem recém-lançada tem documentação e exemplos desatualizados; tenha paciência. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Rust pode ser boa alternativa a C para extensões nativas | Toolchain mais simples, memória segura | 2015 | Sim, consolidou-se [C] |
| Não subestime o Ruby em I/O e regex | Benchmark | 2015 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Rust + Cargo + crates.io | Linguagem de sistema | Trechos críticos, ferramentas | App CRUD comum | Linux/macOS/Windows | Atual |
| gem `ffi` | Chamar bibliotecas nativas do Ruby | Integrar libs C/Rust | — | Ruby | Atual |
| crate `regex` / `pcre` | Expressões regulares | `regex` hoje é rápido [C] | — | Rust | Atual |
| TOML | Configuração | Cargo, pyproject | — | — | Atual |

## Receitas e comandos
```bash
curl https://sh.rustup.rs -sSf | sh     # 2026; original usava rustup.sh
cargo build --release && cargo run --release
```

## Como o Akita decidiria (heurísticas)
- Se o PM disser "isso está lento, reescreve em Rust/Go", ele mediria onde está o tempo e testaria a troca de biblioteca antes da troca de linguagem. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** medir antes; maturidade das bibliotecas conta.
- **Cuidado (bug grave no exemplo):** ver correções.

## Correções
| No original | Correto |
|---|---|
| `CString::new(result).unwrap().as_ptr()` retornado ao Ruby | Ponteiro pendurado: a CString é liberada ao fim da função. Use `into_raw()` e exponha uma função para liberar (`CString::from_raw`) [C] |
| "módulos `str::io`" | `std::io` |
| Rust "usa primariamente o Stack"; empréstimo com `&` "só uma única vez" | Rust usa heap normalmente (String, Vec); pode haver vários empréstimos imutáveis ou um mutável por vez [C] |
| Vec "possivelmente uma lista ligada" | Vec é array contíguo redimensionável [C] |

## Termos explicados para o PM
- **FFI:** ponte para uma linguagem chamar funções de outra.
- **Ownership/borrowing:** regras do Rust sobre quem é "dono" de cada dado, evitando vazamentos e acessos inválidos sem coletor de lixo.
- **Extensão nativa:** pedaço compilado (C/Rust) que acelera uma linguagem interpretada.

## Ligações
- Tradução: Regras de Otimização — https://akitaonrails.com/2008/07/21/tradu-o-regras-de-otimiza-o/
- [Small Bites] Brincando de Crawlers e algumas Dicas Úteis — https://akitaonrails.com/2015/05/15/small-bites-brincando-de-crawlers-e-algumas-dicas-uteis/
