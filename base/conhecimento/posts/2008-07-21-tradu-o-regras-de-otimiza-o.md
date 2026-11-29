# Tradução: Regras de Otimização

- **Fonte:** https://akitaonrails.com/2008/07/21/tradu-o-regras-de-otimiza-o/
- **Data:** 21/07/2008 · **Tipo:** tradução (wiki C2) com nota do Akita
- **Situação em 2026:** Atemporal · "não otimize ainda; meça antes" é regra permanente.
- **Marcação:** [A] o Akita diz ou endossa ao traduzir · [D] deduzido · [C] complemento seu

## Em uma frase
Primeira regra da otimização: não faça. Segunda: não faça ainda. Terceira: meça antes; escreva código claro e só acelere os poucos pontos que a medição apontar.

## Quando a LLM deve consultar este cartão
- Tentação de escrever código "otimizado" desde o início.
- O app está lento e é preciso decidir o que fazer.
- Escolher linguagem "rápida" versus produtiva.

## Regras práticas
1. Escreva primeiro pensando em clareza, flexibilidade e brevidade, não em desempenho. [A]
2. Antes de otimizar: (a) confirme que precisa; (b) meça onde o tempo é gasto (profiling); (c) ataque só as poucas áreas mais caras. [A]
3. Sem medição antes e depois, você não sabe se a "melhoria" melhorou. [A]
4. As maiores vitórias vêm de estrutura de dados e algoritmo (trocar O(N³) por O(N²), cache de resultados), não de micro-ajustes. [A]
5. "Mais simples" não é "mais sujo": rápido não precisa ser porco. [A, nota do Akita]
6. Codifique numa linguagem que facilite manutenção e reescreva só os gargalos numa linguagem rápida (camadas alternadas duras e macias). [A]
7. Ordem: faça funcionar, faça correto, faça rápido, faça barato. [A, atribuído a Alan Kay]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Simples ≠ sujo | Ninguém disse que rápido tem que ser sujo | 2008 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Profiler | Medir onde o tempo é gasto | Antes de otimizar | — | Qualquer (ex.: rbspy, py-spy, Chrome DevTools) [C] | Atemporal |
| C/Assembly para gargalos | Acelerar trechos críticos | Depois de medir | Código inteiro | — | Hoje também Rust via FFI [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM disser "está lento", ele pediria medição antes de qualquer reescrita e mostraria o ganho em números depois. [A/D]
- Se a LLM propuser trocar de linguagem por desempenho sem medir, ele recusaria. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** integralmente.
- **Concordo em parte:** decisões de arquitetura (ex.: N+1 queries, escolher índice no banco) merecem atenção desde cedo; "otimização prematura" não é desculpa para ignorar desempenho básico. [C]

## Termos explicados para o PM
- **Profiling:** medir quanto tempo cada parte do programa gasta, como cronometrar cada etapa de uma linha de produção.
- **O(N²):** notação de como o tempo cresce com o tamanho dos dados; O(N³) cresce bem mais rápido que O(N²).
- **Gargalo:** o ponto mais lento que segura todo o resto.

## Ligações
- [Primeiros Passos] Brincando de Rust + Ruby/FFI — https://akitaonrails.com/2015/06/05/primeiros-passos-brincando-de-rust-ruby-ffi/
