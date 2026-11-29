# Tema 04 — Linguagens (parte A): Ruby, Rails, Elixir, Crystal, JRuby, Swift, Rust, Go, JavaScript e afins

> 99 posts de 2006 a 2026. Os números entre colchetes (ex.: [421]) são o `n` do post no lote e levam ao cartão. Marcação: [A] o Akita diz · [D] deduzido · [C] complemento, não é do Akita. Situação reavaliada em novembro de 2026.

## 1. Mapa do tema

| Bloco | Período | O que tem | Posts-chave |
|---|---|---|---|
| Filosofia de Ruby | 2006–2012 | Entrevistas com Matz, beleza do código, tipagem dinâmica × linguagem dinâmica, symbols, blocks, metaprogramação, self | [6] [7] [12] [14] [49] [50] [64] [67] [184] [185] [255] [268] |
| Entrevistas da comunidade Rails | 2007–2008 | Dr. Nic, Chad Fowler, David Black, Ola Bini (JRuby), Jamis Buck, Avi Bryant (Smalltalk/Seaside), Evan Phoenix (Rubinius), Phusion, Luis Lavena (Ruby no Windows), John Lam (IronRuby) | [26]–[38] [48] [52] [57] [58] [63] [72] [79] [95] |
| Rails na prática | 2011–2018 | Páginas estáticas, Asset Pipeline, I18n, ActiveAdmin, logs, Rails Composer, checklist de produção, upload direto para S3, ActiveStorage, deploy em Heroku e Kubernetes | [246] [256] [257] [260] [261] [287] [298] [338] [369] [372] [415] [465] [466] [471] [480] |
| Ambiente e SO | 2008–2015 | Ruby no Windows, Ubuntu, IIS + JRuby, PaaS (Heroku, Jelastic) | [95] [251] [264] [321] [376] [377] [379] |
| Mercado e comunidade | 2008–2018 | TIOBE, "marketeiros", Rails venceu, reputação da comunidade, o que estudar, licenças open source | [75] [161] [325] [421] [434] [491] [514] |
| Outras linguagens | 2014–2026 | Swift, Web Components, Elixir/Phoenix, Clojure, programação funcional, Crystal, JRuby + NLG, LLVM/Rust/Crystal, Bun Zig → Rust | [345] [346] [347] [384] [394] [398] [400] [411] [414] [422] [424] [440] [527] [772] |
| História do front-end | 2019 | Do CGI ao SPA, jQuery, frameworks JS | [524] |

## 2. Princípios recorrentes

1. **Escolha a ferramenta pelo problema, não pela moda.** Rails para web CRUD; Elixir para concorrência; Go para infraestrutura; Rust para baixo nível. "Não existe bala de prata." [394] [421] [422] [424] [772]
2. **Arquitetura pesa mais que linguagem.** Trocar de linguagem sem mudar a arquitetura (pool contínuo, filas, cache) rende pouco; reescrita muda muitas variáveis ao mesmo tempo. [424] [772] [415]
3. **Aprenda os fundamentos e estude o framework por dentro** em vez de reinventar o seu. [21] [25] [50] [184] [185] [349]
4. **Ruby é otimizado para a felicidade do programador.** Código bonito é código fácil de ler e manter. [6] [7] [12] [14] [268]
5. **Convenção e pragmatismo:** use o caminho padrão do framework ("não nade contra a maré"). [338] [369] [415] [465]
6. **Produção exige disciplina:** PostgreSQL, logs rotacionados, APM, CDN, uploads fora do servidor, configuração por variável de ambiente, nada no disco local. [251] [298] [372] [415] [465] [466]
7. **Desconfie de índices e marketing.** TIOBE não mede uso real; todo vendedor de tecnologia exagera. [75] [161]
8. **Desenvolva em ambiente Unix.** Ruby nasceu e roda melhor em Linux/macOS; no Windows, use VM ou WSL2. [95] [264] [376] [377] [387]
9. **Iniciante aprende a linguagem que o mercado local paga;** linguagens novas nas horas vagas. [370] [514]
10. **Para entender uma tecnologia, estude sua história** e quem a controla (licenças, empresas, política). [491] [524] [527]

## 3. Heurísticas de decisão — "Se o PM pedir X → o Akita tende a Y"

