# O Novo Garoto da Pesada para Servidores Ruby: Raptor!

- **Fonte:** https://akitaonrails.com/2014/10/19/the-new-kid-on-the-block-for-ruby-servers-raptor/
- **Data:** 19/10/2014 (atualizado 25/11/2014) · **Tipo:** benchmark (beta)
- **Situação em 2026:** Histórico · "Raptor" era o codinome do Phusion Passenger 5; Passenger existe, mas Puma é o padrão do Rails. A lição sobre benchmarks sintéticos e cache embutido continua útil.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Benchmarks sintéticos de servidor de aplicação podem mostrar ganhos enormes (aqui, por cache de resposta embutido), mas sob carga realista a diferença some; desconfie de números "hello world".

## Quando a LLM deve consultar este cartão
- Escolher servidor de aplicação Ruby.
- Interpretar benchmarks de desempenho divulgados por fornecedores.

## Regras práticas
1. Benchmarks sintéticos (hello world) não representam aplicações reais; teste com cenário próximo do seu. [A]
2. Ganhos absurdos (ex.: 300 → 79.000 req/s) costumam indicar cache; aumente a carga real para ver o comportamento sem ele. [A]
3. Proteja a aplicação de clientes lentos com um proxy/buffer na frente (Nginx) ou servidor que já faça isso. [A]
4. Rode aplicações diferentes sob usuários de sistema diferentes no mesmo servidor. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Parece um vencedor" | Benchmarks do beta | 2014 | Não se confirmou como dominante; Puma prevaleceu [C] |
| No pior caso, desempenho similar; no melhor, ~4x | Testes com mais carga | 2014 | Ganhos dependiam do cache [D] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Phusion Passenger (Raptor) | Servidor de app + integração Nginx | Multi-app no mesmo servidor | — | Linux | Atual, nicho |
| Puma | Servidor de app | Padrão Rails | — | Linux | Atual |
| Unicorn, Thin, Torquebox | Servidores antigos | — | Projetos novos | — | Obsoletos/legado |
| Nginx | Proxy reverso | Na frente do app | — | Linux | Atual |
| Vagrant | Ambiente de teste | — | Hoje contêineres [C] | — | Datado |

## Como o Akita decidiria (heurísticas)
- Se o PM vir um benchmark impressionante, ele mandaria reproduzir com a aplicação real antes de trocar de ferramenta. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo em parte:** o post pegou carona na campanha de lançamento (com "Thunderclap"); os números eram do beta e de cenários favoráveis. Trate como registro histórico. [C]

## Termos explicados para o PM
- **Servidor de aplicação:** programa que executa o código Ruby e responde às requisições.
- **req/s:** requisições por segundo.
- **Cliente lento:** conexão ruim que prende o servidor esperando.

## Ligações
- Dynamic Site as fast as a Static Generated One with Raptor — https://akitaonrails.com/2015/05/20/dynamic-site-as-fast-as-a-static-generated-one-with-raptor/
- MOD_RAILS LANÇADO!! — https://akitaonrails.com/2008/04/11/mod_rails-lan-ado/
