# [Akitando] #16 - Sua Linguagem NÃO É Especial! (Parte 2)

- **Fonte:** https://akitaonrails.com/2018/10/04/akitando-16-sua-linguagem-nao-e-especial-parte-2/ · vídeo https://www.youtube.com/watch?v=XcTTajFENHI
- **Data:** 04/10/2018 · **Tipo:** transcrição Akitando #16
- **Situação em 2026:** Atemporal · genealogia de recursos (OO, GC, pattern matching, CSP, inferência de tipos, regex, JSON); tem alguns erros históricos.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Quase nada nas linguagens "modernas" é novo: OO e GC vêm do Simula (1967), tipos abstratos do CLU de Barbara Liskov (1974), patterns do SNOBOL (1962), call-by-pattern do Hope/NPL, CSP do Hoare, inferência de tipos da família ML; e linguagens "velhas" como Fortran e COBOL seguem em uso (o SciPy é em boa parte Fortran e C).

## Quando a LLM deve consultar este cartão
- Escolher paradigma (OO, funcional, lógico, array) para um problema.
- Explicar ao PM por que Python é rápido em ciência (por baixo é C/Fortran).
- Evitar hype: "Go inventou concorrência", "Java inventou OO/GC".

## Regras práticas
1. Não decore nomes ("Hopper inventou o COBOL"); busque as fontes (ela fez A-0, ARITH-MATIC, FLOW-MATIC; o COBOL foi inspirado nelas). [A]
2. Existem mais paradigmas que OO × funcional × imperativo: lógico/declarativo (Prolog, e SQL tem a mesma base relacional), array (APL, Julia, Mathematica). Escolha o que encaixa no problema. [A]
3. Erlang/Elixir e JavaScript não são linguagens "puramente funcionais"; têm funções. Puramente funcionais são Miranda, Haskell, Clean. [A]
4. Para desempenho numérico em Python, use bibliotecas com núcleo em C/Fortran (SciPy, NumPy); Python puro nunca terá esse desempenho. [A]
5. Princípio de Substituição de Liskov (o "L" do SOLID) vem de Barbara Liskov, criadora do CLU; conheça a origem dos conceitos que você usa. [A]
6. Tipagem forte não exige declarar tudo: inferência de tipos dá segurança sem verbosidade. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "O mundo é muito maior do que seu JavaScript" | Genealogia | 2018 | Sim |
| Padrões do SNOBOL são mais poderosos que regex | Gramáticas, não só expressões regulares | — | Sim (PEG/parsers modernos fazem isso) [C] |
| Elixir salvou-nos da sintaxe de Prolog do Erlang | Sintaxe | 2018 | Opinião |
| Fortran e COBOL seguem vivos e ganham recursos | Versões novas | 2018 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Prolog | Programação lógica | Regras, inferência | App comum | Qualquer | Nicho |
| Haskell / OCaml / F# | Funcional tipado | Compiladores, finanças | Time sem experiência | Qualquer | Atuais |
| Erlang / Elixir | Concorrência com mensagens | Tempo real | — | BEAM | Atuais |
| Go | CSP (goroutines/channels) | Serviços, CLI | — | Qualquer | Atual |
| SciPy / NumPy | Cálculo numérico em Python | Ciência de dados | — | Qualquer | Atuais |
| Julia | Computação numérica | Ciência | — | Qualquer | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser cálculo numérico pesado, ele usaria Python com bibliotecas nativas (ou Julia/Fortran), não Python puro. [A]
- Se alguém vender um recurso como "revolucionário", ele procuraria a origem histórica antes de se impressionar. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a tese central e o convite a ir às fontes.
- **Concordo em parte:** algumas genealogias são simplificadas demais (ver Correções).
- **Discordo / alternativa:** nada relevante além das correções.

## Correções
| No original | Correto |
|---|---|
| "Hoare inventou OCCAM e foi onde implementou CSP primeiro" | Occam foi criada por David May na Inmos (1983), baseada no CSP de Hoare (1978) [C] |
| Go, Java 10, Kotlin, Rust, Swift usam "Hindley-Milner" | Usam inferência local/bidirecional, inspirada mas não igual ao Hindley-Milner completo (que está em ML, Haskell, OCaml) [C] |
| Indentação do Python inspirada em ISWIM/Occam | A indentação do Python veio da linguagem ABC; a "regra do impedimento" (off-side rule) é de Landin/ISWIM [C] |
| JSON derivado do REBOL | Crockford descreve o JSON como subconjunto do JavaScript; a ligação com REBOL é citada, mas precisa conferir [C] |
| "no fim dos anos 50 você já tinha ALGOL, Pascal" | Pascal é de 1970 [C] |
| Percentuais do código do SciPy (20% C, 30% Fortran, 45% Python) | Variam por versão; confira no repositório atual [C] |

## Termos explicados para o PM
- **Paradigma:** estilo de pensar o programa (objetos, funções, regras lógicas, vetores).
- **Pattern matching:** comparar um dado com um formato e extrair pedaços dele.
- **CSP:** processos que conversam por canais (base das goroutines do Go).
- **Inferência de tipos:** o compilador descobre sozinho o tipo das variáveis.
- **SOLID:** cinco princípios de design orientado a objetos.

## Ligações
- Akitando #15 - Sua Linguagem NÃO É Especial! (Parte 1): https://akitaonrails.com/2018/10/02/akitando-15-sua-linguagem-nao-e-especial-parte-1/
- O Obrigatório "Por Que Elixir?": https://akitaonrails.com/2015/12/01/o-obrigatorio-por-que-elixir-visao-pessoal/
