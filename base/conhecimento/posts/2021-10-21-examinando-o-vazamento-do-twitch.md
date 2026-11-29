# Examinando o Vazamento do Twitch

- **Fonte:** https://akitaonrails.com/2021/10/21/examinando-o-vazamento-do-twitch/ · vídeo https://www.youtube.com/watch?v=IBWdTuc6vDg
- **Data:** 21/10/2021 · **Tipo:** análise (transcrição Akitando)
- **Situação em 2026:** Atemporal nas lições de arquitetura e de manejo de dados (como startups evoluem, vendorização, microsserviços, Kubernetes só para gigantes); o caso em si é Histórico.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O código de uma grande startup não tem mágica: começa num framework produtivo (Rails), adiciona filas, cache e NoSQL, depois microsserviços em Go para os pontos críticos, muitos wrappers de API e Terraform na nuvem; e para analisar um volume enorme de arquivos, scripte e indexe num banco (SQLite) em vez de abrir no editor.

## Quando a LLM deve consultar este cartão
- Planejar a evolução de arquitetura de um produto que cresce.
- Decidir sobre microsserviços, Kubernetes, várias linguagens.
- Gerenciar dependências (não vendorizar).
- Analisar grandes conjuntos de arquivos/dados.
- Questões éticas/legais sobre código vazado.

## Regras práticas
1. Não use código vazado: é propriedade intelectual alheia; possuir pode ser zona cinzenta, usar está fora de cogitação; exibir trechos em live é antiético. A lei brasileira (9.609/1998) só permite citação parcial didática com identificação. [A]
2. Para examinar milhares de arquivos: script (`find`, Ruby/Python) → índice em SQLite (caminho, extensão, tamanho) → consultas SQL. [A]
3. Não vendorize bibliotecas de terceiros copiando o código para dentro do projeto: você esquece de atualizar e carrega falhas de segurança conhecidas (ex.: OpenSSL antigo). Declare dependências e versões no gerenciador (package.json, Gemfile, pyproject). [A]
4. Nunca crie criptografia caseira; use bibliotecas reconhecidas e mantenha-as atualizadas. [A]
5. Evolução típica: framework produtivo (Rails/Django/Laravel/Node) → jobs em background (Sidekiq) e cache/NoSQL (Redis, DynamoDB) para consultas caras → microsserviços (Go/Elixir) só onde latência/conexões longas exigem. [A]
6. Fila de jobs no mesmo Postgres principal não é recomendada; se usar, use instância separada. [A, ver crítica]
7. Microsserviços aparecem por dois motivos: endpoint com requisitos extremos ou divisão de equipes (Lei de Conway). Quanto menos, melhor; um monólito bem cuidado (Shopify) dura muito. [A]
8. Protocolos binários (Protobuf) só quando cada milissegundo conta entre serviços internos; para APIs públicas, JSON. [A]
9. Todo projeto deve ter README e, se possível, Dockerfile para subir localmente. [A]
10. Kubernetes é para escala de gigantes; projetos pequenos e médios devem ficar num PaaS. [A]
11. Tenha um guia interno de boas práticas de código. [A]
12. Startups maduras usam várias linguagens, a certa para cada coisa; frontend antigo vira uma mistura de jQuery, Ember, React. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Não há segredo nem mágica no código do Twitch | Peças conhecidas da AWS e open source | 2021 | Sim |
| O Twitch tem mais microsserviços do que ele gostaria (talvez Lei de Conway) | Contagem de projetos | 2021 | Opinião |
| Não gosta de Kubernetes fora de gigantes | Complexidade | 2021 | Coerente com #49; ainda vale para pequenos [C] |
| Código visto não era sujo além do normal, com testes em parte | Amostragem | 2021 | — |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| SQLite + scripts | Indexar e consultar arquivos | Análises ad hoc | — | Qualquer | Atual |
| Rails, Go, Python, C#, JS (Ember) | Linguagens do Twitch | Cada uma no seu papel | — | — | Atuais |
| Sidekiq / Resque | Jobs em background | Tirar trabalho da requisição | — | Ruby | Sidekiq atual; Rails 8 tem Solid Queue no banco [C] |
| Redis, DynamoDB, Postgres, S3, Redshift, SQS, SNS, Route53, CloudWatch | Serviços AWS | — | — | AWS | Atuais |
| Protobuf | Serialização binária | Tráfego interno intenso | APIs públicas simples | — | Atual (gRPC) |
| Terraform | Infra como código | Nuvem | — | — | Atual (fork OpenTofu após mudança de licença em 2023) [C] |
| Kubernetes | Orquestração | Grande escala | Pequenos/médios | — | Atual |
| jemalloc / tcmalloc | Alocador de memória | Ruby/Python sob carga | — | Linux | Atuais |

## Receitas e comandos
```sql
select count(*), sum(size) from files where extname = '.go';
```
[A] — depois de indexar `find` num SQLite com caminho, extensão e tamanho.

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "quando criamos microsserviços?", ele diria: só quando um ponto exige desempenho extremo ou o time cresceu a ponto de precisar dividir. [A]
- Se a LLM propuser copiar uma biblioteca para dentro do projeto, ele mandaria declará-la no gerenciador de dependências. [A]
- Se for preciso auditar muitos arquivos, ele escreveria um script e um índice em vez de olhar à mão. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** ética com código vazado; não vendorizar; poucos microsserviços; Kubernetes só quando necessário.
- **Concordo em parte:** "fila no Postgres não é recomendada" — em 2026 filas no banco (Solid Queue, GoodJob, pgmq) são práticas comuns e simples para apps pequenos e médios; o alerta vale para bancos muito carregados. [C]
- **Nota:** Go "vendor/" com módulos é exceção controlada pela ferramenta, diferente de copiar código à mão. [C]

## Correções
| No original | Correto |
|---|---|
| "jcmalloc do Facebook" | **jemalloc** (criado para o FreeBSD, mantido por anos pelo Facebook) |
| "url3lib" | urllib3 |

## Termos explicados para o PM
- **Vendorizar:** copiar o código de uma biblioteca de terceiros para dentro do seu projeto.
- **Gerenciador de dependências:** ferramenta que baixa e atualiza bibliotecas nas versões declaradas.
- **Microsserviço / monólito:** muitos programas pequenos / um programa organizado em partes.
- **Wrapper de API:** código pequeno que chama um serviço externo e trata a resposta.
- **Terraform / infra como código:** descrever servidores e serviços em arquivos versionados.

## Ligações
- Akitando #49 - Devo usar NOSQL? (2019): https://akitaonrails.com/2019/04/24/akitando-49-devo-usar-nosql-endgame-para-iniciantes-em-programacao-serie-comecando-aos-40/
- A Economia do Desenvolvimento de Software (2017): https://akitaonrails.com/2017/06/22/a-economia-do-desenvolvimento-de-software/
- Akitando #41 - gerenciamento de dependências (2019): https://akitaonrails.com/2019/02/27/akitando-41-entendendo-back-end-para-iniciantes-em-programacao-parte-2-serie-comecando-aos-40/
- Akitando #88 - Selo de Segurança é Marketing (2020): https://akitaonrails.com/2020/12/08/akitando-88-rant-selo-de-seguranca-e-marketing-entendendo-o-fator-humano/
