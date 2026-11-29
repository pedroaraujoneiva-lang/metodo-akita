# [Akitando] #41 - Entendendo Back-End para Iniciantes em Programação (Parte 2) | Série "Começando aos 40"

- **Fonte:** https://akitaonrails.com/2019/02/27/akitando-41-entendendo-back-end-para-iniciantes-em-programacao-parte-2-serie-comecando-aos-40/
- **Data:** 27/02/2019 · **Tipo:** transcrição Akitando #41
- **Situação em 2026:** Atemporal na história e nos conceitos (2 e 3 camadas, componentes, interfaces, tipos, gerenciamento de dependências); algumas opiniões sobre linguagens (Go, Scala) e ferramentas (Go `dep`) estão Datadas.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Você nunca escreve software do zero: dos componentes COM/OCX ao J2EE, de arquivos compartilhados a 3 camadas, de JARs a Bundler/Cargo, a história do back-end é a de reusar código alheio — e gerenciar dependências e versões é parte permanente do trabalho.

## Quando a LLM deve consultar este cartão
- Adicionar ou atualizar bibliotecas num projeto do PM.
- Explicar ao PM o que é arquitetura cliente-servidor/3 camadas, API, interface.
- Escolher entre linguagens com tipagem estática, dinâmica ou inferida.
- Avaliar Go, Scala, Elixir, Java, Ruby para um projeto.

## Regras práticas
1. Nunca compartilhe um arquivo de banco de dados pela rede para vários programas escreverem: corrompe. Use um servidor de banco de dados que medeia o acesso. [A]
2. Separe lógica de negócio do banco e do cliente (3 camadas): cliente → servidor de aplicação → banco. Lógica pesada em stored procedures sobrecarrega o banco. [A]
3. Programe contra interfaces: quem consome não precisa saber como foi implementado. [A]
4. Leia arquivos grandes por stream (pedaço a pedaço), não carregue tudo. "Ver" um arquivo na rede não é "ter" o arquivo. [A]
5. Declare dependências num arquivo com versões (Gemfile, package.json, pyproject, Cargo.toml) e use o gerenciador de pacotes da linguagem. [A]
6. Não atualize todas as bibliotecas de uma vez para a última versão (quebra); também não fique para sempre em versões velhas com falhas de segurança. Atualize aos poucos e ajuste o código. [A]
7. Biblioteca abandonada ou insegura obriga a trocar e reescrever a parte que dependia dela; escolha dependências com cuidado. [A]
8. Estude tipos, seja a linguagem estática ou dinâmica: "escolha o molde errado e o biscoito sai do tamanho errado". [A]
9. Quando o servidor tem que ficar sempre de pé (telecom, chat), considere plataformas feitas para isso (Erlang/Elixir, JVM). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Java é mais "orientado a classes" que a objetos; Smalltalk é a melhor OO | Nem tudo é objeto em Java | Atemporal | Opinião técnica válida |
| Ruby on Rails mostrou que linguagem não precisa ser clone de C++ nem ter IBM/Microsoft por trás | Adoção por signatários do Manifesto Ágil | Histórico | Sim |
| Sintaxe do Erlang é "horrível" para o século XXI; Elixir moderniza | Produtividade | 2019 | Sim (opinião) |
| Go é "um passo para trás" | Tipos pobres, ponteiro nulo, sem generics fortes, "síndrome do Google de reinventar a roda" | 2019 | Datado em parte: Go ganhou generics (1.18, 2022) e módulos; segue muito usado em infraestrutura. Ele mesmo admite que Go "trouxe coisas importantes" [C] |
| Scala estagnou por incompatibilidade binária entre versões | Bibliotecas precisam recompilar | 2019 | Scala 3 (2021) melhorou com TASTy; nicho [C] |
| Gerenciamento de dependências é "praga que vai te perseguir a carreira toda" | DLL Hell, Maven, npm | Atemporal | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| COM/OCX/ActiveX, CORBA, J2EE/EJB, SOAP | Componentes e chamadas remotas | — | Novos projetos | — | Legados; hoje REST/JSON, gRPC [C] |
| Maven/Gradle, NuGet, CPAN, Composer, Bundler, pip, npm/Yarn, Hex, Cargo | Gerenciar dependências | Sempre | — | Por linguagem | Atuais; Python ganhou `uv`/Poetry, Go usa módulos (o `dep` foi abandonado) [C] |
| Groovy / Grails | JVM com sintaxe tipo Ruby | Gradle | — | JVM | Nicho |
| Scala | JVM funcional + OO | Big data (Spark) | Time sem experiência funcional [D] | JVM | Nicho |
| Erlang / Elixir / Phoenix | Atores, supervisores, sempre no ar | Chat, tempo real | — | BEAM | Atuais |
| Go | Binário estático para aplicações | Infraestrutura (Docker) | — | Qualquer | Atual |
| Haskell, OCaml, F# | Funcionais | Estudo, nichos | — | — | Nicho |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para "atualizar tudo", ele atualizaria por partes, com testes, priorizando correções de segurança. [A/D]
- Se o PM perguntar "posso guardar os dados num arquivo compartilhado?", ele diria para usar um banco com servidor (ou SQLite só para um único processo) [A / C].
- Se for um sistema de chat ou conexões permanentes, ele consideraria Elixir. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** dependências como trabalho permanente; 3 camadas; interfaces; tipos.
- **Discordo em parte:** "Go é um passo para trás". Como linguagem é simples de propósito; essa simplicidade é vantagem para times grandes e para LLMs gerarem código previsível. [C]
- **Complemento:** ferramentas como Dependabot/Renovate automatizam atualizações pequenas e frequentes, que é o jeito seguro de fazer o que ele recomenda. [C]

