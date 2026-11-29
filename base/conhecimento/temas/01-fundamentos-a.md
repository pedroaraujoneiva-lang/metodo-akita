# Tema 01 — Fundamentos (lote A)

Lote de 52 posts (2007–2019) do blog AkitaOnRails e do canal Akitando sobre fundamentos: ciência da computação, concorrência, memória, criptografia, Elixir/OTP, performance, carreira e história da computação. Cartões em `conhecimento/posts/`.

Marcação: [A] o Akita diz · [D] deduzido · [C] complemento do catalogador.

## 1. Mapa do tema

| Subtema | Posts (cartões) |
|---|---|
| Ciência da computação e estruturas de dados | Por que Testar? (2007) · Aguri (2008) · Codificar não é Programar (2014) · Ranking com Wilson (2016) · Elo/League of Legends (2016) · Bitcoin e Generais Bizantinos (2017) · Akitando #65 |
| Concorrência, paralelismo e I/O | Blaine Cook (2008) · Mundo Assíncrono/Concorrente (2013) · Threads em Ruby (2014) · Manga Downloadr Poolboy (2015) · Crystal/Ruby pool (2016) · Flow (2017) · Akitando #43, #44 |
| Elixir, Erlang e OTP | Phoenix 2M WebSockets (2015) · Observando Processos (2015) · ExMessenger/Nodes (2015) · Yocto Services (2015) · Por Que Elixir? (2015) · Ex Pusher Lite 1, 2, 3 (2015–2016) · Deploy Phoenix no DigitalOcean (2016) |
| Rails, back-end e infraestrutura | Heroku Followers (2014) · Chat do DHH no Rails 5 (2015) · Microservices com ETags (2016) · DNS e DDoS (2016) · Akitando #59 (história do Rails) |
| Memória e desempenho nativo | Fast Blank em Crystal (2016) · Akitando #45, #46 |
| Criptografia e segurança | Bitcoin (2017) · Akitando #66, #67, #68 · Marco Civil (2014, legal) |
| Linguagens e história | Akitando #15, #16 · Retrospectiva on Rails (2014) · Visão do Passado sobre a Internet (2013) · Akitando #9 |
| Carreira e aprendizado | Retrospectiva 1985-2007 · Codificar não é Programar · Akitando #37, #61, #65 · Meu Primeiro "Livro" · Resenha Casa do Código |
| Apple, cultura, pessoal | iPhone 2007 · Keynote 2007 (sem cartão) · iPod Revolution · Disney/Encarte · Tributo a Jobs |

## 2. Princípios recorrentes

1. **Entenda o que acontece por baixo.** Concorrência, memória, alocadores, syscalls e criptografia só se discutem com base na máquina e no SO; sem isso "a discussão vira fofoca". [A] Fontes: Akitando #43, #44, #45, #46, #67; Codificar não é Programar.
2. **Linguagem é ferramenta, não religião.** Toda linguagem deriva de outras; escolha por critério e troque quando a evidência mudar. [A] Fontes: Retrospectiva 1985-2007; Codificar não é Programar; Akitando #15, #16, #37.
3. **Tudo é troca.** Processos × threads, CPU × memória no GC, conveniência × eficiência, legibilidade × desempenho (Flow). [A] Fontes: Akitando #43, #46; Flow (2017); Por Que Elixir?.
4. **Controlar é mais difícil que disparar.** Concorrência sem limite derruba o outro lado; pools e filas são o conceito central. [A] Fontes: Poolboy (2015); Flow (2017); Akitando #44; Crystal/Ruby pool (2016).
5. **Meça antes e depois.** Performance não se codifica sem medição; compare algoritmos equivalentes. [A] Fontes: Heroku Followers; Threads em Ruby; Crystal/Ruby pool; Fast Blank; ETags. (Ele mesmo admite não ter medido no post do chat do DHH.)
6. **Não otimize escala antes da hora / "você não é o Netflix".** [A] Fontes: Blaine Cook; Mundo Assíncrono; Akitando #44.
7. **Use a matemática que já existe.** Wilson para votos, Elo para competições, vetores para busca, Bayes para classificação. [A] Fontes: Ranking (2016); Elo (2016); Codificar não é Programar.
8. **Não improvise segurança.** Use proteções do framework, algoritmos padronizados, hash de senha com custo, HMAC. [A] Fontes: Akitando #59, #67, #68; Ex Pusher Lite 1 (secure_compare).
9. **Trabalho pesado fora da requisição.** Jobs/filas/workers para relatórios, imagens, integrações. [A] Fontes: Mundo Assíncrono; Heroku Followers; Chat do DHH; Akitando #44.
10. **Fundamentos primeiro, patterns depois; aprender dói.** [A] Fontes: Akitando #65; Codificar não é Programar; Resenha Casa do Código.
11. **Desconfie de hype e de manchete.** Coisa velha com nome novo (SOA, microsserviços = RPC, event loop desde 2002). [A] Fontes: Retrospectiva 1985-2007; Yocto Services; Akitando #43, #66.

