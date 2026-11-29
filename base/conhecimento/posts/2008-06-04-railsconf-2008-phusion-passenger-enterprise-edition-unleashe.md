# RailsConf 2008 - Phusion Passenger Enterprise Edition Unleashed!

- **Fonte:** https://akitaonrails.com/2008/06/04/railsconf-2008-phusion-passenger-enterprise-edition-unleashed/
- **Data:** 04/06/2008 · **Tipo:** post (cobertura de evento com análise técnica)
- **Situação em 2026:** Histórico · Passenger ainda existe, mas Ruby Enterprise Edition morreu e o deploy Rails hoje é Puma + contêiner/Kamal; as ideias de copy-on-write e preload continuam valendo.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
A Phusion resolveu, em vez de reclamar, o deploy de Rails: Passenger com pré-carregamento do framework e copy-on-write sobe processos uma ordem de grandeza mais rápido e gasta cerca de 1/3 menos memória que um mongrel_cluster.

## Quando a LLM deve consultar este cartão
- Entender por que servidores Ruby/Python fazem "preload" e "fork" de processos.
- Reduzir uso de memória de uma aplicação web com vários processos.
- Decidir quando lançar uma versão alpha/beta pública de um produto.
- Contexto histórico do deploy Rails (mongrel, Passenger, Rack).

## Regras práticas
1. Quando rodar vários processos da mesma aplicação, carregue o código uma vez e faça fork dos demais: com copy-on-write, os filhos compartilham a memória até alterarem algo. [A]
2. Em hospedagem compartilhada, derrube processos ociosos para economizar memória, mas garanta que subir um novo seja rápido (preload/cache do que é igual entre instâncias). [A]
3. Não lance alpha pública cedo demais se você já sabe dos bugs: vai gastar o tempo gerenciando relatos repetidos em vez de corrigir. Teste antes com poucos parceiros reais (eles usaram Soocial, iLike, Dreamhost). [A]
4. Antes de criticar uma ferramenta ("só um conector burro"), leia a documentação de arquitetura; muita gente opina sem saber como a coisa é feita. [A]
5. "Rails não escala" é uma não-afirmação: escala depende da arquitetura, não só do framework. [A, piada da Phusion que ele endossa]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Passenger era a melhor opção de deploy Rails | Menos memória, mais rápido que Nginx+Thin nos slides, reinicia processos sozinho | 2008 | Não como recomendação; hoje Puma é o padrão e Rails 8 traz Kamal/Thruster [C] |
| Lançar alpha cedo seria "burrice" | Tempo vai para gerenciar pessoas, não código | 2008 | Em parte: depende de ter beta fechado com usuários reais [C] |
| Admira quem resolve em vez de reclamar | Phusion programou a solução para GC, Apache e mod_ruby | 2008 | Sim, é valor recorrente |
| Licença "Enterprise" é piada com quem só confia no que paga | A chave era o MD5 de uma frase | 2008 | Histórico |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Phusion Passenger (mod_rails) | Servidor de aplicação Rails em Apache/Nginx | Quem já usa Apache/Nginx e quer simplicidade | Projetos novos em contêiner, onde Puma é o padrão [C] | Linux, macOS | Ainda mantido [C, conferir versão] |
| Ruby Enterprise Edition | Ruby com GC alterado para copy-on-write | — | Sempre | Linux | Obsoleto; o Ruby 2.0+ incorporou GC amigável a CoW [C] |
| mongrel_cluster | Vários processos Mongrel | — | Sempre | — | Obsoleto |
| Rack / WSGI | Interfaces padrão entre servidor e app Ruby / Python | Sempre | — | Qualquer | Atual (Rack 3, WSGI/ASGI) [C] |
| Nginx + Thin | Alternativa da época | — | — | Linux | Thin praticamente abandonado [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar por que a aplicação gasta tanta memória com vários workers, ele olharia preload e copy-on-write antes de comprar servidor maior. [D]
- Se o PM quiser abrir beta para todos no primeiro dia, ele sugeriria começar com poucos parceiros reais e só abrir quando os bugs conhecidos estiverem resolvidos. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** preload + fork + copy-on-write continua sendo como Puma (modo cluster), Unicorn e Gunicorn economizam memória.
- **Concordo em parte:** o benchmark é de slide do fornecedor; o próprio Akita, em outros textos, pede para medir no seu cenário. [C]
- **Discordo / alternativa:** o comentário de que "mulheres bonitas nunca serão programadoras" é preconceito de época e não tem lugar em decisões técnicas; ignore. [C]

## Termos explicados para o PM
- **Copy-on-write (CoW):** processos filhos usam a mesma memória do pai até precisarem mudar algo; só aí ganham cópia própria. Como várias pessoas lendo o mesmo livro da biblioteca até alguém querer anotar.
- **Spawn / fork:** criar um novo processo a partir de outro já carregado.
- **Rack:** padrão de "tomada" entre servidores web e aplicações Ruby.

## Ligações
- RailsConf 2008 - Video Interview with Phusion: https://akitaonrails.com/2008/06/24/railsconf-2008-video-interview-with-phusion/
- Rubyconf Brasil 2013: Conheça Hongli Lai: https://akitaonrails.com/2013/08/14/rubyconf-brasil-2013-conheca-hongli-lai/