## Correções
| No original | Correto |
|---|---|
| A Microsoft "adquire a Sybase" e constrói o SQL Server sobre ela | A Microsoft **licenciou** o código do Sybase SQL Server (parceria de 1988), não comprou a Sybase (que a SAP comprou em 2010) |
| Scala trazida ao mundo "em 2009" | Scala foi lançada em **2004**; ganhou popularidade por volta de 2009 |
| Church "conterrâneo de Alan Turing" | Contemporâneo (Church era americano, Turing britânico; Turing fez doutorado com Church) |
| "Scala 1 / Scala 2" incompatíveis | A incompatibilidade binária era entre versões menores (2.10, 2.11, 2.12...) |
| Lei de Moore: "poder computacional dobraria a cada 12 a 18 meses" | Número de transistores dobrando a cada ~2 anos |
| "James Raumbaugh" | James Rumbaugh |

## Termos explicados para o PM
- **Cliente-servidor / 3 camadas:** tela (cliente) → regras (servidor de aplicação) → dados (banco).
- **Stored procedure:** programa que roda dentro do banco de dados.
- **Interface:** contrato que diz quais funções existem, sem dizer como são feitas.
- **RPC:** chamar uma função que roda em outro computador.
- **Gerenciador de dependências:** ferramenta que baixa as bibliotecas certas nas versões certas.
- **Tipagem estática / dinâmica / inferida:** tipo declarado no código / descoberto ao rodar / deduzido pelo compilador.
- **Modelo de atores:** partes do programa que só conversam por mensagens, cada uma com seu estado.

## Ligações
- Parte 1 (#40): https://akitaonrails.com/2019/02/20/akitando-40-entendendo-back-end-para-iniciantes-em-programacao-parte-1-serie-comecando-aos-40/
- Ex Manga Downloadr - Parte 7 (Elixir, 2017): https://akitaonrails.com/2017/06/16/ex-manga-downloadr-parte-7-lidando-com-grandes-colecoes/
- A Economia do Desenvolvimento de Software (qual linguagem para quê, 2017): https://akitaonrails.com/2017/06/22/a-economia-do-desenvolvimento-de-software/