### Escolha de linguagem e stack
- **Se o PM pedir um app web típico (cadastros, painel, SaaS, e-commerce, CRUD)** → Ruby on Rails: melhor custo-benefício para a maioria dos apps web; ele estima que cerca de 80–90% dos casos se resolvem bem com Rails. [A] [421] [434] [161]
- **Se o requisito central for tempo real, WebSockets, chat, milhares de conexões simultâneas ou alta disponibilidade** → Elixir + Phoenix (BEAM), ou um microsserviço Elixir ao lado do Rails. [A] [384] [400] [422]
- **Se pedir "o mais rápido possível" sem números** → medir antes (APM, benchmarks); otimizar o gargalo real (Pareto) em vez de trocar de linguagem. [A] [415] [421] [424]
- **Se pedir CLI, ferramenta de infraestrutura, orquestração ou microsserviço simples com binário único** → Go é escolha natural, embora ele não goste da sintaxe nem de apps grandes em Go. [A/D] [422] [325]
- **Se pedir código de baixo nível, substituto de C, ou segurança de memória** → Rust, aceitando a curva do borrow checker. [A] [422] [527] [772]
- **Se um time Ruby quiser binário nativo rápido para processar volume (crawler, ETL)** → Crystal, sabendo que não roda gems e o ecossistema é pequeno; para produção séria, peso menor que Go/Rust. [A/D] [422] [424] [527]
- **Se precisar de bibliotecas Java, threads reais ou rodar em servidor Java/Windows** → JRuby (paga inicialização lenta e mais memória). [A] [33] [72] [377] [424] [440]
- **Se o servidor obrigatoriamente for Windows** → .NET; se mesmo assim quiser Rails, JRuby + Puma atrás do IIS com proxy reverso. Ruby MRI nunca será ótimo no Windows (sem `fork`). [A] [377] [95]
- **Se pedir app nativo para iPhone/Mac** → Swift; exige macOS e Xcode. Android → Kotlin/Java. [A/D] [345] [346] [527]
- **Se pedir SPA com React/Vue para um app que é basicamente páginas e formulários** → considerar primeiro Turbolinks (hoje Turbo/Hotwire) e renderização no servidor. [A/C] [471] [524]
- **Se o PM perguntar "qual a primeira linguagem para eu aprender/contratar?"** → a que o mercado local mais usa (Java, C#, PHP, JavaScript); Java "a mais viável comercialmente". [A] [370] [514]
- **Se o PM citar ranking (TIOBE etc.) para justificar escolha** → desconfiar; olhar ecossistema, vagas reais e adequação ao problema. [A] [75]
- **Se pedir para adotar a linguagem funcional da moda** → só se o problema pedir (concorrência, imutabilidade); FP não é solução universal. [A] [394]

### Reescrita e evolução
- **Se pedir "reescrever do zero em outra linguagem"** → quase sempre não; antes, separar o que é bug de linguagem, de arquitetura ou de processo. Se reescrever, em loops verificáveis com testes independentes da linguagem. [A] [415] [421] [424] [772]
- **Se a reescrita for com agentes de IA** → piloto pequeno, documento de porte, implementador separado de revisores adversariais, erros de compilação como fila, CI multiplataforma como árbitro. [A] [772]
- **Se mostrarem benchmark "depois da reescrita ficou X% mais rápido"** → aceitar o número, não a atribuição simples à linguagem (toolchain, LTO, limpeza também contam). [A] [772]
- **Se pedir para atualizar a versão do Rails** → em etapas, versão por versão, com testes. [A] [471] [321]

### Rails em produção
- **Se perguntar qual banco** → PostgreSQL desde o começo (também em desenvolvimento); NoSQL só com motivo forte. [A] [338] [415] [465]
- **Se perguntar onde hospedar** → PaaS (Heroku ou equivalente) em vez de VPS mantida à mão; Kubernetes só com experiência em infraestrutura. [A] [251] [415] [465] [480]
- **Se pedir upload de arquivos** → direto do navegador para o storage (S3 ou equivalente), via ActiveStorage; nunca disco local do servidor nem BLOB no banco. [A] [372] [466] [251]
- **Se pedir para acelerar o site** → CDN para assets, cache com chave versionada (invalidar trocando a chave), processar tarefas lentas em background. [A] [465] [251] [415]
- **Se o app vai para produção** → checklist: APM, logs centralizados e rotacionados, monitorar erros, variáveis de ambiente, backups, testes. [A] [415] [298] [465]
- **Se pedir páginas institucionais simples dentro do Rails** → controller de páginas estáticas, sem CMS pesado. [A] [246]
- **Se pedir área administrativa** → gem de admin pronta (ActiveAdmin na época) e "quadrada" em vez de CMS genérico. [A/C] [262] [287]
- **Se pedir internacionalização** → I18n do Rails desde o início, textos fora do código. [A] [260] [261]
- **Se o time é iniciante em Rails** → começar pelos guias oficiais e por um livro atual; aprender Rails e Ruby juntos; RSpec ou Minitest, mas testar sempre. [A] [349] [338]
- **Se precisar depurar um controller** → reproduzir no console (`rails console`, `app.get`). [A] [389]

### Ambiente e SO
- **Se o desenvolvedor usa Windows** → VM Linux (Vagrant em 2015; hoje WSL2) ou macOS; não instalar Ruby nativo no Windows para trabalho sério. [A/C] [387] [376] [95] [377]
- **Se usar macOS** → Homebrew para ferramentas atualizadas (as GNU do sistema são antigas por causa da GPLv3). [A] [527]
- **Se usar Ubuntu** → instalar Ruby por gerenciador de versões, não pelo pacote do sistema. [A] [264] [376]

### Licenças e dependências
- **Se pedir para usar biblioteca GPL num produto fechado** → entender a licença antes; MIT/BSD são permissivas, GPL/AGPL exigem abrir o código derivado. [A] [491] [527]
- **Se quiser mudar a licença de um projeto open source** → só com acordo de todos os contribuidores. [A] [491]

## 4. Tecnologias — recomenda / evita (com datas)

| Tecnologia | Recomenda para | Evita / limitações | SO/ambiente | Fontes (datas) | Situação 2026 |
|---|---|---|---|---|---|
| **Ruby** | Produtividade, legibilidade, scripts, web | Concorrência pesada (GIL), CPU intensivo | Linux/macOS; Windows só com WSL2/VM | [6] (2006), [268] (2012), [424] (2016) | Atual (YJIT melhorou desempenho [C]) |
| **Ruby on Rails** | 80–90% dos apps web, MVP, SaaS, CRUD | Tempo real massivo, sistemas de altíssimo desempenho | Linux em produção (PaaS/contêiner) | [421] (2016), [434] (2016), [415] (2016) | Atual (Rails 8) |
| **Elixir / Phoenix** | Tempo real, WebSockets, alta concorrência, distribuídos | Time sem experiência funcional para app CRUD simples [D] | BEAM, Linux | [384] (2015), [400] (2015), [394] (2015), [422] (2016) | Atual (LiveView) |
| **Erlang** | Base do Elixir; telecom | Sintaxe antiga | BEAM | [411] (2015) | Atual |
| **Crystal** | Rubista que quer binário nativo; crawlers, processamento em volume | Ecossistema pequeno, sem gems, evolução lenta | Linux/macOS | [422] (2016), [424] (2016), [527] (2019) | Nicho |
| **Go** | Infraestrutura, CLIs, orquestração, microsserviços | Apps grandes de negócio (opinião dele); sintaxe | Qualquer | [325] (2013), [422] (2016) | Atual |
| **Rust** | Baixo nível, substituto de C, segurança de memória, projetos grandes com FFI | Produtividade imediata; curva do borrow checker | Qualquer (LLVM) | [422] (2016), [527] (2019), [772] (2026) | Atual, em alta |
| **Zig** | Controle explícito, `comptime` | Async ainda em transição; ecossistema menor | Qualquer | [772] (2026) | Atual (pré-1.0) |
| **JRuby** | Integração com Java, threads reais, servidor Windows/Java, bibliotecas Java (ex.: NLG) | Inicialização lenta, memória | JVM | [33] (2007), [377] (2015), [424] (2016), [440] (2016) | Atual |
| **Rubinius, IronRuby, MagLev** | Apostas de VMs alternativas | — | — | [48] (2007), [63] (2008), [72] (2008) | Obsoletos/abandonados |
| **Java / C# / PHP** | Primeira linguagem pelo mercado; empresas | — | JVM / .NET | [370] (2014), [514] (2018) | Atuais |
| **.NET** | Quando o servidor tem de ser Windows | — | Windows (hoje multiplataforma [C]) | [377] (2015) | Atual |
| **Swift** | Apps Apple nativos | Fora do ecossistema Apple | macOS + Xcode | [345] [346] (2014), [527] (2019) | Atual (sintaxe de 2014 datada) |
| **JavaScript / SPA** | Interfaces ricas tipo app | SPA para site de conteúdo/formulários | Navegador | [347] (2014), [471] (2017), [524] (2019) | Atual |
| **Web Components** | Evolução, não revolução | Hype | Navegador | [347] (2014) | Atual, nicho |
| **Asset Pipeline (Sprockets)** | Assets no Rails 3–6 | — | Rails | [256] [257] (2012), [369] (2014) | Substituído por Propshaft/importmap [C] |
| **Heroku (PaaS)** | Deploy sem cuidar de servidor | Custo em escala; disco efêmero | Linux gerenciado | [251] (2012), [321] (2013), [465] (2017) | Atual (alternativas: Render, Fly, Kamal [C]) |
| **Kubernetes** | Escala com equipe de infra | Time pequeno sem experiência | GCP/qualquer nuvem | [480] (2018) | Atual |
| **PostgreSQL** | Banco padrão | — | Qualquer | [338] [415] [465] | Atual |
| **ActiveStorage / upload direto** | Uploads | Disco local, BLOB | S3/GCS | [372] (2014), [466] (2017) | Atual |
| **LLVM** | Base de compiladores modernos | — | Qualquer | [527] (2019) | Atual |

## 5. Evolução das opiniões

- **Ruby antes de Rails → Rails junto com Ruby:** em 2007 a comunidade (David Black) defendia aprender Ruby primeiro; em 2014 ele recomenda aprender os dois juntos pelo Rails. [29] [349]
- **Servidores de app:** Mongrel/Thin/Unicorn (2007–2012) → Passenger (Phusion, 2008) → Puma. [79] [251] [377]
- **Uploads:** soluções caseiras → Refile/upload direto para S3 (2014) → Cloudinary e serviços (2016) → ActiveStorage nativo (2017). [372] [466]
- **Assets:** Asset Pipeline "resolve tudo" (2014) → Webpacker no Rails 5.1 (2017) → (hoje importmap/Propshaft [C]). [369] [471]
- **Hospedagem:** Heroku sempre (2012–2017) → Kubernetes com ressalvas (2018). [251] [465] [480]
- **Alternativas ao Ruby:** aposta em VMs alternativas (Rubinius, 2008) → Elixir como segunda linguagem (2015) → flerte com Crystal (2016) → reconhecimento de Rust e Zig como linguagens de sistemas (2019–2026). [72] [394] [422] [527] [772]
- **Gerenciador de versões:** RVM (2012) → rbenv/outros (hoje mise, asdf [C]). [264] [376]
- **Rankings:** usava TIOBE como referência → passou a desconfiar (2008). [75]
- **Desenvolver no Windows:** "Ruby no Windows é possível" (Lavena, 2008) → "use VM Linux" (2015). [95] [377] [387]

## 6. Contradições e tensões

- **"Aprenda Ruby antes de Rails"** (entrevista Black, 2007) × **"comece pelo Rails"** (2014). [29] [349]
- **"RSpec, não nade contra a maré"** [338] × **"comece com Test::Unit/Minitest"** [349].
- **"Fila no banco é antipadrão"** [349] × Solid Queue no Rails 8 (fila no banco como padrão oficial) [C].
- **"Nunca SQLite em produção"** [465] × Rails 8 promovendo SQLite em produção para apps pequenos [C].
- **Bootstrap "antipadrão"** [347] [349] × uso de Bootstrap em demos e tutoriais do próprio blog.
- **Asset Pipeline "é tudo que você precisa"** [369] × aceitação do Webpacker em 2017 [471].
- **Aposta em Rubinius** [72] não se confirmou; JRuby e MRI venceram.
- **Elixir como "aposta pessoal"** [394] × afirmação de que Rails continua a melhor escolha para a maioria [421]: não é contradição real — Elixir para nichos de concorrência, Rails para o resto. [D]
- **Gosta de Crystal** [422] [527] × admite que para produção o ecossistema é pequeno e Ruby + arquitetura melhor resolvia o caso [424].
- **Apoia a reescrita do Bun em Rust** × "linguagem não substitui arquitetura" [772] [424]: ele concilia dizendo que a escolha é defensável, mas não prova superioridade geral.

## 7. O que está datado e o substituto

| Datado | Substituto em 2026 | Posts |
|---|---|---|
| Asset Pipeline/Sprockets, Rails Assets (Bower), Webpacker | Propshaft, importmap, jsbundling/cssbundling | [256] [257] [332] [369] [465] [471] |
| Refile, Paperclip, CarrierWave, Cloudinary como padrão | ActiveStorage | [372] [466] |
| Thin, Unicorn, Mongrel | Puma (padrão), Falcon | [251] [377] |
| RVM | rbenv, mise, asdf | [264] [376] |
| Ubuntu 12.04/14.04 | Ubuntu LTS atual, contêineres | [264] [376] |
| Vagrant para Rails no Windows | WSL2, Dev Containers | [387] [377] |
| `rails_12factor`, `user-env-compile` no Heroku | Desnecessários no Rails 5+ | [321] |
| Memcachier/Dalli, Redis para tudo | Solid Cache, Solid Queue, Solid Cable (Rails 8) | [465] |
| Heroku como único PaaS | Heroku, Render, Fly.io, Kamal em VPS | [251] [465] |
| Kubernetes APIs `v1beta1`, Container Builder | `apps/v1`, Cloud Build, Artifact Registry | [480] |
| Phoenix 0.13, Brunch | Phoenix 1.7+, LiveView, esbuild | [384] [400] |
| Sintaxe Swift 1.0 | Swift 5/6, SwiftUI | [345] [346] |
| Geração de linguagem natural por regras (SimpleNLG) | LLMs | [440] |
| jQuery, CoffeeScript | JavaScript moderno, Turbo/Stimulus | [262] [471] [524] |
| ActiveAdmin + editores HTML5 antigos | Avo, Administrate, ActiveAdmin atual; Action Text | [262] [287] |
| IronRuby, Rubinius, MagLev, SimpleDB | MRI + YJIT, JRuby, TruffleRuby; DynamoDB | [48] [53] [63] [72] |
| asm.js | WebAssembly | [527] |

## 8. Índice (99 posts)

Formato: data · título (url) · profundidade do cartão · situação (antiga → reavaliada) · cartão

- 2006-04-05 · [Bem Vindos](https://akitaonrails.com/2006/04/05/bem-vindos/) · curto · Datado → Histórico · [cartão](../posts/2006-04-05-bem-vindos.md)
- 2006-10-01 · [Um pouco de propaganda: Minha entrevista na Rubyonbr](https://akitaonrails.com/2006/10/01/um-pouco-de-propaganda-minha-entrevista-na-rubyonbr/) · curto · Datado → Histórico · [cartão](../posts/2006-10-01-um-pouco-de-propaganda-minha-entrevista-na-rubyonbr.md)
- 2006-10-09 · [Entrevista com Yukihiro Matsumoto: parte I](https://akitaonrails.com/2006/10/09/entrevista-com-yukihiro-matsumoto-parte-i/) · completo · Datado → Atemporal · [cartão](../posts/2006-10-09-entrevista-com-yukihiro-matsumoto-parte-i.md)
- 2006-10-14 · [Entrevista com Yukihiro Matsumoto: parte II](https://akitaonrails.com/2006/10/14/entrevista-com-yukihiro-matsumoto-parte-ii/) · completo · Datado → Atemporal · [cartão](../posts/2006-10-14-entrevista-com-yukihiro-matsumoto-parte-ii.md)
- 2006-11-07 · [Entrevista com Yukihiro Matsumoto: parte III](https://akitaonrails.com/2006/11/07/entrevista-com-yukihiro-matsumoto-parte-iii/) · completo · Datado → Atemporal · [cartão](../posts/2006-11-07-entrevista-com-yukihiro-matsumoto-parte-iii.md)
- 2006-11-22 · [Entrevista com Yukihiro Matsumoto: parte IV](https://akitaonrails.com/2006/11/22/entrevista-com-yukihiro-matsumoto-parte-iv/) · completo · Datado → Atemporal · [cartão](../posts/2006-11-22-entrevista-com-yukihiro-matsumoto-parte-iv.md)
- 2007-02-21 · [Quick and Clean](https://akitaonrails.com/2007/02/21/quick-and-clean/) · completo · Datado → Atemporal · [cartão](../posts/2007-02-21-quick-and-clean.md)
- 2007-04-14 · [Coluna RubyOnbr: Acampamento de Curiosos](https://akitaonrails.com/2007/04/14/coluna-rubyonbr-acampamento-de-curiosos/) · curto · Datado → Atemporal · [cartão](../posts/2007-04-14-coluna-rubyonbr-acampamento-de-curiosos.md)
- 2007-04-16 · [Conversando com Dr. Nic](https://akitaonrails.com/2007/04/16/conversando-com-dr-nic/) · completo · Datado → Histórico · [cartão](../posts/2007-04-16-conversando-com-dr-nic.md)
- 2007-04-21 · [Conversando com Geoffrey Grosenbach](https://akitaonrails.com/2007/04/21/conversando-com-geoffrey-grosenbach/) · completo · Datado → Histórico · [cartão](../posts/2007-04-21-conversando-com-geoffrey-grosenbach.md)
- 2007-05-07 · [Conversando com Chad Fowler](https://akitaonrails.com/2007/05/07/conversando-com-chad-fowler/) · completo · Datado → Histórico · [cartão](../posts/2007-05-07-conversando-com-chad-fowler.md)
- 2007-05-11 · [Conversando com David Black](https://akitaonrails.com/2007/05/11/conversando-com-david-black/) · completo · Datado → Histórico · [cartão](../posts/2007-05-11-conversando-com-david-black.md)
- 2007-05-16 · [Novidade! Akita na Surgeworks](https://akitaonrails.com/2007/05/16/novidade-akita-na-surgeworks/) · curto · Datado → Pessoal · [cartão](../posts/2007-05-16-novidade-akita-na-surgeworks.md)
- 2007-06-21 · [Conversando com Ola Bini (JRuby Core Team Member)](https://akitaonrails.com/2007/06/21/conversando-com-ola-bini-jruby-core-team-member/) · completo · Datado → Histórico · [cartão](../posts/2007-06-21-conversando-com-ola-bini-jruby-core-team-member.md)
- 2007-07-20 · [Conversando com Carl Youngblood](https://akitaonrails.com/2007/07/20/conversando-com-carl-youngblood/) · completo · Datado → Histórico · [cartão](../posts/2007-07-20-conversando-com-carl-youngblood.md)
- 2007-08-06 · [Conversando com Jamis Buck](https://akitaonrails.com/2007/08/06/conversando-com-jamis-buck/) · completo · Datado → Histórico · [cartão](../posts/2007-08-06-conversando-com-jamis-buck.md)
- 2007-11-12 · [Conversando com John Lam (IronRuby)](https://akitaonrails.com/2007/11/12/conversando-com-john-lam-ironruby/) · completo · Obsoleto · [cartão](../posts/2007-11-12-conversando-com-john-lam-ironruby.md)
- 2007-11-26 · [Ruby Symbols](https://akitaonrails.com/2007/11/26/ruby-symbols/) · completo · Datado → Atual · [cartão](../posts/2007-11-26-ruby-symbols.md)
- 2007-11-30 · [Anatomia de Ruby Blocks/Closures](https://akitaonrails.com/2007/11/30/anatomia-de-ruby-blocks-closures/) · completo · Datado → Atemporal · [cartão](../posts/2007-11-30-anatomia-de-ruby-blocks-closures.md)
- 2007-12-15 · [Conversando com Avi Bryant - Parte 1](https://akitaonrails.com/2007/12/15/conversando-com-avi-bryant-parte-1/) · completo · Datado → Histórico · [cartão](../posts/2007-12-15-conversando-com-avi-bryant-parte-1.md)
- 2007-12-16 · [Ruby on SimpleDB](https://akitaonrails.com/2007/12/16/ruby-on-simpledb/) · completo · Datado → Histórico · [cartão](../posts/2007-12-16-ruby-on-simpledb.md)
- 2008-01-09 · [Conversando com Hal Fulton](https://akitaonrails.com/2008/01/09/conversando-com-hal-fulton/) · completo · Datado → Histórico · [cartão](../posts/2008-01-09-conversando-com-hal-fulton.md)
- 2008-01-09 · [Conversando com Peter Cooper](https://akitaonrails.com/2008/01/09/conversando-com-peter-cooper/) · completo · Datado → Histórico · [cartão](../posts/2008-01-09-conversando-com-peter-cooper.md)
- 2008-01-27 · [Tradução: Lisp em Ruby](https://akitaonrails.com/2008/01/27/traduo-lisp-em-ruby/) · completo · Datado → Atemporal · [cartão](../posts/2008-01-27-traduo-lisp-em-ruby.md)
- 2008-02-11 · [Conversando com Evan Phoenix](https://akitaonrails.com/2008/02/11/conversando-com-evan-phoenix/) · completo · Datado → Histórico · [cartão](../posts/2008-02-11-conversando-com-evan-phoenix.md)
- 2008-02-11 · [Tradução: De quem é essa variável, afinal?](https://akitaonrails.com/2008/02/11/tradu-o-de-quem-essa-vari-vel-afinal/) · completo · Datado → Atemporal · [cartão](../posts/2008-02-11-tradu-o-de-quem-essa-vari-vel-afinal.md)
- 2008-02-22 · [Tradução: Tipagem Dinâmica vs Linguagem Dinâmica Explicado](https://akitaonrails.com/2008/02/22/tradu-o-tipagem-din-mica-vs-linguagem-din-mica-explicado/) · completo · Atemporal · [cartão](../posts/2008-02-22-tradu-o-tipagem-din-mica-vs-linguagem-din-mica-explicado.md)
- 2008-04-04 · [Interviewed by FiveRuns](https://akitaonrails.com/2008/04/04/interviewed-by-fiveruns/) · completo · Datado → Histórico · [cartão](../posts/2008-04-04-interviewed-by-fiveruns.md)
- 2008-04-13 · [Off Topic: Nunca confie no TIOBE](https://akitaonrails.com/2008/04/13/off-topic-nunca-confie-no-tiobe/) · completo · Atemporal · [cartão](../posts/2008-04-13-off-topic-nunca-confie-no-tiobe.md)
- 2008-05-06 · [Conversando com Hongli Lai e Ninh Bui (Phusion)](https://akitaonrails.com/2008/05/06/conversando-com-hongli-lai-e-ninh-bui-phusion/) · completo · Datado · [cartão](../posts/2008-05-06-conversando-com-hongli-lai-e-ninh-bui-phusion.md)
- 2008-05-20 · [Minha Carreira Rails - Fase 3](https://akitaonrails.com/2008/05/20/minha-carreira-rails-fase-3/) · curto · Datado → Pessoal · [cartão](../posts/2008-05-20-minha-carreira-rails-fase-3.md)
- 2008-05-21 · [My Career - Level 3](https://akitaonrails.com/2008/05/21/my-career-level-3/) · curto · Datado → Pessoal · [cartão](../posts/2008-05-21-my-career-level-3.md)
- 2008-07-02 · [Conversando com Luis Lavena (Ruby no Windows)](https://akitaonrails.com/2008/07/02/conversando-com-luis-lavena-ruby-on-windows/) · completo · Datado · [cartão](../posts/2008-07-02-conversando-com-luis-lavena-ruby-on-windows.md)
- 2008-11-10 · [Micro-Tutorial de Ruby - Parte I](https://akitaonrails.com/2008/11/10/micro-tutorial-de-ruby-parte-i/) · completo · Datado → Atual · [cartão](../posts/2008-11-10-micro-tutorial-de-ruby-parte-i.md)
- 2008-11-10 · [Micro-Tutorial de Ruby](https://akitaonrails.com/2008/11/10/micro-tutorial-de-ruby/) · curto · Datado → Atual · [cartão](../posts/2008-11-10-micro-tutorial-de-ruby.md)
- 2008-11-10 · [Micro-Tutorial de Ruby - Parte II](https://akitaonrails.com/2008/11/10/micro-tutorial-de-ruby-parte-ii/) · completo · Datado → Atual · [cartão](../posts/2008-11-10-micro-tutorial-de-ruby-parte-ii.md)
- 2008-12-04 · [Ruby on Rails ganhou o Prêmio Info 2008](https://akitaonrails.com/2008/12/04/ruby-on-rails-ganhou-o-pr-mio-info-2008/) · curto · Datado → Histórico · [cartão](../posts/2008-12-04-ruby-on-rails-ganhou-o-pr-mio-info-2008.md)
- 2009-04-07 · [Locos x Rails Wrap up](https://akitaonrails.com/2009/04/07/locos-x-rails-wrap-up/) · curto · Datado → Histórico · [cartão](../posts/2009-04-07-locos-x-rails-wrap-up.md)
- 2009-07-31 · [[Off-Topic] Todos os Marketeiros são Mentirosos](https://akitaonrails.com/2009/07/31/off-topic-todos-os-marketeiros-s-o-mentirosos/) · completo · Datado → Atemporal · [cartão](../posts/2009-07-31-off-topic-todos-os-marketeiros-s-o-mentirosos.md)
- 2009-11-16 · [[Tradução] Metaprogramação em Ruby: é tudo sobre Self](https://akitaonrails.com/2009/11/16/traducao-metaprogramacao-em-ruby-e-tudo-sobre-self/) · completo · Datado → Atemporal · [cartão](../posts/2009-11-16-traducao-metaprogramacao-em-ruby-e-tudo-sobre-self.md)
- 2009-11-16 · [[Tradução] Três Contextos Implícitos em Ruby](https://akitaonrails.com/2009/11/16/traducao-tres-contextos-implicitos-em-ruby/) · completo · Datado → Atemporal · [cartão](../posts/2009-11-16-traducao-tres-contextos-implicitos-em-ruby.md)
- 2009-12-02 · [Prêmio Info 2009: Personalidade do Ano](https://akitaonrails.com/2009/12/02/premio-info-2009-personalidade-do-ano/) · curto · Pessoal · [cartão](../posts/2009-12-02-premio-info-2009-personalidade-do-ano.md)
- 2011-11-11 · [Páginas Estáticas no Rails](https://akitaonrails.com/2011/11/11/paginas-estaticas-no-rails/) · completo · Datado → Atual · [cartão](../posts/2011-11-11-paginas-estaticas-no-rails.md)
- 2012-04-20 · [[Heroku Tips] Enciclopédia do Heroku](https://akitaonrails.com/2012/04/20/heroku-tips-enciclopedia-do-heroku/) · completo · Datado · [cartão](../posts/2012-04-20-heroku-tips-enciclopedia-do-heroku.md)
- 2012-06-29 · [Algumas Dicas da Linguagem Ruby](https://akitaonrails.com/2012/06/29/algumas-dicas-da-linguagem-ruby/) · completo · Datado → Atual · [cartão](../posts/2012-06-29-algumas-dicas-da-linguagem-ruby.md)
- 2012-07-01 · [Asset Pipeline para Iniciantes](https://akitaonrails.com/2012/07/01/asset-pipeline-para-iniciantes/) · completo · Datado · [cartão](../posts/2012-07-01-asset-pipeline-para-iniciantes.md)
- 2012-07-01 · [Asset Pipeline para Iniciantes - Parte 2](https://akitaonrails.com/2012/07/01/asset-pipeline-para-iniciantes-parte-2/) · completo · Datado · [cartão](../posts/2012-07-01-asset-pipeline-para-iniciantes-parte-2.md)
- 2012-07-14 · [Internationalização (I18n) Mínima em Rails 3.2 - Parte 1](https://akitaonrails.com/2012/07/14/internationalizacao-i18n-minima-em-rails-3-2-parte-1/) · completo · Obsoleto → Datado · [cartão](../posts/2012-07-14-internationalizacao-i18n-minima-em-rails-3-2-parte-1.md)
- 2012-07-14 · [Internationalização (I18n) Mínima em Rails 3.2 - Parte 2](https://akitaonrails.com/2012/07/14/internationalizacao-i18n-minima-em-rails-3-2-parte-2/) · completo · Obsoleto → Datado · [cartão](../posts/2012-07-14-internationalizacao-i18n-minima-em-rails-3-2-parte-2.md)
- 2012-07-23 · [ActiveAdmin + Best in Place](https://akitaonrails.com/2012/07/23/activeadmin-best-in-place/) · curto · Datado · [cartão](../posts/2012-07-23-activeadmin-best-in-place.md)
- 2012-07-24 · [[English] I18n Mínimo com Rails 3.2 no RubyLearning](https://akitaonrails.com/2012/07/24/i18n-minimo-com-rails-3-2-no-rubylearning/) · curto · Obsoleto → Datado · [cartão](../posts/2012-07-24-i18n-minimo-com-rails-3-2-no-rubylearning.md)
- 2012-08-13 · [Ruby e Rails no Ubuntu 12.04 LTS Precise Pangolin](https://akitaonrails.com/2012/08/13/ruby-e-rails-no-ubuntu-12-04-lts-precise-pangolin/) · completo · Obsoleto · [cartão](../posts/2012-08-13-ruby-e-rails-no-ubuntu-12-04-lts-precise-pangolin.md)
- 2012-09-02 · [Ruby é Belo? O Que é Beleza?](https://akitaonrails.com/2012/09/02/ruby-e-belo-o-que-e-beleza/) · curto · Datado → Atemporal · [cartão](../posts/2012-09-02-ruby-e-belo-o-que-e-beleza.md)
- 2012-09-03 · [Documentário do _Why na Rubyconf 2012, Denver](https://akitaonrails.com/2012/09/03/documentario-do-why-na-rubyconf-2012-denver/) · curto · Datado → Histórico · [cartão](../posts/2012-09-03-documentario-do-why-na-rubyconf-2012-denver.md)
- 2012-09-07 · [_Why, Dramas do Ruby e Dinamitando Courtlandt](https://akitaonrails.com/2012/09/07/why-dramas-do-ruby-e-dinamitando-courtlandt/) · completo · Datado → Pessoal · [cartão](../posts/2012-09-07-why-dramas-do-ruby-e-dinamitando-courtlandt.md)
- 2013-05-13 · [[#IF] ActiveAdmin + Editor HTML 5](https://akitaonrails.com/2013/05/13/if-activeadmin-editor-html-5/) · completo · Datado · [cartão](../posts/2013-05-13-if-activeadmin-editor-html-5.md)
- 2013-06-28 · [[#IF] Rotação de Logs em Apps Rails](https://akitaonrails.com/2013/06/28/if-rotacao-de-logs-em-apps-rails/) · curto · Datado → Atual · [cartão](../posts/2013-06-28-if-rotacao-de-logs-em-apps-rails.md)
- 2013-09-11 · [[Heroku Tips] Problemas iniciais com Rails 4 no Heroku](https://akitaonrails.com/2013/09/11/heroku-tips-problemas-iniciais-com-rails-4-no-heroku/) · completo · Datado · [cartão](../posts/2013-09-11-heroku-tips-problemas-iniciais-com-rails-4-no-heroku.md)
- 2013-10-29 · [Ruby, a linguagem do mundo Cloud](https://akitaonrails.com/2013/10/29/ruby-a-linguagem-do-mundo-cloud/) · completo · Datado · [cartão](../posts/2013-10-29-ruby-a-linguagem-do-mundo-cloud.md)
- 2013-12-13 · [Rails Assets](https://akitaonrails.com/2013/12/13/rails-assets/) · curto · Datado → Obsoleto · [cartão](../posts/2013-12-13-rails-assets.md)
- 2014-03-25 · [Introdução ao Rails Composer](https://akitaonrails.com/2014/03/25/introducao-ao-rails-composer/) · completo · Datado · [cartão](../posts/2014-03-25-introducao-ao-rails-composer.md)
- 2014-06-03 · [Swift para Rubistas, Rápida Introdução](https://akitaonrails.com/2014/06/03/swift-para-rubistas-rapida-introducao/) · completo · Atemporal → Datado · [cartão](../posts/2014-06-03-swift-para-rubistas-rapida-introducao.md)
- 2014-06-07 · [Swift para Rubistas, Funções e Closures](https://akitaonrails.com/2014/06/07/swift-para-rubistas-funcoes-e-closures/) · completo · Atemporal → Datado · [cartão](../posts/2014-06-07-swift-para-rubistas-funcoes-e-closures.md)
- 2014-07-06 · [Web Components é uma Revolução?](https://akitaonrails.com/2014/07/06/web-components-e-uma-revolucao/) · completo · Datado · [cartão](../posts/2014-07-06-web-components-e-uma-revolucao.md)
- 2014-07-13 · [Aprendendo Ruby e Rails, Livros e Guias](https://akitaonrails.com/2014/07/13/aprendendo-ruby-e-rails-livros-e-guias/) · completo · Datado · [cartão](../posts/2014-07-13-aprendendo-ruby-e-rails-livros-e-guias.md)
- 2014-08-19 · [[#WhyDay] 5 Anos Sem _Why](https://akitaonrails.com/2014/08/19/whyday-5-anos-sem-_why/) · curto · Datado → Histórico · [cartão](../posts/2014-08-19-whyday-5-anos-sem-_why.md)
- 2014-08-24 · [[Small Bite] Páginas Ruby/Rails Legais para Acompanhar!](https://akitaonrails.com/2014/08/24/small-bite-paginas-ruby-rails-legais-para-acompanhar/) · curto · Datado → Atual · [cartão](../posts/2014-08-24-small-bite-paginas-ruby-rails-legais-para-acompanhar.md)
- 2014-12-02 · [[Small-Bites] Em defesa do Asset Pipeline: tudo que você precisa](https://akitaonrails.com/2014/12/02/small-bites-em-defesa-do-asset-pipeline-tudo-que-voce-precisa/) · completo · Datado → Obsoleto · [cartão](../posts/2014-12-02-small-bites-em-defesa-do-asset-pipeline-tudo-que-voce-precis.md)
- 2014-12-08 · [[Off-Topic] Conversando com um Professor Universitário](https://akitaonrails.com/2014/12/08/off-topic-conversando-com-um-professor-universitario/) · completo · Atemporal · [cartão](../posts/2014-12-08-off-topic-conversando-com-um-professor-universitario.md)
- 2014-12-17 · [[Small Bites] Downloader para MangaReader (Kindle Edition)](https://akitaonrails.com/2014/12/17/small-bites-downloader-para-mangareader-kindle-edition/) · curto · Pessoal · [cartão](../posts/2014-12-17-small-bites-downloader-para-mangareader-kindle-edition.md)
- 2014-12-18 · [[Small Bites] Direct Upload para S3: a Solução Definitiva!](https://akitaonrails.com/2014/12/18/small-bites-direct-upload-para-s3-a-solucao-definitiva/) · completo · Datado · [cartão](../posts/2014-12-18-small-bites-direct-upload-para-s3-a-solucao-definitiva.md)
- 2015-01-02 · [Lembrando os Heróis Ruby que se foram em 2014](https://akitaonrails.com/2015/01/02/lembrando-os-herois-ruby-que-se-foram-em-2014/) · curto · Datado → Histórico · [cartão](../posts/2015-01-02-lembrando-os-herois-ruby-que-se-foram-em-2014.md)
- 2015-01-28 · [Ruby e Rails no Ubuntu 14.04 LTS Trusty Tahr](https://akitaonrails.com/2015/01/28/ruby-e-rails-no-ubuntu-14-04-lts-trusty-tahr/) · completo · Obsoleto · [cartão](../posts/2015-01-28-ruby-e-rails-no-ubuntu-14-04-lts-trusty-tahr.md)
- 2015-02-16 · [IIS 8 finalmente ganha um módulo de Proxy-Reverso! E como executar Rails sobre JRuby no Windows!](https://akitaonrails.com/2015/02/16/iis-8-finalmente-ganha-um-modulo-de-proxy-reverso-e-como-executar-rails-sobre-jruby-no-windows/) · completo · Datado · [cartão](../posts/2015-02-16-iis-8-finalmente-ganha-um-modulo-de-proxy-reverso-e-como-exe.md)
- 2015-04-28 · [[Small Bites] Brincando com o Jelastic Cloud da Locaweb](https://akitaonrails.com/2015/04/28/small-bites-brincando-com-o-jelastic-cloud-da-locaweb/) · completo · Datado · [cartão](../posts/2015-04-28-small-bites-brincando-com-o-jelastic-cloud-da-locaweb.md)
- 2015-06-02 · [[Primeiros Passos] Elixir 1.0 + Phoenix Framework 0.13](https://akitaonrails.com/2015/06/02/primeiros-passos-elixir-1-0-phoenix-framework-0-13/) · completo · Datado · [cartão](../posts/2015-06-02-primeiros-passos-elixir-1-0-phoenix-framework-0-13.md)
- 2015-07-20 · [[Small Bites] Começando no Grupo "Ruby on Rails Brasil" no Facebook](https://akitaonrails.com/2015/07/20/small-bites-comecando-no-grupo-ruby-on-rails-brasil-no-facebook/) · curto · Datado → Atemporal · [cartão](../posts/2015-07-20-small-bites-comecando-no-grupo-ruby-on-rails-brasil-no-faceb.md)
- 2015-08-25 · [[Small Bites] Debugando um Controller pelo Console](https://akitaonrails.com/2015/08/25/small-bites-debugando-um-controller-pelo-console/) · curto · Datado → Atual · [cartão](../posts/2015-08-25-small-bites-debugando-um-controller-pelo-console.md)
- 2015-10-28 · [Personal Thoughts on the Current Functional Programming Bandwagon](https://akitaonrails.com/2015/10/28/personal-thoughts-on-the-current-functional-programming-bandwagon/) · completo · Datado → Atemporal · [cartão](../posts/2015-10-28-personal-thoughts-on-the-current-functional-programming-band.md)
- 2015-11-18 · [Ex Manga Downloadr, um exercício com Elixir](https://akitaonrails.com/2015/11/18/ex-manga-downloadr-um-exercicio-com-elixir/) · completo · Pessoal → Atual · [cartão](../posts/2015-11-18-ex-manga-downloadr-um-exercicio-com-elixir.md)
- 2015-11-20 · [Phoenix "15 Minute Blog": comparação com Ruby on Rails](https://akitaonrails.com/2015/11/20/phoenix-15-minute-blog-comparacao-com-ruby-on-rails/) · completo · Datado · [cartão](../posts/2015-11-20-phoenix-15-minute-blog-comparacao-com-ruby-on-rails.md)
- 2015-12-02 · [Ex Manga Downloadr - Parte 3: Suporte ao Mangafox!](https://akitaonrails.com/2015/12/02/ex-manga-downloadr-parte-3-suporte-ao-mangafox/) · completo · Pessoal → Datado · [cartão](../posts/2015-12-02-ex-manga-downloadr-parte-3-suporte-ao-mangafox.md)
- 2015-12-09 · [Ping Pong de Erlang (tut15) em Clojure e Elixir](https://akitaonrails.com/2015/12/09/ping-pong-de-erlang-tut15-em-clojure-e-elixir/) · curto · Datado → Atemporal · [cartão](../posts/2015-12-09-ping-pong-de-erlang-tut15-em-clojure-e-elixir.md)
- 2016-02-18 · [Operador Pipe do Elixir para Ruby: Chainable Methods](https://akitaonrails.com/2016/02/18/operador-pipe-do-elixir-para-ruby-chainable-methods/) · curto · Datado · [cartão](../posts/2016-02-18-operador-pipe-do-elixir-para-ruby-chainable-methods.md)
- 2016-03-22 · [Sua aplicação Rails está pronta para Produção?](https://akitaonrails.com/2016/03/22/sua-aplicacao-rails-esta-pronta-para-producao/) · completo · Datado · [cartão](../posts/2016-03-22-sua-aplicacao-rails-esta-pronta-para-producao.md)
- 2016-05-23 · [Rails Venceu: O Elefante na Sala](https://akitaonrails.com/2016/05/23/rails-venceu-o-elefante-na-sala/) · completo · Datado → Atual · [cartão](../posts/2016-05-23-rails-venceu-o-elefante-na-sala.md)
- 2016-05-31 · [Flertando com Crystal, a Perspectiva de um Rubyista](https://akitaonrails.com/2016/05/31/flertando-com-crystal-perspectiva-de-um-rubyista/) · completo · Datado · [cartão](../posts/2016-05-31-flertando-com-crystal-perspectiva-de-um-rubyista.md)
- 2016-06-06 · [[Manga-Downloadr] Portando de Crystal para Ruby (e um pouco de JRuby)](https://akitaonrails.com/2016/06/06/manga-downloadr-portando-de-crystal-para-ruby-e-um-pouco-de-jruby/) · completo · Datado → Atemporal · [cartão](../posts/2016-06-06-manga-downloadr-portando-de-crystal-para-ruby-e-um-pouco-de-.md)
- 2016-08-19 · [A Comunidade Ruby e a Reputação](https://akitaonrails.com/2016/08/19/a-comunidade-ruby-e-a-reputacao/) · completo · Datado → Atemporal · [cartão](../posts/2016-08-19-a-comunidade-ruby-e-a-reputacao.md)
- 2016-10-28 · [Geração de Linguagem Natural em Ruby (com JRuby + SimpleNLG)](https://akitaonrails.com/2016/10/28/geracao-de-linguagem-natural-em-ruby-com-jruby-simplenlg/) · completo · Datado → Superado · [cartão](../posts/2016-10-28-geracao-de-linguagem-natural-em-ruby-com-jruby-simplenlg.md)
- 2017-06-28 · [Checklist de Deploy do Rails 5.1 no Heroku](https://akitaonrails.com/2017/06/28/checklist-de-deploy-do-rails-5-1-no-heroku/) · completo · Datado · [cartão](../posts/2017-06-28-checklist-de-deploy-do-rails-5-1-no-heroku.md)
- 2017-07-07 · [A Solução de Upload Nativa do Rails 5.2: ActiveStorage](https://akitaonrails.com/2017/07/07/a-solucao-de-upload-nativa-do-rails-5-2-activestorage/) · completo · Datado → Atual · [cartão](../posts/2017-07-07-a-solucao-de-upload-nativa-do-rails-5-2-activestorage.md)
- 2017-10-24 · [Iniciante Experimentando o Rails 5.1.x](https://akitaonrails.com/2017/10/24/iniciante-experimentando-o-rails-5-1-x/) · completo · Datado · [cartão](../posts/2017-10-24-iniciante-experimentando-o-rails-5-1-x.md)
- 2018-01-09 · [Minhas Notas sobre Deploy Produção do Ruby on Rails no Google Cloud Kubernetes Engine](https://akitaonrails.com/2018/01/09/minhas-notas-deploy-producao-ruby-on-rails-google-cloud-kubernetes/) · completo · Datado · [cartão](../posts/2018-01-09-minhas-notas-deploy-producao-ruby-on-rails-google-cloud-kube.md)
- 2018-09-04 · [[Akitando] #7 - A Controvérsia da Lerna vs ICE](https://akitaonrails.com/2018/09/04/akitando-7-a-controversia-da-lerna-vs-ice/) · completo · Datado → Atemporal · [cartão](../posts/2018-09-04-akitando-7-a-controversia-da-lerna-vs-ice.md)
- 2018-11-27 · [[Akitando] #29 - O que eu devo estudar? Vou conseguir emprego?](https://akitaonrails.com/2018/11/27/akitando-29-o-que-eu-devo-estudar-vou-conseguir-emprego/) · completo · Atemporal · [cartão](../posts/2018-11-27-akitando-29-o-que-eu-devo-estudar-vou-conseguir-emprego.md)
- 2019-02-13 · [[Akitando] #39 - A História do Front-End para Iniciantes em Programação | Série "Começando aos 40"](https://akitaonrails.com/2019/02/13/akitando-39-a-historia-do-front-end-para-iniciantes-em-programacao-serie-comecando-aos-40/) · completo · Datado → Atemporal · [cartão](../posts/2019-02-13-akitando-39-a-historia-do-front-end-para-iniciantes-em-progr.md)
- 2019-03-06 · [[Akitando] #42 - Entendendo Apple, GPL e Compiladores](https://akitaonrails.com/2019/03/06/akitando-42-entendendo-apple-gpl-e-compiladores/) · completo · Atemporal · [cartão](../posts/2019-03-06-akitando-42-entendendo-apple-gpl-e-compiladores.md)
- 2026-07-09 · [A Resposta sobre Bun em Rust que Andrew Kelly deveria ter feito](https://akitaonrails.com/2026/07/09/resposta-sobre-bun-em-rust-que-andrew-kelly-deveria-ter-feito/) · completo · Atual · [cartão](../posts/2026-07-09-resposta-sobre-bun-em-rust-que-andrew-kelly-deveria-ter-feit.md)

[1]: ../posts/2006-04-05-bem-vindos.md
[5]: ../posts/2006-10-01-um-pouco-de-propaganda-minha-entrevista-na-rubyonbr.md
[6]: ../posts/2006-10-09-entrevista-com-yukihiro-matsumoto-parte-i.md
[7]: ../posts/2006-10-14-entrevista-com-yukihiro-matsumoto-parte-ii.md
[12]: ../posts/2006-11-07-entrevista-com-yukihiro-matsumoto-parte-iii.md
[14]: ../posts/2006-11-22-entrevista-com-yukihiro-matsumoto-parte-iv.md
[21]: ../posts/2007-02-21-quick-and-clean.md
[25]: ../posts/2007-04-14-coluna-rubyonbr-acampamento-de-curiosos.md
[26]: ../posts/2007-04-16-conversando-com-dr-nic.md
[27]: ../posts/2007-04-21-conversando-com-geoffrey-grosenbach.md
[28]: ../posts/2007-05-07-conversando-com-chad-fowler.md
[29]: ../posts/2007-05-11-conversando-com-david-black.md
[30]: ../posts/2007-05-16-novidade-akita-na-surgeworks.md
[33]: ../posts/2007-06-21-conversando-com-ola-bini-jruby-core-team-member.md
[36]: ../posts/2007-07-20-conversando-com-carl-youngblood.md
[38]: ../posts/2007-08-06-conversando-com-jamis-buck.md
[48]: ../posts/2007-11-12-conversando-com-john-lam-ironruby.md
[49]: ../posts/2007-11-26-ruby-symbols.md
[50]: ../posts/2007-11-30-anatomia-de-ruby-blocks-closures.md
[52]: ../posts/2007-12-15-conversando-com-avi-bryant-parte-1.md
[53]: ../posts/2007-12-16-ruby-on-simpledb.md
[57]: ../posts/2008-01-09-conversando-com-hal-fulton.md
[58]: ../posts/2008-01-09-conversando-com-peter-cooper.md
[61]: ../posts/2008-01-27-traduo-lisp-em-ruby.md
[63]: ../posts/2008-02-11-conversando-com-evan-phoenix.md
[64]: ../posts/2008-02-11-tradu-o-de-quem-essa-vari-vel-afinal.md
[67]: ../posts/2008-02-22-tradu-o-tipagem-din-mica-vs-linguagem-din-mica-explicado.md
[72]: ../posts/2008-04-04-interviewed-by-fiveruns.md
[75]: ../posts/2008-04-13-off-topic-nunca-confie-no-tiobe.md
[79]: ../posts/2008-05-06-conversando-com-hongli-lai-e-ninh-bui-phusion.md
[82]: ../posts/2008-05-20-minha-carreira-rails-fase-3.md
[83]: ../posts/2008-05-21-my-career-level-3.md
[95]: ../posts/2008-07-02-conversando-com-luis-lavena-ruby-on-windows.md
[123]: ../posts/2008-11-10-micro-tutorial-de-ruby-parte-i.md
[124]: ../posts/2008-11-10-micro-tutorial-de-ruby.md
[125]: ../posts/2008-11-10-micro-tutorial-de-ruby-parte-ii.md
[133]: ../posts/2008-12-04-ruby-on-rails-ganhou-o-pr-mio-info-2008.md
[138]: ../posts/2009-04-07-locos-x-rails-wrap-up.md
[161]: ../posts/2009-07-31-off-topic-todos-os-marketeiros-s-o-mentirosos.md
[184]: ../posts/2009-11-16-traducao-metaprogramacao-em-ruby-e-tudo-sobre-self.md
[185]: ../posts/2009-11-16-traducao-tres-contextos-implicitos-em-ruby.md
[189]: ../posts/2009-12-02-premio-info-2009-personalidade-do-ano.md
[246]: ../posts/2011-11-11-paginas-estaticas-no-rails.md
[251]: ../posts/2012-04-20-heroku-tips-enciclopedia-do-heroku.md
[255]: ../posts/2012-06-29-algumas-dicas-da-linguagem-ruby.md
[256]: ../posts/2012-07-01-asset-pipeline-para-iniciantes.md
[257]: ../posts/2012-07-01-asset-pipeline-para-iniciantes-parte-2.md
[260]: ../posts/2012-07-14-internationalizacao-i18n-minima-em-rails-3-2-parte-1.md
[261]: ../posts/2012-07-14-internationalizacao-i18n-minima-em-rails-3-2-parte-2.md
[262]: ../posts/2012-07-23-activeadmin-best-in-place.md
[263]: ../posts/2012-07-24-i18n-minimo-com-rails-3-2-no-rubylearning.md
[264]: ../posts/2012-08-13-ruby-e-rails-no-ubuntu-12-04-lts-precise-pangolin.md
[268]: ../posts/2012-09-02-ruby-e-belo-o-que-e-beleza.md
[269]: ../posts/2012-09-03-documentario-do-why-na-rubyconf-2012-denver.md
[270]: ../posts/2012-09-07-why-dramas-do-ruby-e-dinamitando-courtlandt.md
[287]: ../posts/2013-05-13-if-activeadmin-editor-html-5.md
[298]: ../posts/2013-06-28-if-rotacao-de-logs-em-apps-rails.md
[321]: ../posts/2013-09-11-heroku-tips-problemas-iniciais-com-rails-4-no-heroku.md
[325]: ../posts/2013-10-29-ruby-a-linguagem-do-mundo-cloud.md
[332]: ../posts/2013-12-13-rails-assets.md
[338]: ../posts/2014-03-25-introducao-ao-rails-composer.md
[345]: ../posts/2014-06-03-swift-para-rubistas-rapida-introducao.md
[346]: ../posts/2014-06-07-swift-para-rubistas-funcoes-e-closures.md
[347]: ../posts/2014-07-06-web-components-e-uma-revolucao.md
[349]: ../posts/2014-07-13-aprendendo-ruby-e-rails-livros-e-guias.md
[355]: ../posts/2014-08-19-whyday-5-anos-sem-_why.md
[358]: ../posts/2014-08-24-small-bite-paginas-ruby-rails-legais-para-acompanhar.md
[369]: ../posts/2014-12-02-small-bites-em-defesa-do-asset-pipeline-tudo-que-voce-precis.md
[370]: ../posts/2014-12-08-off-topic-conversando-com-um-professor-universitario.md
[371]: ../posts/2014-12-17-small-bites-downloader-para-mangareader-kindle-edition.md
[372]: ../posts/2014-12-18-small-bites-direct-upload-para-s3-a-solucao-definitiva.md
[374]: ../posts/2015-01-02-lembrando-os-herois-ruby-que-se-foram-em-2014.md
[376]: ../posts/2015-01-28-ruby-e-rails-no-ubuntu-14-04-lts-trusty-tahr.md
[377]: ../posts/2015-02-16-iis-8-finalmente-ganha-um-modulo-de-proxy-reverso-e-como-exe.md
[379]: ../posts/2015-04-28-small-bites-brincando-com-o-jelastic-cloud-da-locaweb.md
[384]: ../posts/2015-06-02-primeiros-passos-elixir-1-0-phoenix-framework-0-13.md
[387]: ../posts/2015-07-20-small-bites-comecando-no-grupo-ruby-on-rails-brasil-no-faceb.md
[389]: ../posts/2015-08-25-small-bites-debugando-um-controller-pelo-console.md
[394]: ../posts/2015-10-28-personal-thoughts-on-the-current-functional-programming-band.md
[398]: ../posts/2015-11-18-ex-manga-downloadr-um-exercicio-com-elixir.md
[400]: ../posts/2015-11-20-phoenix-15-minute-blog-comparacao-com-ruby-on-rails.md
[406]: ../posts/2015-12-02-ex-manga-downloadr-parte-3-suporte-ao-mangafox.md
[411]: ../posts/2015-12-09-ping-pong-de-erlang-tut15-em-clojure-e-elixir.md
[414]: ../posts/2016-02-18-operador-pipe-do-elixir-para-ruby-chainable-methods.md
[415]: ../posts/2016-03-22-sua-aplicacao-rails-esta-pronta-para-producao.md
[421]: ../posts/2016-05-23-rails-venceu-o-elefante-na-sala.md
[422]: ../posts/2016-05-31-flertando-com-crystal-perspectiva-de-um-rubyista.md
[424]: ../posts/2016-06-06-manga-downloadr-portando-de-crystal-para-ruby-e-um-pouco-de-.md
[434]: ../posts/2016-08-19-a-comunidade-ruby-e-a-reputacao.md
[440]: ../posts/2016-10-28-geracao-de-linguagem-natural-em-ruby-com-jruby-simplenlg.md
[465]: ../posts/2017-06-28-checklist-de-deploy-do-rails-5-1-no-heroku.md
[466]: ../posts/2017-07-07-a-solucao-de-upload-nativa-do-rails-5-2-activestorage.md
[471]: ../posts/2017-10-24-iniciante-experimentando-o-rails-5-1-x.md
[480]: ../posts/2018-01-09-minhas-notas-deploy-producao-ruby-on-rails-google-cloud-kube.md
[491]: ../posts/2018-09-04-akitando-7-a-controversia-da-lerna-vs-ice.md
[514]: ../posts/2018-11-27-akitando-29-o-que-eu-devo-estudar-vou-conseguir-emprego.md
[524]: ../posts/2019-02-13-akitando-39-a-historia-do-front-end-para-iniciantes-em-progr.md
[527]: ../posts/2019-03-06-akitando-42-entendendo-apple-gpl-e-compiladores.md
[772]: ../posts/2026-07-09-resposta-sobre-bun-em-rust-que-andrew-kelly-deveria-ter-feit.md
