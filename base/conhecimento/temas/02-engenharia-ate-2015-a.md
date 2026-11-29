# Tema 02 · Engenharia de software até 2015 (parte A)

Lote de 115 posts do blog AkitaOnRails (2006–2015) sobre engenharia de software, gestão ágil, Git, Rails em produção, segurança, desempenho, Objective-C e os primeiros passos em Elixir e Rust. Cartões em `../posts/`. Marcação: [A] o Akita diz · [D] deduzido · [C] complemento.

## 1. Mapa do tema

| Subtema | Posts (cartões) |
|---|---|
| **Filosofia de Rails e de frameworks** | Rails Manifesto (2006); Evolução pela Concorrência (2006); David Hansson e Opinionated Software (2006); Rails serve para grandes aplicações? (2008); Twitter muda de Ruby para Java (2011); Controvérsia CoffeeScript (2011); Adendo HAML/SASS/Coffee (2011) |
| **Padrões, linguagens e paradigmas** | Design Patterns representam defeitos nas linguagens (2006); MVC vs Model 2 (2006); GoF sobreviveu? (2007); 100% pure OO: a falácia (2007); class Ruby; include Smalltalk (2007); Cuidado com suas Closures (2007); Avi Bryant (2007); Micro-Tutorial de Ruby III (2008); Standard vs Pattern (2013); Ruby 1.9 e TCO (2013) |
| **Git e controle de versão** | Por que Subversion não presta (2007); GIT: muito promissor (2007); Micro Tutorial de Git (2008); Rails muda para Git (2008); GitHub lançado (2008); Dicas de Git (2009); Screencast Começando com Git (2010) |
| **Qualidade, testes e dívida técnica** | Machucando Código (2008); Regras de Otimização (2008); Dívida Técnica (2008); Scrum Flácido (2009); 5 disfunções de equipes em código (2009); Programador Humilde – Dijkstra (2010); Test::Unit vs RSpec/Cucumber (2011); Mito do Legado (2012); Piores práticas em Rails (2013); Migração Ruby 1.8/Rails 2.3 (2013); CodeClimate e Rubistas Sádicos (2014); Grande debate sobre TDD (2014); Ex Manga Downloadr 4 e 5 (2015) |
| **Ágil, Lean e gestão** | Getting Real (2006); Coluna Desenvolvimento Sustentável (2006); Custo Perdido (2007); Contar é Perda de Tempo (2007); Não sei o que quero (2008); Manifesto Ágil/Google (2008); Método Científico vs Cargo Cult (2008); Conselhos para Gerentes – Weinberg (2009); Autoridade vs Responsabilidade (2009); Contrato de Escopo Negociável (2009); Agilidade, Caos, Auto-Organização (2009); Livros de Referência (2009); Procurar Raciocinar (2009); Obediência à Autoridade (2009); Você não entende nada de Scrum (2009); Kanban-butt (2009); Dunbar e Cross Functional Teams (2010); Literatura para Gerentes Ágeis (2010); Lendo os Princípios Ágeis (2010); Padrões: excelência vs mediocridade (2013); Processos e Metodologias não vão te Ajudar (2013); Desmistificando Kanban (2013); Processos e o Cérebro Humano (2013); Introdução à Agilidade (2013); Agile feito Errado (2013); Lean está Morto (2014); Agile: a Verdade (2014); People over Processes (2014); Coletânea Processos (2015) |
| **Estimativas** | Estimativa: o melhor que podemos fazer – Ron Jeffries (2013); Estimativas são Promessas (2013); Desmontando o #noEstimates (2013) |
| **Pessoas, carreira e times** | Programadores devem jogar Go (2008); Não codifique em Português (2008); Net Negative Producing Programmer (2009); Catch-22 dos Co-Pilotos (2009); O que faz um bom programador (2009); Restaurantes e Tecnologia (2009); Steve Jobs Lost Interview (2012) |
| **Infraestrutura, hospedagem e desempenho web** | mod_rails (2008); Google App Engine e Cloud (2008); Chris Wanstrath/GitHub (2008); Joshua Peek – thread-safety (2008); ETags (2010); ETag + Memcached (2010); Dotenv (2013); Timeout no Heroku (2014); Raptor (2014); Site dinâmico rápido como estático (2015); CDN (2015); ConnectionTimeoutError/pool/Octopus (2015); Crawlers (2015); GC do Ruby (2014, 2015); SASSC no Heroku (2015) |
| **Segurança** | Não use TripleDES/ECB (2014); Segurança em Rails (2014); Metasploit (2014); Session Injection Challenge (2014) |
| **Outras plataformas** | Objective-C: NSAutoreleasePool, Categorias e Blocos, Method Missing, Static Libraries, Unix, Distribuição (2010–2011); iOS e bibliotecas open source (2011); Rust + Ruby/FFI (2015); Elixir/Phoenix: velocidade, primeira semana, sintaxe, Phoenix vs Node (2015); RubySpec vs MRI (2015) |

## 2. Princípios recorrentes

