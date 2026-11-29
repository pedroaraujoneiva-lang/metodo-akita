# David Hansson e Opinionated Software

- **Fonte:** https://akitaonrails.com/2006/12/05/david-hansson-e-opinionated-software/
- **Data:** 05/12/2006 · **Tipo:** tradução comentada (texto de DHH) com três notas do Akita
- **Situação em 2026:** Atual · a regra "lógica de negócio no código, banco de aplicação burro" e as exceções que o Akita aponta continuam o padrão em apps web.
- **Marcação:** [A] o Akita diz (nas notas) ou endossa · [D] deduzido · [C] complemento seu

## Em uma frase
Em banco de dados de aplicação, mantenha a lógica de negócio numa única camada (o modelo de domínio no código), não em stored procedures; a exceção é processamento maciço de dados e bancos compartilhados por vários sistemas.

## Quando a LLM deve consultar este cartão
- Decidir onde colocar regra de negócio: código da aplicação ou banco (stored procedures, triggers).
- Projeto que vai processar gigabytes ou bilhões de linhas.
- Vários sistemas acessando o mesmo banco.
- Usar um ORM (Active Record, Prisma, Django ORM) com banco legado.

## Regras práticas
1. Em app web com banco próprio ("banco de aplicação"), coloque as regras de negócio no modelo de domínio do código, não em stored procedures. [A, via DHH] Assim a lógica fica em um lugar só, testável e versionada. [D]
2. Para processamento maciço (transformações, cargas de gigabytes, bilhões de linhas), não traga os dados para o servidor de aplicação: processe dentro do banco (stored procedures, programas residentes). [A]
3. Quando um banco passa a ser usado por mais de uma aplicação, ele vira "banco de integração"; aí exponha uma camada de serviço (API/web service) em vez de cada app acessar as tabelas direto. [A]
4. Seguir as convenções do ORM dá zero trabalho; fugir delas (muitas procedures, nomes fora do padrão) é possível, só mais trabalhoso. [A]
5. Mesmo assim, "vá com o que resolve seu problema": a opinião do framework é guia, não prisão. [A, via DHH]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Stored procedures fora de apps web comuns | Uma só camada de "esperteza" | 2006 | Sim, como padrão |
| Processamento maciço vai para o banco | Não faz sentido trafegar dados enormes | 2006 | Sim; hoje também data warehouses e ETL dedicados [C] |
| Banco compartilhado exige camada de serviço | Domínio compartilhado entre N apps | 2006, Rails 1.2 e ActiveResource | Sim; ActiveResource caiu em desuso [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Active Record | ORM do Rails | Apps Rails seguindo convenções | Banco legado cheio de procedures | Ruby | Atual |
| MySQL/PostgreSQL/Oracle | Bancos relacionais | — | — | Qualquer | Atual |
| Stored procedures | Lógica dentro do banco | Processamento maciço | Regra de negócio de app web | Banco | Atual, uso pontual |
| ActiveResource / REST | Compartilhar domínio entre apps | — | — | Rails 1.2 | Datado (hoje APIs JSON) [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "um relatório que cruza milhões de linhas", ele faria o cálculo no banco (SQL bem feito), não carregaria tudo no Rails. [A/D]
- Se o PM pedir que outro sistema leia os dados do app, ele exporia uma API, não abriria o banco. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a regra geral e as duas exceções.
- **Concordo em parte:** "constraints são vilãs" (fala do DHH) — hoje é consenso usar constraints básicas (NOT NULL, unique, foreign keys) como rede de segurança; o próprio Rails as gera nas migrations. [C]

## Termos explicados para o PM
- **ORM:** tradutor entre objetos do código e tabelas do banco.
- **Stored procedure:** programa que mora dentro do banco de dados.
- **Banco de aplicação vs de integração:** um banco que só um sistema usa vs um banco que vários sistemas compartilham.
- **Opinionated software:** ferramenta que já vem com escolhas feitas por você.

## Ligações
- Minha Coluna na RubyOnBr: Rails, Sucesso pela Arrogância? — https://akitaonrails.com/2006/12/06/minha-coluna-na-rubyonbr-rails-sucesso-pela-arrogância/
