# [Akitando] #118 - Fiz um servidor de "SQL"?? | Entendendo Banco de Dados

- **Fonte:** https://akitaonrails.com/2022/05/09/akitando-118-fiz-um-servidor-de-sql-entendendo-banco-de-dados/ · vídeo https://www.youtube.com/watch?v=_7nISfpofec
- **Data:** 09/05/2022 · **Tipo:** transcrição Akitando #118 (com repositório de código no GitHub, link na descrição do vídeo)
- **Situação em 2026:** Atemporal · Tabela como coleção, SQL traduzido por parser, índices em árvore, journal/ACID, B-Tree em disco e cliente/servidor são a base de todo banco relacional.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Em 2-3 dias ele monta um "Stupid Database" em JavaScript (arrays como tabelas, funções `select/from/insert`, parser de SQL gerado com ANTLR a partir da gramática do SQLite, índices em árvore AVL, log de transações, servidor TCP) para mostrar que banco de dados não é mágica: é parser + estruturas de dados + disco + garantias de integridade — e que por isso ninguém deve fazer o próprio banco nem salvar dados como JSON num arquivo.

## Quando a LLM deve consultar este cartão
- PM pergunta "por que não salvamos tudo num arquivo JSON?" ou planilha.
- Decidir índices e investigar consulta lenta (`EXPLAIN`).
- Escolher banco para app pequeno/embarcado (SQLite) x servidor (PostgreSQL).
- Explicar ao PM o que é tabela, índice, transação, ACID, journal.
- Escolher formato de troca de dados (JSON x binário/Protobuf).
- Ensinar/treinar: projeto de estudo para entender banco por dentro.

## Regras práticas
1. **Não use arquivo JSON como banco.** Serializar tudo de novo a cada mudança é lento, ocupa ~40% a mais que o binário em memória, não permite alterar uma linha só e não garante integridade se cair a luz. Use um banco de verdade (SQLite para começar, PostgreSQL para servidor). [A base · C recomendação de SQLite]
2. **Não faça seu próprio banco de dados para produção**; existem décadas de pesquisa em cada parte. Faça só como exercício de estudo. [A]
3. Índice acelera leitura e encarece escrita (cada índice é mais uma árvore para atualizar em insert/update/delete). Crie o mínimo que cobre as consultas mais comuns; índice composto para filtros combinados. [A]
4. Use `EXPLAIN` para ver como o banco executa a consulta e se usa índice ou faz table scan. [A]
5. Teste desempenho com volume realista: com 37 linhas tudo é rápido; com 10 milhões a diferença aparece (150 ms table scan x ~40 ms com índice, em memória). [A]
6. Banco relacional garante ACID: o que ele confirmou está gravado; transação executa inteira ou nada. Use transações em operações que precisam ser "tudo ou nada" (ex.: lançar pagamento e baixar saldo). [A base · D exemplo]
7. JSON é bom para APIs com poucos dados e para humanos lerem; para alto volume (jogos, comunicação entre serviços) use formato binário (Protobuf). [A]
8. Para arquivos grandes, leia em stream (pedaços), não tudo de uma vez na memória. [A]
9. Para entender um parser, use `console.log` nos nós da árvore; documentação nem sempre ajuda. [A]
10. Tenha testes automatizados até em projeto de fim de semana; não precisa seguir TDD à risca — "só faz a porra do teste". [A]
11. Experimente código bizarro em projetos de treino; é assim que surgem ideias novas. [A]
12. Gramática pronta antes de escrever uma: o repositório de gramáticas do ANTLR tem quase todas as linguagens. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Cursos de banco começam "do zero ao 100" (instalar MariaDB e sair digitando SQL) | Não explicam onde ficam os dados nem para que serve índice | 2022 | Sim |
| SQLite é o banco SQL mais simples e mais usado do mundo | Está em roteadores, celulares, IoT | 2022 | Sim |
| Para entender banco de verdade, estude o código do SQLite | É completo e pequeno (amalgamation) | 2022 | Sim |
| Índice não pode ser criado em tudo | Custo de escrita | Atemporal | Sim |
| Testes ajudaram muito mesmo num exercício | Sem eles levaria o dobro do tempo | 2022 | Sim |
| Prefere Ruby ou Crystal, mas usou JavaScript pelo público | — | 2022 | Pessoal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| SQLite | Banco embutido em arquivo | Apps pequenos, mobile, IoT, protótipos; até produção web moderada [C] | Muitas escritas concorrentes de vários servidores | Todos | Atual (muito usado com Rails 8, Litestream) [C] |
| PostgreSQL / MySQL / MariaDB / SQL Server / Oracle | Bancos relacionais servidor | Sistemas multiusuário | — | Linux/Windows | Atuais |
| ANTLR4 (+ repositório grammars-v4) | Gerar lexer/parser | Linguagens, SQL, DSLs | Formato simples com parser pronto | Java (gera JS, Python, etc.) | Atual |
| Node.js REPL, `prompt-sync`, `eval` | Prototipar interpretador | Estudo | `eval` com entrada de usuário em produção [C] | Node | Atuais |
| Jest | Testes em JavaScript | Testes unitários | — | Node | Atual (Vitest é alternativa comum) [C] |
| AVL tree | Índice em memória | Estudo | Disco (use B-Tree) | — | Conceito |
| B-Tree / B+Tree | Tabelas e índices em disco | Todo banco relacional | — | — | Atual |
| PL/pgSQL, PL/SQL, T-SQL | Stored procedures | Lógica perto dos dados | Regra de negócio espalhada sem testes [C] | Postgres/Oracle/SQL Server | Atuais |
| Protobuf | Serialização binária | Serviços internos, alto volume | API pública simples | — | Atual |
| `object-sizeof` | Medir memória de objetos JS | Estudo | — | Node | — |

