# Tema 03 · Engenharia de software (2016 em diante) · Lote A

39 posts de 2016 a 2021: blog AkitaOnRails e transcrições do Akitando. Cartões em `../posts/`. Marcação: [A] o Akita diz · [D] deduzido · [C] complemento, não é do Akita.

## 1. Mapa do tema

| Subtema | Posts (cartões) |
|---|---|
| Gestão de projetos, estimativa, priorização | Fulcrum (2016-08-10), Estimativas São Promessas (2017-06-26), Akitando #11 Priorizar, #23 MM-M, #51 Esqueça Ágeis, #104 Empreendendo errado |
| Economia do software, MVP, dívida técnica | A Economia do Desenvolvimento (2017-06-22), #104, #106 Livros/Design emergente |
| Organização de equipes e cultura | #23 MM-M, #57 Modelo Spotify, #64 Carreira (revisão de código), SaaS Híbrido (2016-11-16) |
| Arquitetura: monólito, microsserviços, bancos, cache, filas | Compartilhando models 1 e 2 (2016-10-03), #41 Back-end 2, #49 NoSQL, Vazamento do Twitch (2021-10-21), JRuby (2016-06-03) |
| Fundamentos de back-end e computação | #40 e #41 Back-end, #24/#25 Sua Linguagem É Especial |
| Git, CI e fluxo de código | Migrando para GitLab (2016-08-03), GitLab CI local (2018-04-28), #38 Conhecimentos Básicos, #71 Git Direito, #57, #64 |
| Testes e reprodutibilidade | Pusher Fake (2017-10-27), PhantomJS→Chrome Headless (2017-10-31), Modelo do Imperial College (2020-05-07), #71 |
| Ambiente de desenvolvimento e hardware | Linux em computadores lentos (2017-01-17), WSL (2017-09-20), #38, #92 Upgrade do PC |
| Elixir/Phoenix | Coherence e ExAdmin (2016-12-06), Ex Manga Downloadr 7 (2017-06-16), #41 |
| Escolha de tecnologia e viés | Guilda de Programadores (2017-05-14), Falar mal do Rails é preguiça (2017-08-03), #24, #25 |
| Mundo enterprise | #34 SAP |
| Segurança | #88 Selo de Segurança, #71 (senhas no Git), Twitch (vendorização) |
| Carreira e aprendizado | #38, #55 Resolução de Problemas, #64, #72 Programação não é fácil, #76 Aprender a aprender, #106 |

## 2. Princípios recorrentes

1. **Comece pelo mínimo que funciona e evolua.** MVP, versão de 2–3 meses, design que emerge do código. → Economia (2017), Estimativas (2017), #104, #106, #23.
2. **Considere o tempo ("dia 100").** Testes e iterações são seguro; super-engenharia e atalhos são dívida com juros. → Economia, #71, Pusher.
3. **Você não é o Google/Netflix/Uber.** Não copie microsserviços, Kubernetes, monorepo, modelo Spotify, migração Postgres→MySQL. → Economia, #49, #57, #71, Twitch.
4. **Tudo é troca e escolha responsável.** Sem torcida por tecnologia; quem decide assume o ônus. → Guilda, #24, #51, #64, #88.
5. **Prazo e custo travados, escopo ajustável; estimativa é ordem de grandeza.** → Fulcrum, Estimativas, #11, #23, #51.
6. **Ciclos curtos, entregas testáveis e frequentes.** Sprint de 1 semana, staging com URL, deploys pequenos, CI barrando merge. → Fulcrum, Estimativas, #11, #57, GitLab.
7. **XP acima de cerimônias.** TDD, integração contínua, entregas pequenas, design simples. → #51, #57, #106, Economia.
8. **Revisão de código obrigatória e histórico limpo.** Quem escreveu não faz merge; PR sujo é rejeitado. → #57, #64, #71.
9. **Entenda o que há por baixo.** Processos, threads, memória, compilação, sistema operacional, I/O. → #38, #40, #41, Linux lento, WSL, #106.
10. **Meça antes de mudar; a culpa provável é sua.** Benchmark real, htop/iotop, eliminação de hipóteses. → JRuby, Linux lento, WSL, #55.
11. **Relacional + cache + fila + busca; banco gerenciado.** → #49, Twitch, Models parte 2.
12. **Fundamentos e prática vencem cursos e certificados.** → #38, #72, #76, #106.