1. **Entenda o porquê antes do como.** Metodologia sem filosofia vira cópia mecânica; ferramenta sem conceito fracassa. (Manifesto Ágil/Google 2008; Kanban-butt 2009; Você não entende nada de Scrum 2009; Test::Unit vs RSpec 2011; Lean está Morto 2014)
2. **Método científico contra cargo cult.** Formule hipóteses, faça provas de conceito descartáveis, tente refutar; não aceite nada por autoridade ou "funcionou em 100 lugares". (Método Científico 2008; Procurar Raciocinar 2009; Processos e o Cérebro 2013; Coletânea 2015)
3. **Meça antes de otimizar e de trocar de tecnologia.** (Regras de Otimização 2008; Twitter/Java 2011; Rust+FFI 2015; Raptor 2014; Phoenix vs Node 2015)
4. **O mais simples que funciona, sem desleixo.** "Simples não é sujo"; YAGNI; evite truques espertos. (Regras de Otimização 2008; Scrum Flácido 2009; Dijkstra 2010)
5. **Testes são o mínimo; sem eles não há refatoração nem upgrade seguro.** "Test-first ou test-after, apenas faça testes." (Scrum Flácido 2009; Piores práticas 2013; Migração 2013; Debate TDD 2014; Manga Downloadr 4)
6. **Dívida técnica é empréstimo: registre, pague, evite a "de cartão de crédito".** (Dívida Técnica 2008; Mito do Legado 2012; Manga Downloadr 5)
7. **Não reescreva por impulso; legado está gerando valor.** (Mito do Legado 2012; Migração 2013; Adendo 2011; RubySpec 2015)
8. **Pessoas primeiro, processos depois — mas processo importa.** Bons profissionais tiram proveito de boas metodologias; metodologia não conserta maus profissionais; "pessoas acima de processos" não é desculpa para não ter processo. (Processos não vão te ajudar 2013; Agile feito Errado 2013; Agile: a Verdade 2014; People over Processes 2014)
9. **Contexto define a decisão.** Domínio onde a regra vale (#noEstimates 2013), tipo de empresa (Restaurantes 2009), quem vai manter (Adendo 2011), tamanho da escala ("você não é o Twitter", 2011).
10. **Comunicação e responsabilidade.** 99% dos problemas são de comunicação; quem fala é responsável por ser entendido; avise riscos cedo; diga "não" com protocolo. (5 disfunções 2009; Weinberg 2009; PACE 2009; Estimativas são Promessas 2013)
11. **Dados e regra de negócio no lugar certo.** Lógica no domínio, banco "burro" (exceto processamento maciço); filtre no banco, não em Ruby; Postgres por padrão. (Opinionated Software 2006; Piores práticas 2013; Pool/Octopus 2015)
12. **Cache HTTP e invalidação.** ETag, `Cache-Control: public`, cache na frente do banco, invalidação por deploy. (ETags 2010; ETag+Memcached 2010; Site dinâmico 2015; CDN 2015)

## 3. Heurísticas de decisão (Se o PM pedir X → o Akita tende a Y)

- **"Faz um app web de cadastro/gestão"** → framework de convenções (Rails), Postgres, testes, CI; nada de microserviços ou NoSQL sem motivo. (Rails Manifesto 2006; Piores práticas 2013)
- **"Quero um sistema que controle tudo da empresa (ERP)"** → mapear processos primeiro; comprar o que é commodity, desenvolver só o diferencial; não automatizar processo caótico; integrar dados para não duplicar cadastros. (Rails serve para grandes aplicações? 2008)
- **"Especifica tudo antes de começar"** → protótipo mínimo para ver e mudar; reservar espaço para iterar (3 cartões por história). (Não sei o que quero 2008; Getting Real 2006)
- **"Quanto tempo/quanto custa?"** → faixa de estimativa + primeiro ciclo curto (ex.: 2 semanas) com ponto de decisão; velocidade em histórias pequenas; escopo é a alavanca do prazo. (Ron Jeffries 2013; #noEstimates 2013)
- **"Vamos não estimar"** → depende do domínio: operação contínua pode fluir; projeto com objetivo e prazo precisa de estimativa gerenciada. (#noEstimates 2013)
- **"Preço fechado com escopo fixo"** → mostrar custo do risco; preferir escopo negociável com entregas mensais; recusar quem só quer um culpado. (Contrato de Escopo Negociável 2009)
- **"Faz rápido, depois a gente arruma"** → aceitar só atalhos registrados como dívida, com plano de pagamento; recusar desleixo (sem testes, nomes ruins). (Dívida Técnica 2008)
- **"Pula os testes para entregar"** → não; isso é Scrum flácido e dívida instantânea; pelo menos testes de regressão para bugs. (Scrum Flácido 2009; Debate TDD 2014)
- **"Reescreve tudo, esse sistema velho é ruim"** → entender contexto, migração técnica incremental (uma versão por vez, testes antes de cada mudança), reescrever só partes justificadas. (Mito do Legado 2012; Migração 2013)
- **"Atualiza a versão do framework"** → uma versão intermediária por vez; release notes; comparar `/config` com app novo; trocar dependências abandonadas; rodar scanners de segurança. (Migração 2013)
- **"Está lento"** → medir (perfil, APM, timeouts com stacktrace), olhar SQL/N+1/índices, cache; trocar linguagem por último. (Regras de Otimização 2008; Chris Wanstrath 2008; Timeout Heroku 2014; Rust+FFI 2015)
- **"Uma empresa famosa trocou de tecnologia, vamos trocar"** → generalização apressada; olhar dados do próprio sistema. (Twitter/Java 2011)
- **"Que linguagem/ferramenta é a melhor?"** → depende dos requisitos e de quem vai manter; não existe "só pode haver um". (100% OO 2007; Evolução pela Concorrência 2006; Adendo 2011)
- **"Vamos usar MongoDB/NoSQL"** → exigir justificativa técnica; Postgres (JSONB/PostGIS) resolve a maioria. (Piores práticas 2013)
- **"Usa Factory/Visitor/injeção de dependência"** → ver se a linguagem resolve com função/bloco; padrão é diagnóstico, não meta. (Design Patterns 2006; GoF 2007; Cargo Cult 2008)
- **"Escreve o código em português"** → código em inglês, telas no idioma do usuário (i18n). (Não codifique em Português 2008; Piores práticas 2013)
- **"Onde hospedo?"** → pesar lock-in vs custo; servidor descartável (estado fora do disco); nunca dados importantes só em serviço gratuito. (App Engine/Cloud 2008)
- **"Site de conteúdo que aguente picos"** → estático se só devs editam; senão app com ETag, cache público, CDN e invalidação por deploy. (Site dinâmico 2015; CDN 2015)
- **"Muitos usuários simultâneos/tempo real"** → considerar Elixir/Phoenix; nunca bloquear event loop em Node. (Phoenix 2015; Phoenix vs Node 2015)
- **"Dobra os servidores"** → fazer a conta de conexões do banco (processos × pool), PgBouncer, réplica para relatórios. (Pool/Octopus 2015)
- **"Guarda senha/criptografa dados"** → bcrypt/Argon2 para senha; AES moderno com IV aleatório; nunca ECB/3DES/MD5; biblioteca pronta de autenticação. (TripleDES 2014; Session Injection 2014)
- **"Antes de publicar"** → Brakeman, bundler-audit, testes no CI; dizer "sem vulnerabilidades conhecidas", nunca "seguro". (Segurança em Rails 2014; CodeClimate 2014)
- **"Integrar com API/site instável"** → limitar concorrência, retry com teto e espera, supervisão, checkpoint. (Crawlers 2015; Manga Downloadr 5)
- **"Contratar/avaliar dev ou fornecedor"** → código revisado por sêniores, comunicação, comprometimento; desconfiar de certificados e de "heróis" que apagam incêndios que eles mesmos causam; código só na máquina de alguém é sinal vermelho. (NNPP 2009; Agile feito Errado 2013)
- **"Implantar Scrum/Kanban/consultoria ágil"** → começar pelos problemas e princípios; times pequenos por funcionalidade; práticas técnicas junto; ágil é exposição de risco, não cerimônia. (Manifesto/Google 2008; Scrum Flácido 2009; Agile: a Verdade 2014)
- **"Montar o time por camada (front/back/banco)"** → times por funcionalidade, generalistas, sem histórias "reservadas". (Manifesto/Google 2008; Agile feito Errado 2013)
- **PM pede algo arriscado/irreversível** → protocolo PACE adaptado: perguntar, alertar, desafiar, não executar sem confirmação explícita. (Catch-22 dos Co-Pilotos 2009)
- **Algo vai atrasar** → avisar assim que souber, com fatos e opções; nunca maquiar status (ex.: dizer que testes passam sem rodar). (Weinberg 2009; Estimativas são Promessas 2013)
- **Duas soluções de valor parecido** → escolher a que facilita mudanças futuras. (Lean está Morto 2014, via Dave Thomas)

## 4. Tecnologias (com datas)

**Recomendou e continua válido:** Ruby on Rails e convenções (2006→); Git e GitHub (desde 2007); PostgreSQL como padrão (2013); testes automatizados + CI (2009→); Brakeman e bundler-audit (2014); ETag/cache HTTP (2010, 2015); CDN para assets (2015); variáveis de ambiente para segredos (2013); Sidekiq/background jobs (2014–2015); PgBouncer e réplicas de leitura (2015); bcrypt (2014); Elixir/Phoenix/OTP (2015); Rust para extensões nativas (2015, com ressalvas).

**Recomendou e envelheceu:** Heroku "para 99% dos casos" (2014); CodeClimate e Travis-CI (2013–2014); Unicorn, Passenger/Raptor (2008–2015); Memcached via gem `memcached`/`config.gem` (2010); Octopus (2015); sassc (2015); Objective-C e bibliotecas iOS de 2011; HTTPotion/Poolboy (2015); Capistrano (2007).

**Evitou/criticou:** J2EE/EJB, UML como contrato (2006); CVS/SVN (2007); stored procedures em apps web (2006, com exceção de processamento maciço); SQL manual "por desempenho" e `find_by_sql` (2013); NoSQL sem justificativa (2013); CSS/JS inline (2013); CoffeeScript e HAML por serem só estética (2011, mas aceitou usar); TripleDES/ECB, MD5/SHA1 para senhas (2014); certificações (Scrum Master, PMI) como critério (2009–2014); Kanban como metodologia inteira (2009).

## 5. Evolução das opiniões

- **Organizações democráticas e hierarquia.** Em 2009 defendia "eliminar as hierarquias de poder" e heterarquias (Obediência à Autoridade, Livros de Referência). Em 2014 cita seu próprio "mea culpa" de 2011 — "organizações democráticas não funcionam" — e chama de falácia "consenso para tudo" (People over Processes).
- **Autores de gestão.** Em 2009–2010 recomendava Gladwell, Dan Pink, Christensen; em 2014 diz tê-los eliminado por superficiais (People over Processes).
- **Kanban.** 2009: crítica dura ("Kanban-butt", ferramenta não é metodologia). 2013 (texto de 2010): reconhece o conceito, critica o nome e enfatiza kaizen (Desmistificando Kanban).
- **Ágil.** 2008: diz-se "amador" em ágil (Não sei o que quero). 2008–2010: evangelista intenso, ligando ágil a teoria do caos e auto-organização. 2013–2014: desencanto com a "indústria ágil" e consultorias; reduz tudo a princípios simples e PDCA (Lean está Morto, Agile: a Verdade).
- **Rails para sistemas grandes.** 2008: "Rails não é enterprise, é front-end". 2011–2015: defende Rails em escala ("Yes, Rails can scale", 2015), mas reconhece desempenho bruto baixo e passa a olhar Elixir para concorrência.
- **Testes.** 2009 admite não fazer testes o tempo todo nem TDD estrito; 2013–2014 trata testes como inegociáveis, mas test-first ou test-after indiferente.
- **Gerenciar memória manualmente.** 2010–2011 achava simples e defendia; o mercado foi para ARC/Swift (sem opinião posterior neste lote).

## 6. Contradições e tensões

- **Estimativa como promessa vs estimativa como faixa.** Em abril/2013 traduz Ron Jeffries ("tratar estimativa como promessa gera times conservadores"); em agosto/2013 escreve "Estimativas são promessas e devem ser cumpridas". Conciliação [D]: prometa faixas e ritmo, renegocie escopo cedo.
- **"80% do profissional é reflexo da organização" (2008) e cultura de culpa de Weinberg (2009) vs "demita, troque todos" (NNPP 2009; Agile: a Verdade 2014; #noEstimates: "90% dos fracassos são incompetência do time").**
- **Paixão sem horário (NNPP 2009: "sem limite de horário comercial") vs texto traduzido que diz ser possível ser excelente das 9 às 17 (O que faz um bom programador, 2009).**
- **"Não use try/catch em Elixir" vs usar try/catch como dívida assumida (Manga Downloadr 5, 2015)** — tensão reconhecida por ele mesmo.
- **"Software é arte, não engenharia" (2008) vs ênfase em processo mensurável, kaizen e métricas (2013–2014).**
- **Contexto importa (Restaurantes 2009, Adendo 2011) vs regras universais duras ("nunca NoSQL sem justificativa incontestável", 2013)** — tensão leve; ele resolve exigindo justificativa, não proibindo.

## 7. O que está datado (e o substituto em 2026)

| Datado | Substituto |
|---|---|
| Subversion, git-svn, `git://` no GitHub | Git puro; HTTPS/SSH |
| `find(:first, :conditions)`, `attr_accessible`, `destroy_all(cond)`, `Object#try` caseiro | `where`, strong parameters, `where(...).destroy_all`, `&.` |
| Sprockets, CoffeeScript, sassc/Ruby Sass | Propshaft + importmap/esbuild, JS moderno/TypeScript, Dart Sass ou CSS nativo |
| Unicorn, Thin, Mongrel, Raptor | Puma (+ Thruster/Kamal ou PaaS) |
| Octopus para réplicas | Múltiplos bancos nativos no Rails 6+ (`connects_to`) |
| Heroku free, Blitz.io, Travis-CI, CodeClimate | PaaS pagos/VPS com Kamal, k6/wrk, GitHub Actions, RuboCop/Brakeman/Qlty |
| `secret_token.rb` | `secret_key_base` + `credentials.yml.enc` ou ENV |
| Objective-C, NSAutoreleasePool, static libs com lipo | Swift, ARC, XCFramework/Swift Package |
| 3DES/ECB, MD5 para chave/senha | AES-GCM/ChaCha20-Poly1305, Argon2id/bcrypt |
| Rust pré-1.0 APIs, crate regex lento, FFI manual | Rust estável, regex rápido, `magnus`/`rb-sys` |
| HTTPotion, Poolboy, GenEvent/GenFSM | Req/Finch, `Task.async_stream`, GenStage/gen_statem |
| "Nenhum computador vence amador de Go" | AlphaGo (2016) |
| "Software que gera software nunca vai existir" (2011) | LLMs geram código; humanos ainda especificam, revisam e decidem |

## 8. Índice

| Data | Título | URL | Cartão | Situação 2026 | Arquivo |
|---|---|---|---|---|---|
| 11/04/2006 | Rails Manifesto | https://akitaonrails.com/2006/04/11/rails-manifesto/ | completo | Histórico | `posts/2006-04-11-rails-manifesto.md` |
| 27/09/2006 | Evolução pela Concorrência | https://akitaonrails.com/2006/09/27/evolução-pela-concorrência/ | completo | Histórico | `posts/2006-09-27-evolução-pela-concorrência.md` |
| 26/10/2006 | Livro Free: Getting Real, da 37signals | https://akitaonrails.com/2006/10/26/livro-free-getting-real-da-37signals/ | curto | Atemporal | `posts/2006-10-26-livro-free-getting-real-da-37signals.md` |
| 30/10/2006 | Design Patterns representam defeitos nas Linguagens | https://akitaonrails.com/2006/10/30/design-patterns-representam-defeitos-nas-linguagens/ | completo | Atemporal | `posts/2006-10-30-design-patterns-representam-defeitos-nas-linguagens.md` |
| 01/11/2006 | MVC vs Model 2 | https://akitaonrails.com/2006/11/01/mvc-vs-model-2/ | completo | Atemporal | `posts/2006-11-01-mvc-vs-model-2.md` |
| 16/11/2006 | Minha Coluna na RubyOnBr: Desenvolvimento Sustentável com Rails | https://akitaonrails.com/2006/11/16/minha-coluna-na-rubyonbr-desenvolvimento-sustentável-com-rails/ | curto | Atemporal | `posts/2006-11-16-minha-coluna-na-rubyonbr-desenvolvimento-sustentável-com-rai.md` |
| 05/12/2006 | David Hansson e Opinionated Software | https://akitaonrails.com/2006/12/05/david-hansson-e-opinionated-software/ | completo | Atual | `posts/2006-12-05-david-hansson-e-opinionated-software.md` |
| 06/12/2006 | Minha Coluna na RubyOnBr: Rails, Sucesso pela Arrogância? | https://akitaonrails.com/2006/12/06/minha-coluna-na-rubyonbr-rails-sucesso-pela-arrogância/ | curto | Histórico | `posts/2006-12-06-minha-coluna-na-rubyonbr-rails-sucesso-pela-arrogância.md` |
| 30/07/2007 | GoF Design Patterns - Sobreviveu ao teste do tempo? | https://akitaonrails.com/2007/07/30/gof-design-patterns-sobreviveu-ao-teste-do-tempo/ | completo | Atemporal | `posts/2007-07-30-gof-design-patterns-sobreviveu-ao-teste-do-tempo.md` |
| 19/08/2007 | A Falácia do Custo Perdido | https://akitaonrails.com/2007/08/19/a-falcia-do-custo-perdido/ | curto | Atemporal | `posts/2007-08-19-a-falcia-do-custo-perdido.md` |
| 01/09/2007 | Tradução: Contar é Perda de Tempo | https://akitaonrails.com/2007/09/01/traduo-contar-perda-de-tempo/ | completo | Atemporal | `posts/2007-09-01-traduo-contar-perda-de-tempo.md` |
| 04/09/2007 | 100% pure Object-Oriented: The Fallacy | https://akitaonrails.com/2007/09/04/100-pure-object-oriented-the-fallacy/ | completo | Atemporal | `posts/2007-09-04-100-pure-object-oriented-the-fallacy.md` |
| 22/09/2007 | GIT: Muito Promissor | https://akitaonrails.com/2007/09/22/git-muito-promissor/ | completo | Histórico | `posts/2007-09-22-git-muito-promissor.md` |
| 22/09/2007 | Jogar Pedra em Gato Morto: por que Subversion não presta | https://akitaonrails.com/2007/09/22/jogar-pedra-em-gato-morto-por-que-subversion-no-presta/ | completo | Histórico | `posts/2007-09-22-jogar-pedra-em-gato-morto-por-que-subversion-no-presta.md` |
| 02/12/2007 | class Ruby; include Smalltalk; end | https://akitaonrails.com/2007/12/02/class-ruby-include-smalltalk-end/ | completo | Atemporal | `posts/2007-12-02-class-ruby-include-smalltalk-end.md` |
| 21/12/2007 | Cuidado com suas Closures | https://akitaonrails.com/2007/12/21/cuidado-com-suas-closures/ | completo | Atemporal | `posts/2007-12-21-cuidado-com-suas-closures.md` |
| 22/12/2007 | Conversando com Avi Bryant - Parte 2 | https://akitaonrails.com/2007/12/22/conversando-com-avi-bryant-parte-2/ | completo | Histórico | `posts/2007-12-22-conversando-com-avi-bryant-parte-2.md` |
| 10/02/2008 | Tradução: Não sei o que quero, mas sei como conseguir | https://akitaonrails.com/2008/02/10/tradu-o-n-o-sei-o-que-quero-mas-sei-como-conseguir/ | completo | Atemporal | `posts/2008-02-10-tradu-o-n-o-sei-o-que-quero-mas-sei-como-conseguir.md` |
| 12/03/2008 | Rails serve para grandes aplicações? | https://akitaonrails.com/2008/03/12/rails-serve-para-grandes-aplica-es/ | completo | Atemporal | `posts/2008-03-12-rails-serve-para-grandes-aplica-es.md` |
| 02/04/2008 | Micro Tutorial de Git | https://akitaonrails.com/2008/04/02/micro-tutorial-de-git/ | completo | Datado | `posts/2008-04-02-micro-tutorial-de-git.md` |
| 02/04/2008 | Finalmente! Rails mudando de SVN para Git!! | https://akitaonrails.com/2008/04/02/finalmente-rails-mudando-de-svn-para-git/ | curto | Histórico | `posts/2008-04-02-finalmente-rails-mudando-de-svn-para-git.md` |
| 10/04/2008 | GitHub Oficialmente Lançado!! | https://akitaonrails.com/2008/04/10/github-oficialmente-lan-ado/ | curto | Histórico | `posts/2008-04-10-github-oficialmente-lan-ado.md` |
| 11/04/2008 | MOD_RAILS LANÇADO!! | https://akitaonrails.com/2008/04/11/mod_rails-lan-ado/ | curto | Histórico | `posts/2008-04-11-mod_rails-lan-ado.md` |
| 13/04/2008 | Off-Topic: Google App Engine e Cloud Computing | https://akitaonrails.com/2008/04/13/off-topic-google-app-engine-e-cloud-computing/ | completo | Atual | `posts/2008-04-13-off-topic-google-app-engine-e-cloud-computing.md` |
| 21/04/2008 | Conversando com Chris Wanstrath (Err the Blog/Github) | https://akitaonrails.com/2008/04/21/conversando-com-chris-wanstrath-err-the-blog-github/ | completo | Atemporal | `posts/2008-04-21-conversando-com-chris-wanstrath-err-the-blog-github.md` |
| 14/06/2008 | Machucando Código por Diversão e Lucro | https://akitaonrails.com/2008/06/14/machucando-c-digo-por-divers-o-e-lucro/ | curto | Atemporal | `posts/2008-06-14-machucando-c-digo-por-divers-o-e-lucro.md` |
| 15/07/2008 | Off Topic: Por que programadores devem jogar Go | https://akitaonrails.com/2008/07/15/off-topic-por-que-programadores-devem-jogar-go/ | completo | Atemporal | `posts/2008-07-15-off-topic-por-que-programadores-devem-jogar-go.md` |
| 21/07/2008 | Tradução: Regras de Otimização | https://akitaonrails.com/2008/07/21/tradu-o-regras-de-otimiza-o/ | completo | Atemporal | `posts/2008-07-21-tradu-o-regras-de-otimiza-o.md` |
| 31/07/2008 | Tradução: Por que você não deve codificar em Português | https://akitaonrails.com/2008/07/31/tradu-o-por-que-voc-n-o-deve-codificar-em-portugu-s/ | completo | Atemporal | `posts/2008-07-31-tradu-o-por-que-voc-n-o-deve-codificar-em-portugu-s.md` |
| 27/09/2008 | Conversando com Joshua Peek | https://akitaonrails.com/2008/09/27/conversando-com-joshua-peek/ | completo | Histórico | `posts/2008-09-27-conversando-com-joshua-peek.md` |
| 07/10/2008 | Off-Topic: O Manifesto Ágil, ou Como se Tornar o Google | https://akitaonrails.com/2008/10/07/off-topic-o-manifesto-gil-ou-como-se-tornar-o-google/ | completo | Atemporal | `posts/2008-10-07-off-topic-o-manifesto-gil-ou-como-se-tornar-o-google.md` |
| 10/11/2008 | Micro-Tutorial de Ruby - Parte III | https://akitaonrails.com/2008/11/10/micro-tutorial-de-ruby-parte-iii/ | completo | Datado | `posts/2008-11-10-micro-tutorial-de-ruby-parte-iii.md` |
| 16/12/2008 | Off-Topic: Método Científico vs Cargo Cult | https://akitaonrails.com/2008/12/16/off-topic-m-todo-cient-fico-vs-cargo-cult/ | completo | Atemporal | `posts/2008-12-16-off-topic-m-todo-cient-fico-vs-cargo-cult.md` |
| 18/12/2008 | Tradução: Dívida Técnica | https://akitaonrails.com/2008/12/18/tradu-o-d-vida-t-cnica/ | completo | Atemporal | `posts/2008-12-18-tradu-o-d-vida-t-cnica.md` |
| 03/02/2009 | Tradução: Scrum Flácido | https://akitaonrails.com/2009/02/03/tradu-o-scrum-fl-cido/ | completo | Atemporal | `posts/2009-02-03-tradu-o-scrum-fl-cido.md` |
| 30/03/2009 | [Off-Topic] Net Negative Producing Programmer | https://akitaonrails.com/2009/03/30/off-topic-net-negative-producing-programmer/ | completo | Atemporal | `posts/2009-03-30-off-topic-net-negative-producing-programmer.md` |
| 31/05/2009 | [Off-Topic] As 5 disfunções de equipes em código | https://akitaonrails.com/2009/05/31/off-topic-as-5-disfun--es-de-equipes-em-c-digo/ | completo | Atemporal | `posts/2009-05-31-off-topic-as-5-disfun--es-de-equipes-em-c-digo.md` |
| 05/06/2009 | [Tradução] Conselhos para Gerentes de Desenvolvimento de Software | https://akitaonrails.com/2009/06/05/tradu--o-conselhos-para-gerentes-de-desenvolvimento-de-software/ | completo | Atemporal | `posts/2009-06-05-tradu--o-conselhos-para-gerentes-de-desenvolvimento-de-softw.md` |
| 05/07/2009 | [Off-Topic] Autoridade vs Responsabilidade | https://akitaonrails.com/2009/07/05/off-topic-autoridade-vs-responsabilidade/ | completo | Atemporal | `posts/2009-07-05-off-topic-autoridade-vs-responsabilidade.md` |
| 05/07/2009 | [Off-Topic] Contrato de Escopo Negociável | https://akitaonrails.com/2009/07/05/off-topic-contrato-de-escopo-negoci-vel/ | completo | Atemporal | `posts/2009-07-05-off-topic-contrato-de-escopo-negoci-vel.md` |
| 05/07/2009 | Dicas de Git | https://akitaonrails.com/2009/07/05/dicas-de-git/ | completo | Atual | `posts/2009-07-05-dicas-de-git.md` |
| 07/07/2009 | Screencast: Agilidade, Qualidade e Futuro | https://akitaonrails.com/2009/07/07/screencast-agilidade-qualidade-e-futuro/ | curto | Atemporal | `posts/2009-07-07-screencast-agilidade-qualidade-e-futuro.md` |
| 08/07/2009 | [Off-Topic] Agilidade, Caos, Auto-Organização | https://akitaonrails.com/2009/07/08/off-topic-agilidade-caos-auto-organizacao/ | completo | Atemporal | `posts/2009-07-08-off-topic-agilidade-caos-auto-organizacao.md` |
| 11/07/2009 | [Off-Topic] Livros de Referência 2008-2009 | https://akitaonrails.com/2009/07/11/off-topic-livros-de-refer-ncia-2008-2009/ | curto | Atemporal | `posts/2009-07-11-off-topic-livros-de-refer-ncia-2008-2009.md` |
| 18/07/2009 | [Off-Topic] Intervir ou não Intervir? O "Catch-22" dos Co-Pilotos | https://akitaonrails.com/2009/07/18/off-topic-intervir-ou-n-o-intervir-o-catch-22-dos-co-pilotos/ | completo | Atemporal | `posts/2009-07-18-off-topic-intervir-ou-n-o-intervir-o-catch-22-dos-co-pilotos.md` |
| 23/07/2009 | [Tradução] O que faz um bom programador? | https://akitaonrails.com/2009/07/23/tradu--o-o-que-faz-um-bom-programador/ | completo | Atemporal | `posts/2009-07-23-tradu--o-o-que-faz-um-bom-programador.md` |
| 26/09/2009 | [Off-Topic] Procurar Raciocinar Faz Bem | https://akitaonrails.com/2009/09/26/off-topic-procurar-raciocionar-faz-bem/ | completo | Atemporal | `posts/2009-09-26-off-topic-procurar-raciocionar-faz-bem.md` |
| 08/11/2009 | [Off-Topic] Obediência à Autoridade | https://akitaonrails.com/2009/11/08/off-topic-obediencia-a-autoridade/ | completo | Atemporal | `posts/2009-11-08-off-topic-obediencia-a-autoridade.md` |
| 18/11/2009 | [Off-Topic] Restaurantes e Tecnologia | https://akitaonrails.com/2009/11/18/off-topic-restaurantes-e-tecnologia/ | completo | Atemporal | `posts/2009-11-18-off-topic-restaurantes-e-tecnologia.md` |
| 10/12/2009 | [Off-Topic] Você não entende nada de Scrum | https://akitaonrails.com/2009/12/10/off-topic-voce-nao-entende-nada-de-scrum/ | completo | Atemporal | `posts/2009-12-10-off-topic-voce-nao-entende-nada-de-scrum.md` |
| 16/12/2009 | [Off Topic] Cuidado com o Kanban-butt | https://akitaonrails.com/2009/12/16/off-topic-cuidado-com-o-kanban-butt/ | completo | Atemporal | `posts/2009-12-16-off-topic-cuidado-com-o-kanban-butt.md` |
| 02/01/2010 | [Off Topic] Dunbar e Cross Functional Teams | https://akitaonrails.com/2010/01/02/off-topic-dunbar-e-cross-functional-teams/ | completo | Atemporal | `posts/2010-01-02-off-topic-dunbar-e-cross-functional-teams.md` |
| 06/01/2010 | Off-Topic: Literatura para Gerentes Ágeis | https://akitaonrails.com/2010/01/06/off-topic-literatura-para-gerentes-ageis/ | completo | Atemporal | `posts/2010-01-06-off-topic-literatura-para-gerentes-ageis.md` |
| 30/01/2010 | [Off-Topic] Lendo os Princípios Ágeis | https://akitaonrails.com/2010/01/30/off-topic-lendo-os-principios-ageis/ | completo | Atemporal | `posts/2010-01-30-off-topic-lendo-os-principios-ageis.md` |
| 12/04/2010 | [Off-Topic] O Programador Humilde, por Edsger W. Dijkstra | https://akitaonrails.com/2010/04/12/off-topic-o-programador-humilde-por-edsger-w-dijkstra/ | completo | Atemporal | `posts/2010-04-12-off-topic-o-programador-humilde-por-edsger-w-dijkstra.md` |
| 25/05/2010 | Você já está usando ETAGs, certo? | https://akitaonrails.com/2010/05/25/voce-ja-esta-usando-etags-certo/ | completo | Atual | `posts/2010-05-25-voce-ja-esta-usando-etags-certo.md` |
| 27/06/2010 | [Off-Topic] Jeff Patton e Megan Fox no mesmo post? | https://akitaonrails.com/2010/06/27/off-topic-jeff-patton-e-megan-fox-no-mesmo-post/ | curto | Atemporal | `posts/2010-06-27-off-topic-jeff-patton-e-megan-fox-no-mesmo-post.md` |
| 01/07/2010 | [Screencast] Entenda Software da Maneira Correta | https://akitaonrails.com/2010/07/01/screencast-entenda-software-da-maneira-correta/ | curto | Atemporal | `posts/2010-07-01-screencast-entenda-software-da-maneira-correta.md` |
| 06/07/2010 | Usando ETAG e Memcached | https://akitaonrails.com/2010/07/06/usando-etag-e-memcached/ | completo | Datado | `posts/2010-07-06-usando-etag-e-memcached.md` |
| 17/08/2010 | [Screencast] Começando com Git | https://akitaonrails.com/2010/08/17/screencast-comecando-com-git/ | curto | Datado | `posts/2010-08-17-screencast-comecando-com-git.md` |
| 25/11/2010 | [Objective-C] Entendendo NSAutoreleasePool | https://akitaonrails.com/2010/11/25/objective-c-entendendo-nsautoreleasepool/ | completo | Obsoleto | `posts/2010-11-25-objective-c-entendendo-nsautoreleasepool.md` |
| 28/11/2010 | [Objective-C] Brincando com Categorias e Blocos | https://akitaonrails.com/2010/11/28/objective-c-brincando-com-categorias-e-blocos/ | completo | Obsoleto | `posts/2010-11-28-objective-c-brincando-com-categorias-e-blocos.md` |
| 06/12/2010 | [Objective-C] Method Missing! | https://akitaonrails.com/2010/12/06/objective-c-method-missing/ | completo | Obsoleto | `posts/2010-12-06-objective-c-method-missing.md` |
| 26/03/2011 | [Off-Topic] iOS Development and Open Source Libraries | https://akitaonrails.com/2011/03/26/off-topic-ios-development-and-open-source-libraries/ | curto | Obsoleto | `posts/2011-03-26-off-topic-ios-development-and-open-source-libraries.md` |
| 16/04/2011 | Twitter muda de Ruby para Java. Ruby é 3x mais lento que Java. | https://akitaonrails.com/2011/04/16/twitter-muda-de-ruby-para-java-ruby-e-3x-mais-lento-que-java/ | completo | Atemporal | `posts/2011-04-16-twitter-muda-de-ruby-para-java-ruby-e-3x-mais-lento-que-java.md` |
| 16/04/2011 | A Controvérsia CoffeeScript | https://akitaonrails.com/2011/04/16/a-controversia-coffeescript/ | completo | Datado | `posts/2011-04-16-a-controversia-coffeescript.md` |
| 17/04/2011 | A Controvérsia Test::Unit vs RSpec/Cucumber | https://akitaonrails.com/2011/04/17/a-controversia-test-unit-vs-rspec-cucumber/ | completo | Atemporal | `posts/2011-04-17-a-controversia-test-unit-vs-rspec-cucumber.md` |
| 19/04/2011 | [Off-Topic] Adendo à controvérsia HAML, SASS, Coffeescript: Tamanho do Documento | https://akitaonrails.com/2011/04/19/off-topic-adendo-a-controversia-haml-sass-coffeescript-tamanho-do-documento/ | completo | Atemporal | `posts/2011-04-19-off-topic-adendo-a-controversia-haml-sass-coffeescript-taman.md` |
| 23/04/2011 | [Objective-C] Categories, Static Libraries e Pegadinhas | https://akitaonrails.com/2011/04/23/objective-c-categories-static-libraries-e-pegadinhas/ | completo | Obsoleto | `posts/2011-04-23-objective-c-categories-static-libraries-e-pegadinhas.md` |
| 23/04/2011 | [Objective-C] É um sistema Unix! Eu sei mexer nisso! | https://akitaonrails.com/2011/04/23/objective-c-e-um-sistema-unix-eu-sei-mexer-nisso/ | completo | Obsoleto | `posts/2011-04-23-objective-c-e-um-sistema-unix-eu-sei-mexer-nisso.md` |
| 24/04/2011 | [Objective-C] Distribuindo sua Static Library | https://akitaonrails.com/2011/04/24/objective-c-distribuindo-sua-static-library/ | completo | Obsoleto | `posts/2011-04-24-objective-c-distribuindo-sua-static-library.md` |
| 08/07/2012 | [Off-Topic] Steve Jobs, The Lost Inverview | https://akitaonrails.com/2012/07/08/off-topic-steve-jobs-the-lost-inverview/ | completo | Atemporal | `posts/2012-07-08-off-topic-steve-jobs-the-lost-inverview.md` |
| 15/08/2012 | [Off-Topic] O Mito do "Legado" | https://akitaonrails.com/2012/08/15/off-topic-o-mito-do-legado/ | completo | Atemporal | `posts/2012-08-15-off-topic-o-mito-do-legado.md` |
| 24/03/2013 | Quais são algumas das piores práticas para aplicações Ruby on Rails? | https://akitaonrails.com/2013/03/24/quais-sao-algumas-das-piores-praticas-para-aplicacoes-ruby-on-rails--2/ | completo | Atual | `posts/2013-03-24-quais-sao-algumas-das-piores-praticas-para-aplicacoes-ruby-o.md` |
| 05/04/2013 | [Tradução] Estimativa - O Melhor que Podemos Fazer | https://akitaonrails.com/2013/04/05/traducao-estimativa-o-melhor-que-podemos-fazer/ | completo | Atemporal | `posts/2013-04-05-traducao-estimativa-o-melhor-que-podemos-fazer.md` |
| 11/04/2013 | Ruby 1.9 e Tail Call Optimization | https://akitaonrails.com/2013/04/11/ruby-1-9-e-tail-call-optimization/ | completo | Datado | `posts/2013-04-11-ruby-1-9-e-tail-call-optimization.md` |
| 04/05/2013 | [Off-Topic] Blogs are Obsolete. What's Next? | https://akitaonrails.com/2013/05/04/off-topic-blogs-are-obsolete-what-s-next/ | curto | Atemporal | `posts/2013-05-04-off-topic-blogs-are-obsolete-what-s-next.md` |
| 10/05/2013 | A Língua Portuguesa-Brasileira Pode Nos Confundir: Standard vs Pattern | https://akitaonrails.com/2013/05/10/a-lingua-portuguesa-brasileira-e-pessima-standard-vs-pattern/ | completo | Atemporal | `posts/2013-05-10-a-lingua-portuguesa-brasileira-e-pessima-standard-vs-pattern.md` |
| 13/05/2013 | Indo de Ruby 1.8 e Rails 2.3 para Ruby 2.0 e Rails 3.2 | https://akitaonrails.com/2013/05/13/indo-de-ruby-1-8-e-rails-2-3-para-ruby-2-0-e-rails-3-2/ | completo | Datado | `posts/2013-05-13-indo-de-ruby-1-8-e-rails-2-3-para-ruby-2-0-e-rails-3-2.md` |
| 17/05/2013 | [Tradução] Padrões: excelência vs. mediocridade | https://akitaonrails.com/2013/05/17/traducao-padroes-excelencia-vs-mediocridade/ | completo | Atemporal | `posts/2013-05-17-traducao-padroes-excelencia-vs-mediocridade.md` |
| 24/05/2013 | Processos e Metodologias não vão te Ajudar | https://akitaonrails.com/2013/05/24/processos-e-metodologias-nao-vao-te-ajudar/ | completo | Atemporal | `posts/2013-05-24-processos-e-metodologias-nao-vao-te-ajudar.md` |
| 31/05/2013 | Desmistificando o método Kanban | https://akitaonrails.com/2013/05/31/desmistificando-o-metodo-kanban/ | completo | Atemporal | `posts/2013-05-31-desmistificando-o-metodo-kanban.md` |
| 21/06/2013 | Processos, Metodologias e o Cérebro Humano | https://akitaonrails.com/2013/06/21/processos-metodologias-e-o-cerebro-humano/ | completo | Atemporal | `posts/2013-06-21-processos-metodologias-e-o-cerebro-humano.md` |
| 28/06/2013 | Introdução à Agilidade | https://akitaonrails.com/2013/06/28/introducao-a-agilidade/ | completo | Atemporal | `posts/2013-06-28-introducao-a-agilidade.md` |
| 23/08/2013 | [Off-Topic] Estimativas são Promessas. Promessas devem ser cumpridas. | https://akitaonrails.com/2013/08/23/off-topic-estimativas-sao-promessas-promessas-devem-ser-cumpridas/ | completo | Atemporal | `posts/2013-08-23-off-topic-estimativas-sao-promessas-promessas-devem-ser-cump.md` |
| 07/10/2013 | [Off-Topic] Desmontando o #noEstimates | https://akitaonrails.com/2013/10/07/off-topic-desmontando-o-noestimates/ | completo | Atemporal | `posts/2013-10-07-off-topic-desmontando-o-noestimates.md` |
| 19/10/2013 | [Iniciante] Configurações de ambiente com Dotenv | https://akitaonrails.com/2013/10/19/iniciante-configuracoes-de-ambiente-com-dotenv/ | curto | Atual | `posts/2013-10-19-iniciante-configuracoes-de-ambiente-com-dotenv.md` |
| 01/11/2013 | [Off-Topic] Agile feito Errado | https://akitaonrails.com/2013/11/01/off-topic-agile-feito-errado/ | completo | Atemporal | `posts/2013-11-01-off-topic-agile-feito-errado.md` |
| 13/01/2014 | [Criptografia] Não use TripleDES/ECB - e uma curiosidade sobre Cipher Key do .Net | https://akitaonrails.com/2014/01/13/criptografia-nao-use-tripledes-ecb-e-uma-curiosidade-sobre-cipher-key-do-net/ | completo | Atual | `posts/2014-01-13-criptografia-nao-use-tripledes-ecb-e-uma-curiosidade-sobre-c.md` |
| 30/01/2014 | CodeClimate, Qualidade de Código e os Rubistas Sádicos | https://akitaonrails.com/2014/01/30/codeclimate-qualidade-de-codigo-e-os-rubistas-sadicos/ | completo | Datado | `posts/2014-01-30-codeclimate-qualidade-de-codigo-e-os-rubistas-sadicos.md` |
| 31/01/2014 | [Dica Rápida] Timeout no Heroku | https://akitaonrails.com/2014/01/31/dica-rapida-timeout-no-heroku/ | completo | Datado | `posts/2014-01-31-dica-rapida-timeout-no-heroku.md` |
| 27/03/2014 | [Off-Topic] Lean está Morto, longa vida à Eficiência | https://akitaonrails.com/2014/03/27/off-topic-lean-esta-morto-longa-vida-a-eficiencia/ | completo | Atemporal | `posts/2014-03-27-off-topic-lean-esta-morto-longa-vida-a-eficiencia.md` |
| 22/05/2014 | Segurança em Rails | https://akitaonrails.com/2014/05/22/seguranca-em-rails/ | completo | Atual | `posts/2014-05-22-seguranca-em-rails.md` |
| 01/08/2014 | [Small Bite] Palestra "Ruby & GC" - QConSP 2014 (Nova Gravação!) | https://akitaonrails.com/2014/08/01/small-bite-palestra-ruby-gc-qconsp-2014-nova-gravacao/ | curto | Histórico | `posts/2014-08-01-small-bite-palestra-ruby-gc-qconsp-2014-nova-gravacao.md` |
| 23/08/2014 | [Small Bite] Um pouco tarde: O Grande Debate Sobre TDD | https://akitaonrails.com/2014/08/23/small-bite-um-pouco-tarde-o-grande-debate-sobre-tdd/ | curto | Atemporal | `posts/2014-08-23-small-bite-um-pouco-tarde-o-grande-debate-sobre-tdd.md` |
| 27/08/2014 | [Small Bite] Brincando com Metasploit | https://akitaonrails.com/2014/08/27/small-bite-brincando-com-metasploit/ | curto | Datado | `posts/2014-08-27-small-bite-brincando-com-metasploit.md` |
| 28/08/2014 | [Small Bite] Session Injection Challenge | https://akitaonrails.com/2014/08/28/small-bite-session-injection-challenge/ | completo | Atual | `posts/2014-08-28-small-bite-session-injection-challenge.md` |
| 28/09/2014 | [Off-Topic] Agile: a Verdade por trás do Método | https://akitaonrails.com/2014/09/28/off-topic-agile-a-verdade-por-tras-do-metodo/ | completo | Atemporal | `posts/2014-09-28-off-topic-agile-a-verdade-por-tras-do-metodo.md` |
| 19/10/2014 | O Novo Garoto da Pesada para Servidores Ruby: Raptor! | https://akitaonrails.com/2014/10/19/o-novo-garoto-da-pesada-para-servidores-ruby-raptor/ | completo | Histórico | `posts/2014-10-19-o-novo-garoto-da-pesada-para-servidores-ruby-raptor.md` |
| 21/11/2014 | [Small Bites/Off-Topic] "People over Processes", o que são "People"? | https://akitaonrails.com/2014/11/21/small-bites-off-topic-people-over-processes-o-que-sao-people/ | completo | Atemporal | `posts/2014-11-21-small-bites-off-topic-people-over-processes-o-que-sao-people.md` |
| 02/01/2015 | Começando o Ano com um Ruby Drama: RubySpec vs MRI Core Team | https://akitaonrails.com/2015/01/02/comecando-o-ano-com-um-ruby-drama-rubyspec-vs-mri-core-team/ | completo | Histórico | `posts/2015-01-02-comecando-o-ano-com-um-ruby-drama-rubyspec-vs-mri-core-team.md` |
| 07/01/2015 | [Off-Topic] Coletânea "Processos e Metodologias Não Vão Te Ajudar!" | https://akitaonrails.com/2015/01/07/off-topic-coletanea-processos-e-metodologias-nao-vao-te-ajudar/ | completo | Atemporal | `posts/2015-01-07-off-topic-coletanea-processos-e-metodologias-nao-vao-te-ajud.md` |
| 27/03/2015 | [Small Bites] Novidades no Garbage Collector do Ruby 2.2.1 | https://akitaonrails.com/2015/03/27/small-bites-novidades-no-garbage-collector-do-ruby-2-2-1/ | curto | Histórico | `posts/2015-03-27-small-bites-novidades-no-garbage-collector-do-ruby-2-2-1.md` |
| 15/05/2015 | [Small Bites] Trocando de SASS para SASSC e colocando no Heroku | https://akitaonrails.com/2015/05/15/small-bites-trocando-de-sass-para-sassc-e-colocando-no-heroku/ | curto | Obsoleto | `posts/2015-05-15-small-bites-trocando-de-sass-para-sassc-e-colocando-no-herok.md` |
| 15/05/2015 | [Small Bites] Brincando de Crawlers e algumas Dicas Úteis | https://akitaonrails.com/2015/05/15/small-bites-brincando-de-crawlers-e-algumas-dicas-uteis/ | completo | Datado | `posts/2015-05-15-small-bites-brincando-de-crawlers-e-algumas-dicas-uteis.md` |
| 20/05/2015 | Dynamic Site as fast as a Static Generated One with Raptor | https://akitaonrails.com/2015/05/20/dynamic-site-as-fast-as-a-static-generated-one-with-raptor/ | completo | Atual | `posts/2015-05-20-dynamic-site-as-fast-as-a-static-generated-one-with-raptor.md` |
| 05/06/2015 | [Primeiros Passos] Brincando de Rust + Ruby/FFI | https://akitaonrails.com/2015/06/05/primeiros-passos-brincando-de-rust-ruby-ffi/ | completo | Datado | `posts/2015-06-05-primeiros-passos-brincando-de-rust-ruby-ffi.md` |
| 25/08/2015 | [Small Bites] Adicionando um CDN ao seu site (a forma fácil!) | https://akitaonrails.com/2015/08/25/small-bites-adicionando-um-cdn-ao-seu-site-a-forma-facil/ | curto | Atual | `posts/2015-08-25-small-bites-adicionando-um-cdn-ao-seu-site-a-forma-facil.md` |
| 08/10/2015 | [Heroku] ActiveRecord::ConnectionTimeoutError: Problemas de Max Pool Size, Sidekiq e Octopus | https://akitaonrails.com/2015/10/08/heroku-activerecord-connectiontimeouterror-problemas-de-max-pool-size-sidekiq-e-octopus/ | completo | Datado | `posts/2015-10-08-heroku-activerecord-connectiontimeouterror-problemas-de-max-.md` |
| 27/10/2015 | How Fast is Elixir/Phoenix? | https://akitaonrails.com/2015/10/27/how-fast-is-elixir-phoenix/ | completo | Datado | `posts/2015-10-27-how-fast-is-elixir-phoenix.md` |
| 03/11/2015 | Minha primeira semana aprendendo Elixir | https://akitaonrails.com/2015/11/03/minha-primeira-semana-aprendendo-elixir/ | completo | Datado | `posts/2015-11-03-minha-primeira-semana-aprendendo-elixir.md` |
| 25/11/2015 | Elixir 101 - Apresentando a Sintaxe | https://akitaonrails.com/2015/11/25/elixir-101-apresentando-a-sintaxe/ | completo | Atual | `posts/2015-11-25-elixir-101-apresentando-a-sintaxe.md` |
| 03/12/2015 | Ex Manga Downloadr - Parte 4: Aprendendo Através do Refactoring | https://akitaonrails.com/2015/12/03/ex-manga-downloadr-parte-4-aprendendo-atraves-do-refactoring/ | completo | Atemporal | `posts/2015-12-03-ex-manga-downloadr-parte-4-aprendendo-atraves-do-refactoring.md` |
| 03/12/2015 | A Obrigatória "Flame War": Phoenix vs Node.js | https://akitaonrails.com/2015/12/03/a-obrigatoria-flame-war-phoenix-vs-nodejs/ | completo | Datado | `posts/2015-12-03-a-obrigatoria-flame-war-phoenix-vs-nodejs.md` |
| 06/12/2015 | Ex Manga Downloadr - Parte 5: Deixando mais robusto! | https://akitaonrails.com/2015/12/06/ex-manga-downloadr-parte-5-deixando-mais-robusto/ | completo | Atemporal | `posts/2015-12-06-ex-manga-downloadr-parte-5-deixando-mais-robusto.md` |
