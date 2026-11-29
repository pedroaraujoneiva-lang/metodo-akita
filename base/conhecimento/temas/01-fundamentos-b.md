# Tema 01 · Fundamentos (B) — como o computador, os dados e os sistemas funcionam por baixo

Lote: `lotes/01-fundamentos-b.json` · 18 posts do Akitando (#70 a #118, fev/2020 a mai/2022).
Cartões em `llm/conhecimento/posts/`. Marcação: [A] o Akita diz · [D] deduzido · [C] complemento, não é do Akita.

## 1. Mapa do tema

| Subtema | Posts (cartões) |
|---|---|
| Hardware, CPU, bits e Assembly | #80, #86, #87, #97 |
| Teoria da computação (Turing, Von Neumann, máquinas de estado, limites) | #86, #87 |
| Representação de dados (binário x texto, encoding, tipos numéricos, float) | #80, #91, #93 |
| Memória (stack, heap, ponteiros, memória virtual, swap, NX/ASLR) | #93, #94, #97 |
| Estruturas de dados e algoritmos (array, lista, hash, árvores, Big O) | #94, #95, #116 (Huffman) |
| Armazenamento e sistemas de arquivos (MBR/GPT, RAID, NAS, FAT, NTFS, ZFS, btrfs) | #101, #102, #103 |
| Compressão e multimídia (RLE, Huffman, LZ77, JPEG, H.264) | #116, #70 (zlib no Git) |
| Linguagens e compiladores (lexer, parser, AST, IR, JIT, AOT) | #117, #91, #93 |
| Bancos de dados (índices, ACID, journal, B-Tree, JSON x banco) | #118, #95, #110 |
| Arquitetura web e escala (cache, CDN, filas, sala de espera) | #110 |
| Ferramentas e ecossistema (Git, licenças, Java/OpenJDK) | #70, #74 |
| História e carreira | #74, #96, #97 |

## 2. Princípios recorrentes

1. **Entenda a camada de baixo antes de escolher ou depurar.** Quem só monta Lego de alto nível trabalha por superstição. [A] — #80, #91, #93, #97, #101, #117, #118
2. **Tudo é troca (trade-off).** Índice: leitura x escrita; compressão: tamanho x CPU; RAID: espaço x segurança; JIT x AOT: memória x flexibilidade; Red-Black x AVL. [A] — #94, #95, #103, #116, #117, #118
3. **Meça antes de otimizar; teste antes de mudar.** [A] — #80, #110, #118
4. **Árvores estão em tudo**: sistemas de arquivos, índices de banco, AST, DOM, Huffman. [A] — #95, #102, #103, #116, #117, #118
5. **Código é para pessoas**; o compilador reescreve tudo para a máquina. Nomes claros, nada de número mágico, sem copiar e colar. [A] — #80, #93, #94, #117
6. **Não reinvente o que já existe** (hashtable da linguagem, parser pronto, banco de dados, `Math.PI`). Implemente só para aprender. [A] — #94, #117, #118
7. **Todo arquivo é binário; formato se reconhece pelo conteúdo** (magic bytes), não pela extensão. [A] — #80, #91
8. **Linguagem/framework raramente é o gargalo**; arquitetura, índices, cache e filas são. [A] — #110, #117, #93
9. **Leia a fonte oficial e estude os clássicos** (Pro Git, Cormen, Tanenbaum, código do SQLite). [A] — #70, #94, #95, #118
10. **Backup e originais são sagrados.** [A] — #96, #101, #116
11. **Desconfie de fornecedor único e de promessas verbais**; licença por escrito. [A] — #70 (BitKeeper), #74 (Sun/Oracle)
12. **Errar faz parte; corrija rápido e não repita.** Ele mesmo publica erratas longas. [A] — #94, #95

## 3. Heurísticas de decisão (Se o PM pedir X → o Akita tende a Y)

### Dados, números e formatos
- **Calcular dinheiro (preço, juros, reajuste, imposto)** → inteiros em centavos ou tipo decimal (`NUMERIC` no banco, `Decimal`/`BigDecimal` no código); nunca float. (#93)
- **Comparar valores com casas decimais** → tolerância ou decimal; `0.1 + 0.2 != 0.3`. (#93)
- **Ler um arquivo "estranho" ou validar upload** → abrir em hexadecimal/`file`, checar magic bytes, não confiar na extensão. (#80, #91)
- **Acentos quebrados** → problema de encoding; padronizar UTF-8 (CSV para Excel: UTF-8 com BOM [C]). (#91)
- **Guardar dados do sistema num JSON/planilha "por simplicidade"** → não; SQLite para começar, PostgreSQL para servidor. (#118)
- **Trocar dados entre serviços em alto volume** → formato binário (Protobuf); API pública simples → JSON. (#93, #118)
- **Datas** → ISO 8601 com ano de 4 dígitos. (#80, #102)
- **Muitos sim/não num campo** → bitmask só se espaço importar; senão, colunas claras. (#102 [A] + [C])

### Banco de dados
- **"Use NoSQL porque escala"** → SQL por padrão; NoSQL só com justificativa e números. (#110)
- **Consulta lenta** → `EXPLAIN`, procurar table scan e índice faltando antes de mexer em servidor ou código. (#95, #110, #118)
- **"Indexa tudo"** → não; cada índice encarece insert/update/delete. Índice nos filtros mais usados; composto quando filtra junto. (#95, #118)
- **Relatório pesado** → réplica de leitura + job em segundo plano + guardar o arquivo gerado. (#110)
- **Operação "tudo ou nada"** → transação (ACID). (#118)
- **Busca exata por chave** → hash/dicionário; **faixa ou ordem** → índice B-Tree/árvore. (#94, #95 + [C])
- **"Vamos criar nosso próprio banco"** → só como estudo. (#118)

### Web, escala e integrações
- **Sistema com pico de acesso (abertura de inscrições, prazo final de envio)** → cache com TTL nas páginas iguais para todos, CDN para estáticos, banco/cache em serviços separados, filas com workers, teste de carga [C]. (#110)
- **Integração com serviço externo lento/instável (pagamento, sistema legado, portal do governo)** → job em fila persistida, não `async/await` solto; máquina de estados para o status; se o recurso aguenta poucos acessos, **sala de espera** com token e liberação em lotes. (#110)
- **Guardar arquivos enviados** → armazenamento externo (S3 ou similar), nunca no disco do servidor web (shared nothing). (#110)
- **"Reescrever em outra linguagem para ficar rápido"** → métricas primeiro (APM), atacar os 3 maiores ofensores, índice e cache antes. (#110, #117)
- **Proteger venda/inscrição contra robôs** → WAF/Cloudflare. (#110)
- **Arquitetura no dia 1** → começar simples; acrescentar cache/fila/sala de espera quando a escala justificar. (#110)

### Algoritmos e estruturas
- **Fluxo com status (pedido, proposta, contrato, chamado)** → máquina de estados explícita. (#86, #110)
- **Ficou lento com dado real** → procurar laço dentro de laço (O(n²)) e estrutura errada; testar com volume realista. (#94)
- **Roteirizar muitos pontos (ex.: entregas de uma frota)** → problema NP-difícil; heurísticas/bibliotecas de otimização [C], nunca força bruta. (#94)
- **Ler fórmulas/regras configuráveis** → gramática + parser (ou biblioteca), não `split`. (#117)
- **Recursão sobre entrada do usuário** → garantir parada; preferir iteração. (#80, #93)
- **Precisa de estrutura ordenada** → biblioteca padrão (TreeMap, `std::map`); não implementar. (#95)

### Infraestrutura, armazenamento e segurança
- **Notebook/computador de trabalho** → criptografia de disco ligada (BitLocker/FileVault/LUKS), chave de recuperação guardada. (#103)
- **Descartar computador** → disco criptografado: destruir a chave; senão, apagamento seguro. (#103)
- **Servidor de arquivos/backup** → NAS ou ZFS/btrfs com RAID com redundância (nunca RAID 0) + snapshots + cópia fora do local [C]. (#101, #103)
- **Atualização arriscada** → snapshot antes. (#103)
- **Pendrive entre Windows/Mac/Linux** → exFAT. (#102, #103)
- **Máquina velha lenta** → SSD/NVMe. (#101)
- **Servidor/VM lento sem motivo** → olhar falta de RAM/swap. (#97)
- **Secure Boot, NX, ASLR** → manter ligados. (#97, #101)
- **Senhas em arquivo de texto** → nunca, nem "apagado depois". (#103)

### Ferramentas, licenças e linguagens
- **Controle de versão** → Git desde o primeiro arquivo; merges frequentes; rebase só em branch local. (#70)
- **Código sigiloso de cliente** → repositório privado; auto-hospedar (GitLab) só com motivo [C sobre o custo]. (#70)
- **Equipe interna** → todo mundo vê todo o código (menos segredos). (#70)
- **Precisa de Java** → distribuição OpenJDK, não Oracle JDK pago. (#74)
- **Tecnologia "grátis" de uma empresa só** → ler licença; risco de mudar as regras. (#70, #74)
- **"Qual linguagem é mais rápida?"** → falsa pergunta: tudo vira código de máquina (AOT ou JIT); avaliar o problema e o ecossistema. (#117)
- **Aprender de verdade** → C ou Rust + uma linguagem produtiva (Python/JS); livro de algoritmos. (#93, #94)

### Imagens e mídia
- **Formato de imagem** → foto: JPEG; traço/texto/transparência: PNG; em 2026, WebP/AVIF no site [C]. (#116)
- **Gravar e editar vídeo** → formato profissional (ProRes/DNxHR); entregar em H.264/H.265. Nunca recomprimir JPEG/vídeo repetidas vezes. (#116)
- **Servidor web** → respostas comprimidas (gzip ou melhor). (#116)

## 4. Tecnologias (com datas)

| Recomenda | Desde/quando | Evita | Fonte |
|---|---|---|---|
| Git (+ GitLab privado para clientes) | 2007; reafirmado em 2020 | SourceSafe, ClearCase, CVS, Subversion | #70 |
| OpenJDK | 2020 | Oracle JDK pago | #74 |
| PostgreSQL ("que eu prefiro"), SQL por padrão | 2021 | NoSQL sem justificativa; MongoDB como solução de lentidão | #110 |
| Redis (fila, cache, pub/sub), Memcached | 2021 | `async/await` solto para trabalho crítico | #110 |
| Cloudflare, CDN | 2021 | — | #110 |
| SQLite (estudar e usar em embarcados) | 2022 | Arquivo JSON como banco | #118 |
| ZFS (FreeBSD para servidor), btrfs (usa no Manjaro) | 2021 | FAT para dados, ext4 "chegou ao limite" | #103 |
| exFAT para troca | 2021 | — | #103 |
| Criptografia de disco | 2021 | Compressão transparente de disco (opinião dele) | #103, #116 |
| SSD/NVMe, Synology NAS | 2021 | HD mecânico como disco principal; RAID 0 | #101 |
| C ou Rust para aprender; Swift/Rust para memória sem GC | 2021 | Achar que linguagem "cola" serve para sistemas | #93, #94 |
| JPEG e PNG; H.265 para exportar; ProRes/DNxHR para gravar | 2022 | WebP (opinião datada) | #116 |
| ANTLR para parsers | 2022 | Parser na mão com `split` | #117, #118 |
| Apple M1/ARM com entusiasmo | 2020 | — | #87 |
| WSL2 / Windows com Linux por cima | 2020 | — | #74, #117 |

## 5. Evolução das opiniões
- **Distribuição normal e hash**: no #94 (mar/2021) diz que a função de hash ideal é "gaussiana"; no #95 (abr/2021) corrige para uniforme. (#94 → #95)
- **Complexidade**: no #94 diz que exponencial é O(2ⁿ) e fatorial é a pior; no #95 "corrige" para O(nⁿ) e diz que exponencial é pior — a correção é que está errada (ver cartão #95). Usar a versão do #94.
- **Stack e strings em C**: o #93 diz que a string é copiada inteira na pilha; o #94 corrige (fica em `.rodata`, só o ponteiro é copiado).
- **Inicialização de ponteiros**: exemplos do #94 usam `malloc` sem zerar; no #95 ele mesmo admite e recomenda `NULL`/`calloc`.
- **Filas no banco x Redis**: no #110 (2021) começa dizendo "tabela Jobs no banco" e conclui que "na realidade a maioria grava no Redis". Em 2026 o ecossistema voltou a usar o banco (Rails 8/Solid Queue) [C].
- **Sistemas de arquivos**: #103 (2021) aposta em btrfs como futuro do Linux; cartões de outros lotes citam um post de 2026 "Usuários Linux: sempre escolham BTRFS, não EXT4" — consistente (conferir no catálogo).
- **ARM x Intel**: #87 (2020) prevê o fim da hegemonia da Intel; cartões de outros lotes citam "A Volta da Intel: ARM64 vs X86-64 (2026)", sugerindo revisão posterior (conferir).

## 6. Contradições e tensões
- **Compressão**: #103 e #116 desaconselham compressão transparente no disco; contradiz a prática atual de ZFS/btrfs com LZ4/Zstd [C]. Tensão interna: no #110 e #116 ele elogia comprimir respostas HTTP.
- **Regex e linguagens**: #86 diz corretamente que regex não lida com aninhamento; #117 diz que linguagens de programação são "linguagens regulares" (errado). Usar #86.
- **"Abstração custa desempenho"** (#80) x **"compilador escreve melhor que você"** e JIT aproximando de C (#117): conciliar com "meça".
- **"Linguagem cola nunca serve para sistemas"** (#93) x **"linguagem/framework não importa para escalar"** (#110): ambos valem, em contextos diferentes (sistemas de base x aplicações web).
- **Código aberto para toda a equipe** (#70) x **GitLab privado para clientes** (#70): aberto dentro, fechado para fora.
- **Ser neutro sobre pirataria** (#87) x **pagar por tudo hoje**: posição pessoal, sem impacto técnico.

## 7. O que está datado (e o substituto em 2026)
| Ideia | Situação | Substituto / atualização |
|---|---|---|
| Oracle x Google "sem veredito" (#74) | Encerrado em 2021 (fair use) | — |
| Branch `master`, SHA-1 no Git (#70) | Mudou | `main`; SHA-256 em transição |
| Surface Pro X/SQ1 decepcionante, emulação x86 ruim no Windows ARM (#87) | Datado | Snapdragon X + Prism |
| Supercomputador nº 1 é ARM (#87) | Datado | Topo do TOP500 é x86+GPU (conferir) |
| WebP/VP9 "sem adoção" (#116) | Errado hoje | WebP/AVIF universais; YouTube usa VP9/AV1 |
| Velocidades de USB 3.2/Thunderbolt 3/NVMe 3 GB/s (#101) | Subiram | USB4/TB5; NVMe PCIe 5 |
| Redis como único NoSQL usado; licença aberta (#110) | Mudou | Valkey; filas no PostgreSQL também |
| Drobo como NAS (#101) | Empresa faliu | Synology, TrueNAS |
| ReiserFS (#103) | Removido do kernel | ext4/XFS/btrfs |
| SMB/CIFS explicado ao contrário (#103) | Errado | SMB3; desligar SMB1 |
| Anti-cheat exige desligar Secure Boot (#101) | Inverteu | Vários exigem Secure Boot ligado |
| Oracle JDK licenças 2019 (#74) | Mudou de novo | Assinatura por funcionário (2023); usar OpenJDK |

## 8. Índice do lote
| Data | Título | URL | Cartão | Situação 2026 |
|---|---|---|---|---|
| 05/02/2020 | #70 Entendendo GIT | https://akitaonrails.com/2020/02/05/akitando-70-entendendo-git-nao-e-um-tutorial/ | completo | Atemporal |
| 18/03/2020 | #74 Emacs vs Java, Oracle vs Google | https://akitaonrails.com/2020/03/18/akitando-74-emacs-vs-java-oracle-vs-google/ | completo | Histórico |
| 04/06/2020 | #80 Guia +Hardcore de Introdução à Computação | https://akitaonrails.com/2020/06/04/akitando-80-o-guia-hardcore-de-introducao-a-computacao/ | completo | Atemporal |
| 23/10/2020 | #86 O Computador de Turing e Von Neumann | https://akitaonrails.com/2020/10/23/akitando-86-o-computador-de-turing-e-von-neumann-por-que-calculadoras-nao-sao-computadores/ | completo | Atemporal |
| 27/11/2020 | #87 Turing Complete, Emuladores e o Chip ARM M1 | https://akitaonrails.com/2020/11/27/akitando-87-turing-complete-emuladores-e-o-chip-arm-m1/ | completo | Atemporal |
| 20/01/2021 | #91 Diferença entre Arquivos Binário e Texto | https://akitaonrails.com/2021/01/20/akitando-91-qual-a-real-diferenca-entre-arquivos-binario-e-texto/ | completo | Atemporal |
| 06/03/2021 | #93 Hello World Como Você Nunca Viu (C) | https://akitaonrails.com/2021/03/06/akitando-93-hello-world-como-voce-nunca-viu-entendendo-c/ | completo | Atemporal |
| 22/03/2021 | #94 O que vem Depois do Hello World | https://akitaonrails.com/2021/03/22/akitando-94-o-que-vem-depois-do-hello-world-consertando-meu-c/ | completo | Atemporal |
| 06/04/2021 | #95 Árvores: O Começo de Tudo | https://akitaonrails.com/2021/04/06/akitando-95-arvores-o-comeco-de-tudo/ | completo | Atemporal |
| 20/04/2021 | #96 Estrada do Futuro em 1996 | https://akitaonrails.com/2021/04/20/akitando-96-estrada-do-futuro-em-1996-meus-19-anos/ | curto | Histórico |
| 13/05/2021 | #97 Só Precisamos de 640 kB? | https://akitaonrails.com/2021/05/13/akitando-97-so-precisamos-de-640-kb-de-memoria-16-bits-ate-64-bits/ | completo | Atemporal |
| 06/07/2021 | #101 Dispositivos de Armazenamento | https://akitaonrails.com/2021/07/06/akitando-101-tudo-que-voce-queria-saber-sobre-dispositivos-de-armazenamento/ | completo | Atual |
| 20/07/2021 | #102 Sistemas de Arquivos: FAT | https://akitaonrails.com/2021/07/20/akitando-102-entendendo-sistemas-de-arquivos-fat/ | completo | Atemporal |
| 03/08/2021 | #103 Todos os Sistemas de Arquivos: de FAT a ZFS | https://akitaonrails.com/2021/08/03/akitando-103-todos-os-sistemas-de-arquivos-de-fat-a-zfs/ | completo | Atual |
| 08/12/2021 | #110 Como fazer o Ingresso.com escalar? | https://akitaonrails.com/2021/12/08/akitando-110-como-fazer-o-ingresso-com-escalar-conceitos-intermediarios-de-web/ | completo | Atemporal |
| 23/03/2022 | #116 Compressão de Dados e Multimídia | https://akitaonrails.com/2022/03/23/akitando-116-de-5-tera-a-25-giga-compressao-de-dados-e-multimidia/ | completo | Atemporal |
| 15/04/2022 | #117 Linguagem Compilada vs Interpretada | https://akitaonrails.com/2022/04/15/akitando-117-linguagem-compilada-vs-interpretada-qual-e-melhor/ | completo | Atemporal |
| 09/05/2022 | #118 Fiz um servidor de "SQL" | https://akitaonrails.com/2022/05/09/akitando-118-fiz-um-servidor-de-sql-entendendo-banco-de-dados/ | completo | Atemporal |