## 3. Heurísticas de decisão (Se o PM pedir X → o Akita tende a Y)

- **Começar um produto novo** → versão mínima de 2–3 meses, monólito num framework produtivo (Rails/Django/Laravel), testes desde o início, contas no nome do dono. (Economia; #104; Twitch)
- **"Vamos de microsserviços para escalar"** → não; monólito bem organizado; microsserviço só para ponto com requisito extremo ou time grande. (Economia; #57; Twitch)
- **"Kubernetes?"** → só em escala de gigante; use PaaS. (#49; Twitch)
- **"Qual banco?"** → Postgres (ou MySQL) gerenciado; NoSQL só com motivo concreto. (#49)
- **Sistema lento** → medir; olhar consultas e índices; cache; fila para escrita; só então trocar peças. (#49; JRuby; #55)
- **Pico de acessos esperado** → fila para escritas, cache para leituras, serviço de busca à parte, CDN/Cloudflare na frente. (#49)
- **Integração lenta (ERP, API externa) no fluxo crítico** → torná-la assíncrona com fila monitorada. (#104)
- **"Quanto tempo/quanto custa?"** → faixa por ordem de grandeza; travar prazo e custo; backlog priorizado; corte cedo. (Estimativas; #11)
- **Projeto não cabe no prazo** → cortar/simplificar escopo; nunca adicionar gente; se cortar for inaceitável, cancelar cedo. (#11; #23; Economia)
- **"Pula os testes para entregar logo"** → testes mínimos sempre; código sem teste não entra. (Economia; #71)
- **"Qual metodologia usar?"** → passos pequenos, entrega testável semanal, CI, revisão; sem cerimônias, sem consultoria ágil. (#51; #57)
- **Organizar equipe** → direção clara, poucas pessoas boas, autonomia técnica, sem rituais, seniores orientando juniores. (#57; #64; #104)
- **Quer especificar tudo em telas antes** → jogar a maioria fora; especificar admin, relatórios e integrações; design emerge do uso. (#104; #106)
- **Mudar de ideia sobre algo pronto** → vira story nova, com custo e impacto na data. (Fulcrum)
- **Um bug estranho** → hipótese nº 1 é erro de uso; listar sintomas e hipóteses; testar uma por vez; dormir; conversar. (#55)
- **"Vamos trocar de framework/linguagem/computador"** → não no meio de um prazo; primeiro entender o problema. (#55; JRuby)
- **Compartilhar regras entre dois sistemas** → módulos numa biblioteca e leitura de réplica antes de API/microsserviço; um só dono das migrations. (Models 1 e 2)
- **Integrar serviço externo pago nos testes** → servidor falso local; chaves por ambiente. (Pusher)
- **Commits da LLM** → um assunto por commit, mensagens descritivas, squash antes do merge, nada de senhas, binários grandes com LFS. (#71)
- **Login e dados pessoais** → hash de senha, 2FA, nada de senha em planilha; contingência e backup; cuidado com engenharia social. (#88)
- **Copiar biblioteca para dentro do projeto** → declarar no gerenciador de dependências e atualizar aos poucos. (Twitch; #41)
- **Escolher serviço/fornecedor** → pronto e bom, preferindo com saída (open source/exportação); auto-hospedar só o estratégico. (SaaS Híbrido; GitLab)
- **Loja ou site simples** → Shopify/WordPress antes de código sob medida. (Economia; #104)
- **Escolher linguagem** → pelo tipo de problema: CRUD web→Rails; infra/CLI→Go; sistemas→Rust; tempo real/distribuído→Elixir; mobile→Swift/Kotlin. (Economia)
- **Processar muitas tarefas lentas em paralelo** → concorrência limitada com timeout (pool), não disparar tudo. (Ex Manga 7)
- **Cálculo que vira decisão** → reproduzível (sementes fixas), testado, legível. (Imperial College)
- **"O que estudar / qual curso?"** → decisão é sua; qualquer curso como introdução; fundamentos + problemas reais; ~1.400 h até júnior. (#38; #72; #76)
- **Ambiente de desenvolvimento no Windows** → (2017) VM Linux; hoje, pela mesma lógica de medir, WSL2 com o projeto no disco Linux. (WSL [C])

## 4. Tecnologias (o que recomenda, o que evita, com datas)

| Tecnologia | Posição do Akita | Data | Nota 2026 |
|---|---|---|---|
| Ruby on Rails | Recomendado para CRUD web; "não está morto, virou o padrão" | 2017, 2021 | Atual (Rails 8) |
| Postgres / MySQL | Padrão; Postgres preferido | 2019 | Atual |
| MongoDB / Cassandra | Evitar como "atalho"; exigem réplicas/cluster | 2019 | Idem |
| Redis | Cache, contadores, filas simples | 2019, 2021 | Licença mudou (Valkey) [C] |
| Elixir/Phoenix | Para concorrência e sistemas distribuídos | 2016–2019 | Atual |
| Go | Infra/CLI (2017); "passo para trás" como linguagem (2019); usado no Twitch | 2017, 2019, 2021 | Ganhou generics e módulos [C] |
| JRuby | Não para app pequeno/médio | 2016 | Nicho |
| Kubernetes | Só para gigantes | 2019, 2021 | Idem |
| AWS Lambda/FaaS | Para tarefas assíncronas, não para o site inteiro | 2019 | Idem |
| Heroku/PaaS + SaaS (Cloudflare, Sendgrid…) | Para apps pequenos | 2019 | Heroku perdeu espaço [C] |
| GitLab auto-hospedado + Runner | Adotou em 2016 por controle e custo | 2016–2018 | Reavaliar; GitHub Actions [C] |
| Pivotal Tracker / Fulcrum | Ferramentas com velocity | 2016 | Tracker encerrado (2025) [C] |
| Linux (Arch/Manjaro) no desktop; VM no Windows | Preferência pessoal | 2017–2019 | WSL2 mudou o cenário [C] |
| Scrum, Kanban, SAFe, coaches | Evitar como "produto ágil" | 2016–2019 | Idem |
| XP | Recomendado sempre | 2017–2021 | Idem |
| UML/RUP pesado | Evitar | 2021 | Idem |

## 5. Evolução das opiniões

- **Monte Carlo em estimativas:** 2016 "não importa" (Fulcrum) → 2017 aceita como "termômetro", não estimativa (Estimativas) → 2019 "não faz nenhum sentido" (#51). A posição estável: estimativa é ordem de grandeza e velocity/medições são termômetro.
- **Duração do sprint:** 2016 sugere 1 semana; 2018 "o menor período possível", ri de 3 semanas (#11); 2019 reafirma 1 semana (#57).
- **Auto-hospedar x SaaS:** 2016 migra tudo para GitLab/Mattermost próprios por controle (GitLab; SaaS Híbrido); 2019 recomenda PaaS e serviços gerenciados para quem é pequeno e diz que operar banco sozinho não compensa (#49). Coerente: o critério é o tamanho e o valor estratégico dos dados.
- **Go:** 2017 "escolha Go para infraestrutura" (Economia) → 2019 crítica dura à linguagem (#41) → 2021 reconhece Go como linguagem principal de microsserviços do Twitch (Twitch).
- **Windows:** 2017 WSL "não suficiente", prefere VM (WSL) → 2019 Windows 10 "muito bom como desktop" (#55).
- **Bolha de tecnologia:** 2019–2020 prevê o estouro (#72, #76); confirmado em 2022 (ele faz o #132) [C].

## 6. Contradições e tensões

- **Monte Carlo** (ver acima): termômetro útil (2017) x numerologia (2019).
- **"Não tome lado" (#24) x "assuma a responsabilidade pela escolha" (Guilda, #51):** reconciliação: não vire torcedor, mas decida e responda pela decisão.
- **Backlog "o mais completo possível" (Fulcrum, 2016) x "jogue fora a maior parte do que está desenhado" (#104, 2021):** o primeiro pede visão do todo para priorizar; o segundo critica detalhar tudo antes.
- **"Todo bug é culpa sua" (#55) x reconhecimento de bug real no Premiere (#55):** hipótese inicial, não dogma.
- **Microsserviços no Twitch:** "mais do que gostaria" x necessidade em escala — a regra é "quanto menos, melhor".
- **Fila no Postgres:** "não recomendo" (Twitch, 2021) x prática atual de filas no banco em apps pequenos [C].
- **Contornar políticas de segurança do cliente** (histórias em #88) x defesa de processos de segurança no mesmo vídeo; não imitar.

## 7. O que está datado (e o substituto)

| Datado | Substituto em 2026 |
|---|---|
| WSL1 lento (2017) | WSL2 com projeto no disco Linux [C] |
| PhantomJS/Poltergeist; `Capabilities.chrome(chromeOptions:)` | System tests do Rails com Chrome headless; Playwright/Cuprite [C] |
| Coherence/ExAdmin | `mix phx.gen.auth`; Backpex/Kaffy [C] |
| Rake hack para 2º banco (Rails 5) | Múltiplos bancos nativos (Rails 6+) [C] |
| The Great Suspender; schedulers CFQ/noop/MuQSS/CFS | Economia de memória nativa do navegador; `mq-deadline`/`bfq`/`none`; EEVDF [C] |
| `gitlab-runner exec`; docker-machine autoscale | `gitlab-ci-local`/`act`; autoscaler "fleeting" [C] |
| Pivotal Tracker | Linear, Jira, GitHub Projects (com os 4 pilares) [C] |
| Webpacker; Figaro | importmap/jsbundling; dotenv/credentials [C] |
| Go `dep` | Go modules [C] |
| BFG/`filter-branch` | `git filter-repo` (BFG ainda útil) [C] |
| Heroku dynos/planos de 2016–2019 | Render, Fly.io, Kamal, ou Heroku atual [C] |
| Hardware de 2017–2021 (16 GB "ideal") | 32 GB confortável para dev com Docker/IA local [C] |

## 8. Índice

| Data | Título | URL | Cartão | Situação |
|---|---|---|---|---|
| 2016-06-03 | Pequeno Experimento com Rails sobre JRuby 9.x no Heroku | https://akitaonrails.com/2016/06/03/pequeno-experimento-com-rails-sobre-jruby-9-x-no-heroku/ | completo | Datado |
| 2016-08-03 | Migrando para o GitLab! Sim, vale a pena! | https://akitaonrails.com/2016/08/03/migrando-para-o-gitlab-sim-vale-a-pena/ | completo | Datado |
| 2016-08-10 | Saindo do Pivotal Tracker para o Fulcrum | https://akitaonrails.com/2016/08/10/saindo-do-pivotal-tracker-para-o-fulcrum-bom-o-suficiente/ | completo | Atemporal (gestão) / ferramenta obsoleta |
| 2016-10-03 | Compartilhando models entre aplicações Rails - Parte 1 | https://akitaonrails.com/2016/10/03/compartilhando-models-entre-aplicacoes-rails-parte-1/ | completo | Datado |
| 2016-10-03 | Compartilhando models entre apps Rails - Parte 2 | https://akitaonrails.com/2016/10/03/compartilhando-models-entre-apps-rails-parte-2/ | completo | Superado |
| 2016-11-16 | 3 Meses de GitLab. A Era do SaaS Híbrido | https://akitaonrails.com/2016/11/16/3-meses-de-gitlab-a-era-do-saas-hibrido/ | completo | Datado |
| 2016-12-06 | Coherence e ExAdmin - Devise e ActiveAdmin para Phoenix | https://akitaonrails.com/2016/12/06/coherence-e-exadmin-devise-e-activeadmin-para-phoenix/ | completo | Superado |
| 2017-01-17 | Otimizando o Linux para Computadores Lentos | https://akitaonrails.com/2017/01/17/otimizando-o-linux-para-computadores-lentos/ | completo | Datado |
| 2017-05-14 | Guilda de Programadores - Religião e Esportes | https://akitaonrails.com/2017/05/14/guilda-de-programadores-religiao-e-esportes/ | completo | Atemporal |
| 2017-06-16 | Ex Manga Downloadr - Parte 7 | https://akitaonrails.com/2017/06/16/ex-manga-downloadr-parte-7-lidando-com-grandes-colecoes/ | completo | Atual |
| 2017-06-22 | A Economia do Desenvolvimento de Software | https://akitaonrails.com/2017/06/22/a-economia-do-desenvolvimento-de-software/ | completo | Atemporal |
| 2017-06-26 | Estimativas São Promessas - Uma Metáfora Melhor | https://akitaonrails.com/2017/06/26/estimativas-sao-promessas-uma-metafora-melhor/ | completo | Atemporal |
| 2017-08-03 | Por que Falar Mal do Ruby on Rails é Simplesmente Preguiça | https://akitaonrails.com/2017/08/03/por-que-falar-mal-do-ruby-on-rails-e-simplesmente-preguica/ | completo | Histórico |
| 2017-09-20 | Windows Subsystem for Linux é Bom, Mas Ainda Não Suficiente | https://akitaonrails.com/2017/09/20/windows-subsystem-for-linux-e-bom-mas-ainda-nao-suficiente/ | completo | Superado |
| 2017-10-27 | Como Não Zerar sua Cota de Desenvolvimento no Pusher | https://akitaonrails.com/2017/10/27/como-nao-zerar-sua-cota-de-desenvolvimento-no-pusher/ | completo | Datado (princípio atemporal) |
| 2017-10-31 | Iniciante: Longa Vida ao PhantomJS | https://akitaonrails.com/2017/10/31/iniciante-longa-vida-ao-phantomjs-vamos-usar-chrome-headless-agora/ | curto | Obsoleto |
| 2018-04-28 | SmallTips: Rodando o GitLab CI Runner Localmente | https://akitaonrails.com/2018/04/28/smalltips-rodando-o-gitlab-ci-runner-localmente/ | curto | Datado |
| 2018-09-18 | [Akitando] #11 - Projetos: Aprendendo a Priorizar | https://akitaonrails.com/2018/09/18/akitando-11-projetos-aprendendo-a-priorizar/ | completo | Atemporal |
| 2018-11-01 | [Akitando] #23 - The MM-M | https://akitaonrails.com/2018/11/01/akitando-23-the-mm-m-o-melhor-livro-de-software/ | completo | Atemporal |
| 2018-11-06 | [Akitando] #24 - Sua Linguagem É Especial? Parte 1 | https://akitaonrails.com/2018/11/06/akitando-24-sua-linguagem-e-especial-parte-1-em-2001/ | completo | Atemporal |
| 2018-11-08 | [Akitando] #25 - Sua Linguagem É Especial? Parte 2 | https://akitaonrails.com/2018/11/08/akitando-25-sua-linguagem-e-especial-parte-2-em-2001/ | completo | Atemporal |
| 2018-12-26 | [Akitando] #34 - Conhecendo a SAP | https://akitaonrails.com/2018/12/26/akitando-34-voce-nao-sabe-nada-de-enterprise-conhecendo-a-sap/ | completo | Atemporal (lições) / Histórico (mercado) |
| 2019-02-06 | [Akitando] #38 - Conhecimentos Básicos | https://akitaonrails.com/2019/02/06/akitando-38-conhecimentos-basicos-para-iniciantes-em-programacao-serie-comecando-aos-40/ | completo | Atemporal |
| 2019-02-20 | [Akitando] #40 - Back-End (Parte 1) | https://akitaonrails.com/2019/02/20/akitando-40-entendendo-back-end-para-iniciantes-em-programacao-parte-1-serie-comecando-aos-40/ | completo | Atemporal |
| 2019-02-27 | [Akitando] #41 - Back-End (Parte 2) | https://akitaonrails.com/2019/02/27/akitando-41-entendendo-back-end-para-iniciantes-em-programacao-parte-2-serie-comecando-aos-40/ | completo | Atemporal |
| 2019-04-24 | [Akitando] #49 - Devo usar NOSQL? | https://akitaonrails.com/2019/04/24/akitando-49-devo-usar-nosql-endgame-para-iniciantes-em-programacao-serie-comecando-aos-40/ | completo | Atemporal |
| 2019-06-18 | [Akitando] #51 - Esqueça Metodologias "Ágeis" | https://akitaonrails.com/2019/06/18/akitando-51-esqueca-metodologias-ageis-rated-r/ | completo | Atemporal |
| 2019-07-16 | [Akitando] #55 - Resolução de Problemas | https://akitaonrails.com/2019/07/16/akitando-55-refletindo-sobre-resolucao-de-problemas-o-bug-do-premiere/ | completo | Atemporal |
| 2019-07-31 | [Akitando] #57 - Guia de Organizações / Modelo Spotify | https://akitaonrails.com/2019/07/31/akitando-57-o-guia-definitivo-de-organizacoes-desconstruindo-o-modelo-spotify-rated-r/ | completo | Atemporal |
| 2019-10-16 | [Akitando] #64 - Começando na Carreira de TI | https://akitaonrails.com/2019/10/16/akitando-64-comecando-na-carreira-de-ti-faculdade-niveis-de-experiencia/ | completo | Atemporal |
| 2020-02-12 | [Akitando] #71 - Usando Git Direito | https://akitaonrails.com/2020/02/12/akitando-71-usando-git-direito-limpando-seus-commits/ | completo | Atual |
| 2020-02-19 | [Akitando] #72 - Programação NÃO É Fácil | https://akitaonrails.com/2020/02/19/akitando-72-rant-programacao-nao-e-facil/ | completo | Atemporal |
| 2020-04-01 | [Akitando] #76 - Aprendendo a Aprender | https://akitaonrails.com/2020/04/01/akitando-76-guia-definitivo-de-aprendendo-a-aprender-a-maior-bronca-da-sua-vida-rated-r/ | completo | Atemporal |
| 2020-05-07 | O Modelo do Imperial College sobre a COVID-19 pode estar ERRADO | https://akitaonrails.com/2020/05/07/o-modelo-do-imperial-college-sobre-a-covid-19-pode-estar-errado/ | completo | Atemporal (lições) / caso Histórico e controverso |
| 2020-12-08 | [Akitando] #88 - Selo de Segurança é Marketing | https://akitaonrails.com/2020/12/08/akitando-88-rant-selo-de-seguranca-e-marketing-entendendo-o-fator-humano/ | completo | Atemporal |
| 2021-02-11 | [Akitando] #92 - RANT de 200K! Upgrade do meu PC | https://akitaonrails.com/2021/02/11/akitando-92-rant-de-200k-upgrade-do-meu-pc/ | curto | Datado/Pessoal |
| 2021-09-28 | [Akitando] #104 - Empreendendo com Software do Jeito Errado | https://akitaonrails.com/2021/09/28/akitando-104-rant-empreendendo-com-software-do-jeito-errado/ | completo | Atemporal |
| 2021-10-11 | [Akitando] #106 - Recomendação de Livros / Design Emergente | https://akitaonrails.com/2021/10/11/akitando-106-recomendacao-de-livros-introducao-a-design-emergente/ | completo | Atemporal |
| 2021-10-21 | Examinando o Vazamento do Twitch | https://akitaonrails.com/2021/10/21/examinando-o-vazamento-do-twitch/ | completo | Atemporal (lições) |