## 3. Heurísticas de decisão (Se o PM pedir X → o Akita tende a Y)

- **Site/produto web comum (CRUD, SaaS, conteúdo)** → Rails seguindo as convenções, com testes, PR, CI e deploy contínuo desde o primeiro dia. (Akitando #59; Por Que Elixir?)
- **Chat, notificações, tempo real** → num app pequeno, serviço pronto (Pusher) ou Action Cable [C]; em escala ou para vários apps, um serviço Phoenix ao lado do Rails. (Mundo Assíncrono; Por Que Elixir?; Ex Pusher Lite 1–3; Phoenix 2M)
- **"Trocar de linguagem porque está lento"** → separar performance de escalabilidade, achar o gargalo (I/O ou CPU), mover trabalho para jobs, medir; linguagem raramente é o problema. (Blaine Cook; Mundo Assíncrono; Crystal/Ruby pool)
- **"Arquitetura para milhões de usuários" num MVP** → recusar a premissa; fazer o simples e escalar quando houver tráfego. (Blaine Cook; Akitando #44)
- **Relatório/geração pesada travando o sistema** → job em background; se o banco sofre, réplica de leitura só para as queries pesadas, depois de medir. (Heroku Followers; Mundo Assíncrono)
- **Muitas chamadas a uma API/site externo** → concorrência limitada (pool ~ o que o outro lado aguenta), timeouts em cada camada, retry; nunca disparar tudo de uma vez. (Poolboy; Flow; Threads em Ruby)
- **Muitas chamadas HTTP em Ruby** → threads (o GIL não bloqueia I/O), com pool limitado [C]. (Threads em Ruby)
- **Cálculo pesado em Ruby/Python** → processos (fork) ou bibliotecas nativas; não threads. (Threads em Ruby; Akitando #16, #44)
- **"Reescrever em C/Rust/Crystal para ficar rápido"** → medir quantas chamadas e quantos dados cruzam a fronteira; função pequena chamada milhões de vezes perde para a cópia. (Fast Blank)
- **Busca no site** → motor com relevância (modelo vetorial), não `LIKE '%x%'`. (Codificar não é Programar)
- **Filtro de spam/conteúdo impróprio** → classificador treinado (Bayes ou melhor), não lista fixa de palavras. (Codificar não é Programar)
- **"Ordenar por mais curtidos/mais bem avaliados"** → limite inferior de Wilson, salvo em coluna indexada. (Ranking 2016)
- **Ranking de competidores/votação entre pares** → Elo (ou Glicko/TrueSkill). (Elo 2016)
- **Faixa de IP, autocompletar** → estrutura de prefixo (trie) ou recurso nativo do banco [C]. (Aguri)
- **Integração entre serviços lenta** → ETag + 304 + cache no consumidor; chave de cache versionada, não expiração manual. (ETags 2016)
- **Dois programas na mesma máquina conversando** → Unix socket ou fila; não HTTP. (Akitando #44)
- **Sistema que não pode cair quando uma parte falha** → processos supervisionados (Elixir/OTP), "deixe falhar" em vez de try/catch genérico. (Observando Processos; Por Que Elixir?; Yocto Services)
- **Ferramenta de linha de comando/infraestrutura** → Go ou Rust; cálculo científico → Julia/R/Fortran ou Python com núcleo nativo. (Por Que Elixir?; Akitando #16)
- **Servidor engordando com o tempo** → procurar no código dados carregados demais (arquivos inteiros, tabelas sem `LIMIT`), depois `MALLOC_ARENA_MAX=2`/jemalloc; tuning de GC por último. (Akitando #45, #46)
- **Guardar senha** → Argon2/scrypt/bcrypt com salt e custo; nunca texto aberto, nunca cifra reversível, nunca SHA puro. (Akitando #67, #68)
- **Link privado/assinado, webhooks** → HMAC com comparação em tempo constante. (Akitando #67; Ex Pusher Lite 1)
- **"Esconder" dado com Base64** → não; Base64 não é criptografia. (Akitando #68)
- **Medo de computação quântica** → criptografia atual não está quebrada; AES resiste; planejar pós-quântico para dados de longa vida [C]. (Akitando #66)
- **"Precisamos de blockchain"** → banco distribuído ineficiente; só se houver partes sem confiança mútua e sem dono central [C]. (Bitcoin 2017)
- **Callback de model para mandar e-mail/broadcast** → orquestração explícita num job. (Chat do DHH)
- **Introduzir design pattern (Repository etc.)** → qual problema concreto resolve? Patterns depois da prática. (Akitando #65)
- **"Qual tecnologia aprender/qual curso?"** → qualquer curso para o básico, depois prática diária, leitura de código alheio, Algoritmos e Estruturas de Dados obrigatório. (Akitando #65, #37; Codificar não é Programar)
- **Escolher por buzzword/palestra de big tech** → exigir fatos para o seu caso; "você não é o Netflix". (Retrospectiva 1985-2007; Akitando #44)
- **Deploy de Phoenix em cluster** → IaaS/plataforma que permita nodes se acharem, release compilada, TLS no balanceador, rede privada. (Deploy DigitalOcean)

## 4. Tecnologias (o que recomenda, o que evita, com datas)

| Tecnologia | Posição do Akita | Data | Observação 2026 [C] |
|---|---|---|---|
| Ruby on Rails | Recomenda como pacote mais completo | 2007–2019 | Segue válido (Rails 8) |
| Elixir/Phoenix/OTP | Recomenda para concorrência, tempo real, confiabilidade | 2015–2019 | Válido |
| Node.js / event loop | Útil para I/O, "rudimentar" em concorrência | 2013, 2019 | Opinião forte; Node maduro |
| Go | Bom para ferramentas e rede; decepção com ponteiros em channels | 2015, 2019 | Preempção desde 1.14 |
| Rust | Bom para bibliotecas nativas | 2015, 2016 | Caminho padrão para extensões Ruby |
| Crystal | Promissor para extensões Ruby | 2016 | Não vingou nesse papel |
| JRuby | Segundo passo para CPU em Ruby | 2013 | Nicho |
| Pusher / serviços gerenciados | Recomenda antes de montar infra | 2013–2019 | Ainda válido para começar |
| Sidekiq | Recomenda para jobs | 2013–2019 | Atual (Solid Queue no Rails 8) |
| Celluloid, EventMachine, Octopus, rcov, ZenTest | Usados/recomendados na época | 2007–2015 | Obsoletos |
| jemalloc / MALLOC_ARENA_MAX | Recomenda para Ruby | 2019 | Válido; jemalloc com manutenção reduzida (conferir) |
| AES, SHA-2/3, HMAC, Argon2/scrypt/bcrypt, ed25519 | Recomenda | 2019 | Válido |
| MD5, SHA-1, DES, ECB, Base64 como proteção | Evita | 2019 | Válido |
| Banco em contêiner Docker | Evita | 2016 | Controverso hoje |
| Apps "casca de navegador" | Evita quando memória importa | 2019 | Opinião |
| SOA/ESB, certificações PMP | Evita ("bullshit de vendedor") | 2007 | Opinião |

## 5. Evolução das opiniões

- **Concorrência e Elixir:** em dez/2013 (Mundo Assíncrono) diz que 90% dos devs não precisam de Node/Go/Elixir e que são "soluções procurando problema"; em out–dez/2015 mergulha em Elixir e o declara "a melhor escolha" para alta concorrência e confiabilidade (Yocto Services; Por Que Elixir?), sem abandonar Rails (combo Rails + Phoenix).
- **Tempo real:** 2013 manda terceirizar WebSockets (Pusher/PubNub); 2015 constrói um clone próprio em Phoenix (Ex Pusher Lite); 2019 (Akitando #59) volta a dizer que, para a maioria, Pusher basta.
- **Pool de processos:** 2015 Poolboy + GenServer; 2017 troca por Flow, ganha legibilidade e perde desempenho; ele não identifica a causa (provável configuração de `stages` [C]).
- **Crystal:** 2016 aposta nele como acelerador de gems Ruby; o próprio experimento mostra o limite (custo de cópia).
- **Escrita técnica:** de traduções e dicas de ferramenta (2007–2008) a séries de fundamentos longas (2019), com crescente ênfase em "entender por baixo".

## 6. Contradições e tensões

- **"Meça antes" × intuição:** no post do chat do DHH (2015) propõe mudança sem medir e admite isso; em quase todos os outros exige medição.
- **"Não invista em escala cedo" × entusiasmo por cluster:** defende simplicidade (Blaine Cook, Akitando #44), mas monta cluster geodistribuído para um clone de Pusher (2016) — como experimento, não recomendação geral [D].
- **Terceirizar × construir:** recomenda serviços prontos (2013, 2019) e constrói o próprio (2015–2016).
- **Rails "não faz tempo real" (2015) × Action Cable "bom para a maioria" (mesmo período).**
- **Callbacks de model "como a peste" (2015) × convenções do Rails (2019) que usam callbacks; ele defende seguir o Rails padrão.**
- **Tipagem dinâmica "mais flexível" (2015) × Elixir e Ruby adotando tipagem gradual depois [C].**

## 7. O que está datado (e o substituto)

| Ideia datada | Substituto em 2026 [C] |
|---|---|
| ZenTest/autotest, rcov | guard/watch, SimpleCov, CI (GitHub Actions) |
| Octopus para réplicas | Multi-db nativo do Rails 6+ |
| Celluloid, EventMachine, Faye | async (fibras), concurrent-ruby, Action Cable/AnyCable |
| `Supervisor.Spec`, exrm/distillery/edeliver, Brunch | Child specs, `mix release`, esbuild |
| Poolboy/Flow para I/O limitado | `Task.async_stream(max_concurrency:)` |
| Heroku com dyno grátis | Planos pagos, Kamal, Render, Fly.io |
| Forçar TTL mínimo de DNS | `serve-expired` (RFC 8767) |
| Go cooperativo, Java sem green threads, Python com GIL | Go preemptivo (1.14), virtual threads (Java 21), Python 3.13 sem GIL (experimental) |
| Rust usa jemalloc | Alocador do sistema desde Rust 1.32 |
| Isogenias como pós-quântico | ML-KEM/ML-DSA (NIST 2024) |
| CFS no Linux | EEVDF (kernel 6.6) |
| Marco Civil como regra de dados pessoais | LGPD (2018) + decisões do STF (2025) |

## 8. Índice

| n | Data | Título | URL | Profundidade | Situação 2026 |
|---|---|---|---|---|---|
| 17 | 2007-01-09 | Off-topic: MacWorld 2007 - Steve Jobs anuncia o esperado iPhone! | https://akitaonrails.com/2007/01/09/off-topic-macworld-2007-steve-jobs-anuncia-o-esperado-iphone/ | curto | Histórico |
| 18 | 2007-01-09 | Off-topic: MacWorld 2007 - Keynote do Steve Jobs | https://akitaonrails.com/2007/01/09/off-topic-macworld-2007-keynote-do-steve-jobs/ | sem cartão (rumores pré-evento) | Histórico |
| 39 | 2007-08-12 | AkitaOnRails, Retrospectiva 1985-2007 | https://akitaonrails.com/2007/08/12/akitaonrails-retrospectiva-1984-2007/ | completo | Pessoal |
| 42 | 2007-08-25 | Por que Testar? | https://akitaonrails.com/2007/08/25/por-que-testar/ | completo | Atemporal (ferramentas obsoletas) |
| 66 | 2008-02-21 | Aguri: A Estrutura de Dados mais Legal que Você Nunca Ouviu Falar | https://akitaonrails.com/2008/02/21/aguri-a-estrutura-de-dados-mais-legal-que-voc-nunca-ouviu-falar/ | completo | Atemporal |
| 93 | 2008-06-17 | Conversando com Blaine Cook (Twitter) | https://akitaonrails.com/2008/06/17/conversando-com-blaine-cook-twitter/ | completo | Atemporal |
| 219 | 2011-01-30 | [Documentário] The iPod Revolution | https://akitaonrails.com/2011/01/30/documentario-the-ipod-revolution/ | curto | Histórico |
| 239 | 2011-09-25 | [Off-Topic] Disney, História do Computador e o Encarte Perdido | https://akitaonrails.com/2011/09/25/off-topic-disney-historia-do-computador-e-o-encarte-perdido/ | curto | Pessoal |
| 240 | 2011-10-06 | [Off-Topic] Tributo a Steve Jobs | https://akitaonrails.com/2011/10/06/off-topic-tributo-a-steve-jobs/ | curto | Pessoal |
| 292 | 2013-05-26 | [Off-Topic] Visão do Passado sobre a Internet (duplicata) | https://akitaonrails.com/2013/05/26/off-topic-visao-do-passado-sobre-a-internet/ | curto (duplicata do 293) | Histórico |
| 293 | 2013-05-26 | [Off-Topic] Visão do Passado sobre a Internet | https://akitaonrails.com/2013/05/26/off-topic-visao-do-passado-sobre-a-internet--2/ | curto | Histórico |
| 333 | 2013-12-23 | Soluções para um Mundo Assíncrono/Concorrente | https://akitaonrails.com/2013/12/23/solucoes-para-um-mundo-assincrono-concorrente/ | completo | Datado |
| 341 | 2014-03-30 | [Off-Topic] Comentando o Marco Civil Aprovado | https://akitaonrails.com/2014/03/30/off-topic-comentando-o-marco-civil-aprovado/ | completo | Datado |
| 343 | 2014-05-02 | [Off-Topic] Carreira em Programação - Codificar não é Programar | https://akitaonrails.com/2014/05/02/off-topic-carreira-em-programacao-codificar-nao-e-programar/ | completo | Atemporal |
| 350 | 2014-07-15 | [Small Bites] Tirando Proveito de Threads em Ruby | https://akitaonrails.com/2014/07/15/small-bites-tirando-proveito-de-threads-em-ruby/ | completo | Atual (código datado) |
| 351 | 2014-07-22 | [Off-Topic] Meu Primeiro "Livro" | https://akitaonrails.com/2014/07/22/off-topic-meu-primeiro-livro/ | curto | Pessoal |
| 359 | 2014-08-26 | Retrospectiva on Rails - 10 Anos e Muito Mais! | https://akitaonrails.com/2014/08/26/retrospectiva-on-rails-10-anos-e-muito-mais/ | curto | Histórico |
| 367 | 2014-11-10 | [Heroku Tips] Usando Followers do Heroku Postgresql | https://akitaonrails.com/2014/11/10/heroku-tips-usando-followers-do-heroku-postgresql/ | completo | Datado |
| 386 | 2015-06-27 | [Casa do Código] Livro: Introdução à Computação | https://akitaonrails.com/2015/06/27/casa-do-codigo-livro-introducao-a-computacao-da-logica-aos-jogos-com-ruby/ | curto | Atemporal |
| 395 | 2015-10-29 | Phoenix Experiment: Holding 2 Million Websocket clients! | https://akitaonrails.com/2015/10/29/phoenix-experiment-holding-2-million-websocket-clients/ | curto | Histórico |
| 399 | 2015-11-19 | Ex Manga Downloadr - Parte 2: Poolboy ao resgate! | https://akitaonrails.com/2015/11/19/ex-manga-downloadr-parte-2-poolboy-ao-resgate/ | completo | Datado |
| 401 | 2015-11-22 | Observando Processos em Elixir - The Little Elixir & OTP Guidebook | https://akitaonrails.com/2015/11/22/observando-processos-em-elixir-the-little-elixir-otp-guidebook/ | completo | Atual (sintaxe datada) |
| 402 | 2015-11-25 | Exercício ExMessenger: Entendendo Nodes em Elixir | https://akitaonrails.com/2015/11/25/exercicio-exmessenger-entendendo-nodes-em-elixir/ | completo | Atual (código datado) |
| 403 | 2015-11-25 | "Yocto Services"! E o Meu Primeiro Mês com Elixir! | https://akitaonrails.com/2015/11/25/yocto-services-e-meu-primeiro-mes-com-elixir/ | completo | Atual |
| 405 | 2015-12-01 | O Obrigatório "Por Que Elixir?" - Visão Pessoal | https://akitaonrails.com/2015/12/01/o-obrigatorio-por-que-elixir-visao-pessoal/ | completo | Datado em parte |
| 410 | 2015-12-09 | Ex Pusher Lite - Parte 1: Phoenix Channels e aplicações Rails | https://akitaonrails.com/2015/12/09/ex-pusher-lite-parte-1-phoenix-channels-e-aplicacoes-rails/ | completo | Datado |
| 412 | 2015-12-14 | Ex Pusher Lite - Parte 2 - O Primeiro Core Funcional! | https://akitaonrails.com/2015/12/14/ex-pusher-lite-parte-2-o-primeiro-core-funcional/ | completo | Datado |
| 413 | 2015-12-28 | Consertando o Demo de Chat do DHH no Rails 5 | https://akitaonrails.com/2015/12/28/consertando-o-demo-de-chat-do-dhh-no-rails-5/ | completo | Datado |
| 416 | 2016-03-23 | Melhorando a Performance de Integração entre Microservices com Memcache e ETAGs | https://akitaonrails.com/2016/03/23/melhorando-performance-integracao-microservices-memcache-etags/ | completo | Atual (peças datadas) |
| 425 | 2016-06-07 | [Manga-Downloadr] Melhorando o Crystal/Ruby de rajadas para fluxo de pool | https://akitaonrails.com/2016/06/07/manga-downloadr-melhorando-o-crystal-ruby-de-rajadas-para-fluxo-de-pool/ | completo | Atemporal (números históricos) |
| 426 | 2016-07-06 | Tentando igualar o Fast Blank em C usando Crystal | https://akitaonrails.com/2016/07/06/tentando-igualar-fast-blank-em-c-usando-crystal/ | completo | Datado (lição atemporal) |
| 441 | 2016-10-31 | Implementação em Ruby on Rails de um sistema de Ranking/Popularidade | https://akitaonrails.com/2016/10/31/implementacao-ruby-on-rails-sistema-ranking-popularidade-correto/ | completo | Atemporal |
| 442 | 2016-10-31 | [Discussão] Como proteger nosso trabalho de provedores de DNS sofrendo ataques DDoS? | https://akitaonrails.com/2016/10/31/discussao-como-proteger-nosso-trabalho-de-provedores-de-dns-sofrendo-ataques-ddos/ | completo | Datado |
| 443 | 2016-11-01 | Partidas, Rankings, A Rede Social, League of Legends e Ruby? | https://akitaonrails.com/2016/11/01/partidas-rankings-rede-social-league-of-legends-ruby/ | completo | Atemporal |
| 447 | 2016-12-23 | Aplicativo Elixir Phoenix em Deploy num Setup com Balanceamento de Carga no DigitalOcean | https://akitaonrails.com/2016/12/23/aplicativo-elixir-phoenix-deploy-balanceamento-carga-digitalocean/ | completo | Datado |
| 448 | 2016-12-30 | Ex Pusher Lite - Parte 3 - Uma Solução Completa | https://akitaonrails.com/2016/12/30/ex-pusher-lite-parte-3-uma-solucao-completa/ | curto | Histórico |
| 460 | 2017-06-13 | Ex Manga Downloadr - Parte 6: A Ascensão do FLOW | https://akitaonrails.com/2017/06/13/ex-manga-downloadr-parte-6-a-ascensao-do-flow/ | completo | Datado |
| 475 | 2017-11-01 | Como o Bitcoin Força Consenso entre os Generais Bizantinos? | https://akitaonrails.com/2017/11/01/como-o-bitcoin-forca-consenso-entre-os-generais-bizantinos/ | completo | Atemporal (erro na conclusão) |
| 493 | 2018-09-11 | [Akitando] #9 - 7 Recomendações de Shows para pessoas de Tech | https://akitaonrails.com/2018/09/11/akitando-9-7-recomendacoes-de-shows-para-pessoas-de-tech/ | curto | Atemporal |
| 499 | 2018-10-02 | [Akitando] #15 - Sua Linguagem NÃO É Especial! (Parte 1) | https://akitaonrails.com/2018/10/02/akitando-15-sua-linguagem-nao-e-especial-parte-1/ | completo | Atemporal |
| 500 | 2018-10-04 | [Akitando] #16 - Sua Linguagem NÃO É Especial! (Parte 2) | https://akitaonrails.com/2018/10/04/akitando-16-sua-linguagem-nao-e-especial-parte-2/ | completo | Atemporal |
| 522 | 2019-01-30 | [Akitando] #37 - A Dimensão do TEMPO para Iniciantes em Programação | https://akitaonrails.com/2019/01/30/akitando-37-a-dimensao-do-tempo-para-iniciantes-em-programacao-serie-comecando-aos-40/ | completo | Atemporal |
| 528 | 2019-03-13 | [Akitando] #43 - Concorrência e Paralelismo (Parte 1) | https://akitaonrails.com/2019/03/13/akitando-43-concorrencia-e-paralelismo-parte-1-entendendo-back-end-para-iniciantes-parte-3/ | completo | Atemporal |
| 530 | 2019-03-20 | [Akitando] #44 - Concorrência e Paralelismo (Parte 2) | https://akitaonrails.com/2019/03/20/akitando-44-concorrencia-e-paralelismo-parte-2-entendendo-back-end-para-iniciantes-parte-4/ | completo | Atual em parte |
| 531 | 2019-03-27 | [Akitando] #45 - Gerenciamento de Memória (Parte 1) | https://akitaonrails.com/2019/03/27/akitando-45-gerenciamento-de-memoria-parte-1-entendendo-back-end-para-iniciantes-parte-5/ | completo | Atemporal |
| 532 | 2019-04-03 | [Akitando] #46 - Gerenciamento de Memória (Parte 2) | https://akitaonrails.com/2019/04/03/akitando-46-gerenciamento-de-memoria-parte-2-entendendo-back-end-para-iniciantes-parte-6/ | completo | Atemporal |
| 545 | 2019-08-21 | [Akitando] #59 - A História de Ruby on Rails | https://akitaonrails.com/2019/08/21/akitando-59-a-historia-de-ruby-on-rails-por-que-deu-certo/ | completo | Atemporal |
| 547 | 2019-09-12 | [Akitando] #61 - Meus Primeiros 5 Anos (1990-1995) | https://akitaonrails.com/2019/09/12/akitando-61-meus-primeiros-5-anos-1990-1995/ | curto | Pessoal |
| 551 | 2019-10-23 | [Akitando] #65 - A Dor de Aprender (Que Cursos/Livros?) | https://akitaonrails.com/2019/10/23/akitando-65-a-dor-de-aprender-que-cursos-livros/ | completo | Atemporal |
| 553 | 2019-11-06 | [Akitando] #66 - Entendendo Supremacia Quântica | https://akitaonrails.com/2019/11/06/akitando-66-entendendo-supremacia-quantica/ | completo | Datado |
| 554 | 2019-11-21 | [Akitando] #67 - Conceitos Básicos de CRIPTOGRAFIA (Parte 1) | https://akitaonrails.com/2019/11/21/akitando-67-entendendo-conceitos-basicos-de-criptografia-parte-1-2/ | completo | Atemporal |
| 555 | 2019-11-26 | [Akitando] #68 - Conceitos Básicos de CRIPTOGRAFIA (Parte 2) | https://akitaonrails.com/2019/11/26/akitando-68-entendendo-conceitos-basicos-de-criptografia-parte-2-2/ | completo | Atemporal |