## Receitas e comandos
```js
// "SELECT name FROM users WHERE city = 'Gotham' ORDER BY name DESC" no fake SQL dele:
select('name', orderBy('name', 'desc', from('users', { where: "users.city == 'Gotham'" })))
```
```bash
antlr4 -Dlanguage=JavaScript SqliteLexer.g4 SqliteParser.g4   # gera lexer, parser e Listener
```
(No vídeo aparece `-Djavascript`; a opção oficial é `-Dlanguage=JavaScript`.) [A · C correção]
Fluxo do parser: texto → stream → Lexer → tokens → Parser → Parse Tree → `ParseTreeWalker` + Listener (`enterInsert_stmt`/`exitInsert_stmt`) → string JavaScript → `eval`. [A]
Índice: AVL por coluna; insert "decorado" grava na tabela e em todos os índices. Journal: decorator grava a operação num arquivo em modo append antes de executar; ao iniciar, faz replay. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM quiser guardar dados do sistema num JSON ou planilha "por simplicidade", ele recusaria e proporia SQLite/PostgreSQL. [A/D]
- Se uma consulta estiver lenta, ele rodaria `EXPLAIN` e veria índices antes de qualquer outra coisa. [A]
- Se o PM pedir para "indexar tudo", ele explicaria o custo de escrita. [A]
- Se alguém quiser criar um banco próprio para o produto, ele diria que é para estudo, não para produção. [A]
- Se o PM quiser aprender como banco funciona, ele indicaria refazer o exercício na linguagem favorita e depois ler o SQLite. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** tudo o que é conceito; a lição "não use JSON como banco" é a mais útil para o PM.
- **Complemento de segurança:** o atalho com `eval` é aceitável só em estudo; com entrada de usuário vira execução de código arbitrário, primo da injeção de SQL. Em produção, use sempre consultas parametrizadas. [C]
- **Complemento:** PostgreSQL também resolve muitos casos que antes pediam NoSQL (colunas JSONB, busca textual), reforçando o "SQL por padrão" do #110. [C]

## Correções
| No original | Correto |
|---|---|
| `delete` implementado com `pop` | `pop` remove só o último elemento do array; o certo é `filter` ou `splice` nos índices encontrados |
| O PostgreSQL faz JIT com LLVM das stored procedures | O JIT do PostgreSQL (desde a versão 11) compila expressões e leitura de linhas das consultas, não o código PL/pgSQL |
| Redis usa variação de B-Tree | Redis usa tabelas hash, skiplists e outras estruturas em memória; B-Trees são típicas de bancos em disco (SQLite, PostgreSQL, MySQL/InnoDB) |
| `antlr4 -Djavascript` | `antlr4 -Dlanguage=JavaScript` |
| "Unidade de alocação padrão de 4 KB é o tamanho do setor" | 4 KB é o tamanho padrão do cluster/bloco do sistema de arquivos; setores físicos são de 512 B ou 4 KB |

## Termos explicados para o PM
- **Tabela / linha / coluna:** lista de registros; cada registro é uma linha; cada campo é uma coluna.
- **SQL:** linguagem para pedir dados ao banco (`SELECT`, `INSERT`, `UPDATE`, `DELETE`).
- **Parser / transpiler:** programa que entende um texto (SQL) e o converte em outra coisa (aqui, JavaScript).
- **Índice:** árvore ordenada que acelera buscas por uma coluna.
- **Table scan:** ler a tabela inteira para responder.
- **`EXPLAIN`:** comando que mostra o plano de execução da consulta.
- **ACID / transação:** garantias de que as operações são completas, consistentes, isoladas e duráveis.
- **Journal / log de transações:** diário gravado antes de alterar os dados, para recuperar depois de uma queda.
- **Serializar (marshalling):** converter objetos da memória em texto/bytes (ex.: JSON) e vice-versa.
- **B-Tree:** árvore com muitos valores por nó, feita para ler blocos do disco de uma vez.
- **Cliente/servidor:** o banco fica num processo que recebe comandos pela rede; os programas são clientes.

## Ligações
- Akitando #117 (compiladores, parser, ANTLR): https://akitaonrails.com/2022/04/15/akitando-117-linguagem-compilada-vs-interpretada-qual-e-melhor/
- Akitando #95 (árvores, AVL, B-Tree, índices): https://akitaonrails.com/2021/04/06/akitando-95-arvores-o-comeco-de-tudo/
- Akitando #103 (journaling em sistemas de arquivos): https://akitaonrails.com/2021/08/03/akitando-103-todos-os-sistemas-de-arquivos-de-fat-a-zfs/
- Akitando #110 (SQL por padrão, réplicas, cache): https://akitaonrails.com/2021/12/08/akitando-110-como-fazer-o-ingresso-com-escalar-conceitos-intermediarios-de-web/
- Akitando #93 (serialização, Protobuf, memória): https://akitaonrails.com/2021/03/06/akitando-93-hello-world-como-voce-nunca-viu-entendendo-c/
