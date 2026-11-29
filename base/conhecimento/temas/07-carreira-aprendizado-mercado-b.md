# Tema 07-B · Carreira, aprendizado, mercado, produto e negócio

Lote: `lotes/07-carreira-aprendizado-mercado-b.json` · 12 posts (2019-2024) · cartões em `../posts/`.
Marcação: [A] o Akita diz · [D] deduzido · [C] complemento, não é do Akita.

Cartões (abreviação usada abaixo → arquivo):
- **#69** → `posts/2019-12-11-akitando-69-respondendo-suas-perguntas-sobre-carreira-via-in.md`
- **#75** → `posts/2020-03-24-akitando-75-o-que-vem-depois-do-covid-19.md`
- **#77** → `posts/2020-04-15-akitando-77-a-covid-19-matou-minha-startup-entendendo-cripto.md`
- **#82** → `posts/2020-08-13-akitando-82-os-rumores-da-minha-morte-foram-exageradas.md` (curto)
- **#85** → `posts/2020-10-09-akitando-85-monetizar-bloquear-ads-o-que-fazer.md` (curto)
- **#90** → `posts/2021-01-06-akitando-90-o-que-os-cursos-nao-te-ensinam-sobre-mercados.md`
- **#100** → `posts/2021-06-22-akitando-100-mercado-financeiro-pos-pandemia-a-tempestade-pe.md`
- **#109** → `posts/2021-11-12-akitando-109-programa-de-trainee-codeminer-42-sua-primeira-o.md`
- **#111** → `posts/2021-12-20-akitando-111-rant-media-salarial-nao-existe-entendendo-power.md`
- **#132** → `posts/2022-11-22-akitando-132-rant-a-bolha-de-startups-estourou.md`
- **#138** → `posts/2023-02-14-akitando-138-meu-comeco-de-carreira-durante-a-bolha-1997-a-2.md`
- **Alcance** → `posts/2024-12-14-refletindo-sobre-alcance-de-redes-sociais-dff9d8fb-b54f-47f8.md`

## 1. Mapa do tema

| Subtema | Posts |
|---|---|
| Como aprender (prática, código alheio, documentação, inglês, aprender a aprender) | #69, #90, #109, #138 |
| Primeiro emprego, júnior/sênior, mentoria, trainee | #69, #77, #109, #138 |
| Montar e gerir equipe (time misto, autonomia, seleção, sem gerente intermediário) | #109, #77 |
| Produto: construir, arquitetura enxuta, reescrever, segurança, encerrar | #77, #138 |
| Negócio: caixa, custo perdido, eficiência, crescer sem ganância, marketing | #69, #75, #77, #132 |
| Avaliar empresas e startups (fluxo de caixa livre, VC, IPO, SPAC, "engordar o porco") | #75, #100, #132 |
| Economia e ciclos de mercado (juros, inflação, bolhas 2001/2008/2022) | #75, #77, #100, #132, #138 |
| Estatística aplicada (exponencial, power law, média enganosa) | #75, #90, #111 |
| Comunicação, conteúdo, métricas de audiência | #82, #85, Alcance |
| Cripto e custódia | #77, #132 |
| Relato pessoal / meta-canal | #82, #85, #138 |

## 2. Princípios recorrentes

1. **Oferta e procura governa tudo**: salário, preço, valor do profissional. Quanto mais gente sabe algo, menos vale; o que dói aprender vale mais. (#69, #75, #90, #111, #132)
2. **Prática > teoria e cursos**: cursos e livros são "rodinhas"/dicionário; aprende-se lendo e redigitando código real, com documentação oficial em inglês. (#69, #90, #109, #138)
3. **Não se apegue a ferramenta**: tecnologia não é time de futebol; defina-se por resolver problemas; a ferramenta de hoje não será a de daqui a 10 anos. (#69, #90, #138)
4. **Caixa é rei; nunca gaste mais do que ganha**: fluxo de caixa livre é a métrica central de empresa e de decisão; corte o não essencial cedo; custo perdido não conta. (#75, #77, #100, #132)
5. **Desconfie de valuation, gurus e discurso bonito**: valor é o que alguém paga; sucesso de guru é sorte de ciclo; fundador "salvador" com números vagos é alerta. (#75, #100, #132)
6. **Mercados são cíclicos e não lineares**: bolhas estouram (2001, 2008, 2022); quem tem base sólida atravessa; não tente adivinhar a data. (#75, #90, #111, #132, #138)
7. **Júnior precisa de sênior ao lado**: time misto, revisão de código, tarefa mundana para o júnior; sênior que não mentora não é sênior. (#69, #77, #109)
8. **Simples primeiro, reescreva se der certo**: não construa a arquitetura do gigante no dia 1. (#77, #138)
9. **Marketing custa mais que o produto**; qualidade técnica sozinha não gera crescimento. (#69, #77, Alcance)
10. **Honestidade e responsabilidade**: dizer "não" na hora certa, devolver o dinheiro dos clientes, não falsificar métricas, não prometer mais do que entrega. (#69, #77, #138)
11. **Não terceirize decisões**: ele se recusa a dizer o que cada um deve fazer; dá dados e raciocínio. (#75, #111, #138)

## 3. Heurísticas de decisão (Se o PM pedir X → o Akita tende a Y)

### Produto e arquitetura
- **"Já faz pronto para milhões de usuários"** → construir para a escala atual; se der certo, reescrever parte ou tudo é inevitável; "fazer certo da primeira vez" é gastar demais e errar. (#77)
- **"Vamos começar do zero"** quando existe open source parecido → usar o open source como esqueleto e reescrever o que é crítico; nunca usar "do jeito que está" em sistema sensível. (#77)
- **Sistema que guarda dinheiro ou dado sensível** → web pública isolada da parte sensível, comunicação por filas/daemons, reservas em "carteira fria" com aprovação de 2+ pessoas, auditoria externa antes de lançar. (#77)
- **"Reescrever o legado" com prazo curto** → avaliar primeiro ajustar o existente (lição do Y2K: ele reescreveu em 6 meses e sofreu). (#138)
- **Migrar dados** → engenharia reversa do formato antigo, limpeza, conferência por SQL; dado financeiro tem tolerância zero. (#138)
- **Operação em lote irreversível** (cobrança, e-mail em massa, publicação) → revisar, testar com amostra, parar ao menor sinal de bug. (#138)
- **Gravar datas** → formato completo, nunca abreviar para economizar espaço. (#138)
- **Busca por texto em base grande** → não usar `LIKE '%x%'`; usar índice de busca adequado. (#90)
- **Senhas** → nunca em texto aberto, nunca credencial no frontend; "enviar senha esquecida por e-mail" = sistema inseguro. (#90)
- **Framework "oficial" se comportando mal** → medir com teste de estresse e levar a evidência a quem decide. (#90)
- **Sistema que só um dev sabe mexer** → é defeito; rotacionar pessoas é teste de saúde. (#77)
- **Métrica de produto com cauda longa** (uso por cliente, receita por usuário) → não confiar na média; olhar ranking, mediana, percentis. (#111 [A base · C método])

### Gestão e equipe
- **"Me vê 5 seniores"** → time misto; seniores orientando juniores entrega mais e se repõe. (#109)
- **"Só juniores, para economizar"** → vai sair um puxadinho; nem oito nem oitenta. (#109)
- **Contratar/escolher fornecedor** → preferir quem forma e acompanha pessoas a body-shop que aloca por hora. (#109)
- **Avaliar candidato** → teste de código avaliado às cegas; buscar esforço honesto. (#109)
- **Estrutura** → sem gerente intermediário; dev fala direto com o dono do produto e questiona se a tarefa é a melhor solução; autonomia com tolerância zero a mau-caratismo. (#109)
- **Prazo apertado** → ser honesto e dizer "não" quando não dá; varar noite é sinal de promessa mal feita. (#69, #138)
- **Criticar código herdado** → não mandar textão a todos; provavelmente já sabem e já estão consertando. (#138)
- **Ritmo de trabalho** → sustentável; burnout é motivo para reavaliar, não heroísmo. (#82)

### Negócio e dinheiro
- **Demanda explodiu, vamos contratar/comprar concorrente** → crescer só o sustentável; ele recusou dobrar a Codeminer em 2020-21 e não precisou demitir em 2022. (#132)
- **Caixa apertado** → cortar primeiro o experimental e o não essencial; fazer caixa é prioridade número um; o já gasto é custo perdido. (#75, #77)
- **Produto paralelo dá prejuízo** → fechar rápido se não é essencial à sobrevivência do negócio principal; encerrar com honestidade (avisar todos, devolver tudo). (#77)
- **Orçamento de lançamento** → reservar mais para marketing do que para desenvolvimento (ordens de grandeza). (#69, #77)
- **Primeiros usuários de marketplace/plataforma** → nunca falsificar números; crescer organicamente ou pagar liquidez real. (#77)
- **Avaliar empresa (parceiro, cliente, empregador)** → receita, fluxo de caixa livre, remuneração em ações vs. caixa, ações em circulação, dividendos/recompra, P&D contínuo. (#132)
- **Startup com roadmap bonito e contratando muito** → suspeitar de "engordar o porco"; perguntar sobre lucro. (#100)
- **Comunicado só com "investimento", funcionários e market share** → alerta: falta a palavra lucro. (#100)
- **Entrar numa onda por FOMO** → estudar antes, nunca seguir guru, nunca usar margem/opções sem saber. (#100)
- **Gasto grande em pico de preços** → adiar; evitar financiamento longo. (#75, #100)
- **Planejar projeções** → pensar em juros compostos/exponencial e na assimetria (cair 50% exige subir 100%). (#75, #90, #132)

### Comunicação e divulgação
- **Divulgar o produto** → conteúdo com novidade, ensinamento ou opinião fundamentada; nada de post institucional neutro. (Alcance)
- **Pagar impulsionamento** → só se o orgânico já engaja. (Alcance)
- **Métrica de sucesso** → retenção/engajamento (horas assistidas, comentários, perguntas), não seguidores ou views. (#82, #85, Alcance)
- **Equipamento/ferramenta melhor antes do conteúdo** → não; conteúdo primeiro. (#82, #85)

### Carreira e estudo (para o PM-estudante)
- **"Qual linguagem/curso?"** → qualquer uma, a que dá emprego na região; depois outras; documentação oficial em inglês e projetos no GitHub. (#69, #90)
- **"Projeto pessoal do zero para aprender"** → antes, estudar e redigitar projetos prontos. (#69)
- **"Empreender um SaaS enquanto aprendo"** → não empreender cedo; ganhar calo e rede de confiança primeiro. (#69)
- **"Faculdade vale?"** → em mercado concorrido, faculdade sólida + inglês > curso curto; matemática economiza anos. (#90, #132)
- **"Front ou back?"** → ser programador completo; em crise, full-stack é valorizado. (#69, #132)
- **"Estudar e trabalhar ao mesmo tempo?"** → a maioria não consegue fazer as duas coisas bem; uma de cada vez. (#109)
- **"Salário médio de X"** → média não guia carreira; valor é oferta, procura e negociação. (#111)

## 4. Tecnologias (recomenda / evita, com datas)

| Item | Posição | Data | Fonte |
|---|---|---|---|
| Documentação oficial e Stack Overflow em inglês | Recomenda | 2019, 2023 | #69, #138 |
| Python como primeira linguagem | Recomenda ("uma das mais simples") | 2019 | #69 |
| Java/C# como base | Recomenda saber um pouco | 2019 | #69 |
| Pilha JS 2019 (React, Redux, Webpack, Gatsby, Mocha) | "Mínimo" na época | 2019 | #69 (datado) |
| Elasticsearch para busca em volume (vs. `LIKE`) | Recomenda | 2020 | #90 |
| Kubernetes no Google Cloud, clusters isolados, filas | Usou na OmniTrade | 2017-2018 | #77 |
| Peatio (open source de exchange) | Só como esqueleto | 2017 | #77 |
| Custodiante (BitGo) / market maker | Se não domina / se precisa de liquidez | 2017-2020 | #77 |
| Carteira própria de cripto ("not your keys") | Recomenda | 2020, 2022 | #77, #132 |
| SPACs, Softbank, gurus de investimento | Evita | 2021-2022 | #100, #132 |
| Opções, margem, day trade para amador | Evita | 2020-2021 | #75, #100 |
| Pi-hole + extensão de bloqueio de anúncios | Usa | 2020 | #85 |
| TradingView, Qualtrim (análise fundamentalista) | Usa | 2022 | #132 |
| Director/Flash, ASP clássico, Clipper | Histórico | 1996-2001 | #138 |

## 5. Evolução das opiniões

- **Bolha de startups (2019 → 2022):** em 2019 previu correção para 2020-21; em mar/2020 achou que a COVID mataria valuations (#75); em 2021 viu a "tempestade perfeita" de dinheiro fácil (#100); em 2022 declarou o estouro e explicou que a pandemia tinha adiado o crash (#132). A tese se manteve; o timing mudou duas vezes.
- **Mercado de trabalho para devs:** 2019 "escassez de seniores" (#69) → 2020 "crise vai filtrar medíocres" (#75) → 2021 "nunca vi tanta demanda em 10 anos" (#100) → 2022 "acabou a mamata, cancele cursos, vá para faculdade" (#132).
- **Monetização do canal:** até 2020 não monetizava para manter independência; em out/2020 ligou a monetização (o YouTube já mostrava anúncios) e passou a doar 100% (#85).
- **Estratégia de conteúdo:** 2020 defendia vídeos atemporais, independentes de época, e dizia que clickbait atrai o pior público (#82, #85); em 2024 defende comentar o assunto do dia ("o assunto de hoje só vale hoje"), usar alguma isca e aceitar polêmica (Alcance). Mudança de plataforma (vídeo longo → posts em redes) e de objetivo (alcance).
- **Previsões de crise:** em #100 ele afirma que, "tirando poucos pontos que errei" (cita a cloroquina), tudo caminhou como falou em #75.

## 6. Contradições e tensões

- **Atemporal vs. atualidade:** #85 elogia conteúdo que vale a qualquer momento; Alcance diz que tema da semana passada já morreu. Conciliação [D]: conteúdo educativo de fundo (atemporal) + comentários rápidos (alcance) servem objetivos diferentes.
- **Clickbait:** #85 "clickbait afasta gente inteligente e atrai haters"; Alcance "precisa de algum nível de clickbait". Conciliação [D]: isca só funciona se o conteúdo entrega.
- **Home office:** #109 diz que é muito prejudicial para iniciantes; #111 sugere a quem está em cidade pequena trabalhar remoto. Conciliação [D]: remoto serve para quem já tem experiência.
- **"Não comece projeto do zero" (#69) vs. ele mesmo** começando OmniTrade e projetos do zero (#77, #138): a regra é para quem não tem experiência.
- **Culpa individual vs. contexto:** #111 e #138 dizem que a estagnação é culpa da própria pessoa; #69 e #111 reconhecem região, renda, ciclos e leis como fatores. Use a responsabilidade individual como motivação, não como diagnóstico completo [C].
- **Faculdade:** ele não se formou e diz que não é obrigatória (#90); em #132 manda "ir para uma faculdade de verdade". O contexto mudou (mercado concorrido em 2022).
- **Empreender:** "não empreenda cedo" (#69), mas ele valoriza quem arrisca ("de mil lixos sai uma Apple", #100). Arriscar é legítimo para quem pode perder.

## 7. O que está datado (e o substituto)

| Ideia | Por que não vale em 2026 | Substituto |
|---|---|---|
| Bolsa só volta em 4-5 anos (#75) | Voltou em meses | Lição: direção ≠ data |
| Hidroxicloroquina como tratamento (#75) | Estudos mostraram que não funciona | Seguir consenso médico |
| Netflix pode quebrar (#75) | Ficou lucrativa | Avaliar pelo fluxo de caixa atual |
| Hiperinflação americana (#100) | Houve inflação alta (~9% em 2022) e alta de juros | Inflação alta ≠ hiperinflação |
| Segunda perna de crash como em 2001 (#132) | Boom de IA puxou big techs em 2023-2024 | O mercado de trabalho de devs seguiu fraco, como ele disse |
| Pilha JS 2019 (#69) | Redux/Webpack/Gatsby/Mocha perderam espaço | TypeScript, Vite, Next.js, Vitest/Playwright [C, conferir] |
| YouTube Vanced (#85) | Encerrado em 2022 | — |
| Heroku grátis (#69) | Plano grátis acabou em 2022 | Outras PaaS [C] |
| APIs bancárias ruins (#77) | Pix e Open Finance mudaram o cenário no Brasil | — |
| "Redigitar código à mão" como principal treino (#69) | Em 2026 o risco é aceitar código de IA sem entender | Ler, reescrever e entender cada linha que a IA gera [C] |

## 8. Índice

| Data | Título | URL | Cartão | Situação |
|---|---|---|---|---|
| 2019-12-11 | [Akitando] #69 - Respondendo suas Perguntas sobre Carreira | https://akitaonrails.com/2019/12/11/akitando-69-respondendo-suas-perguntas-sobre-carreira-via-instagram/ | completo | Atemporal |
| 2020-03-24 | [Akitando] #75 - O que vem DEPOIS do COVID-19? | https://akitaonrails.com/2020/03/24/akitando-75-o-que-vem-depois-do-covid-19/ | completo | Histórico |
| 2020-04-15 | [Akitando] #77 - A COVID-19 matou minha Startup? | https://akitaonrails.com/2020/04/15/akitando-77-a-covid-19-matou-minha-startup-entendendo-criptomoedas/ | completo | Atemporal (gestão/produto); conjuntura datada |
| 2020-08-13 | [Akitando] #82 - "Os Rumores da Minha Morte foram Exageradas" | https://akitaonrails.com/2020/08/13/akitando-82-os-rumores-da-minha-morte-foram-exageradas/ | curto | Pessoal |
| 2020-10-09 | [Akitando] #85 - Monetizar? Bloquear ADs? | https://akitaonrails.com/2020/10/09/akitando-85-monetizar-bloquear-ads-o-que-fazer/ | curto | Histórico |
| 2021-01-06 | [Akitando] #90 - O que os Cursos NÃO te Ensinam sobre Mercados | https://akitaonrails.com/2021/01/06/akitando-90-o-que-os-cursos-nao-te-ensinam-sobre-mercados/ | completo | Atemporal |
| 2021-06-22 | [Akitando] #100 - Mercado Financeiro Pós-Pandemia | https://akitaonrails.com/2021/06/22/akitando-100-mercado-financeiro-pos-pandemia-a-tempestade-perfeita/ | completo | Histórico |
| 2021-11-12 | [Akitando] #109 - Programa de Trainee CodeMiner 42 | https://akitaonrails.com/2021/11/12/akitando-109-programa-de-trainee-codeminer-42-sua-primeira-oportunidade/ | completo | Atemporal (gestão) |
| 2021-12-20 | [Akitando] #111 - Média Salarial NÃO Existe | https://akitaonrails.com/2021/12/20/akitando-111-rant-media-salarial-nao-existe-entendendo-power-laws/ | completo | Atemporal |
| 2022-11-22 | [Akitando] #132 - A Bolha de Startups Estourou? | https://akitaonrails.com/2022/11/22/akitando-132-rant-a-bolha-de-startups-estourou/ | completo | Atemporal (método); conjuntura histórica |
| 2023-02-14 | [Akitando] #138 - Meu Começo de Carreira Durante a Bolha | https://akitaonrails.com/2023/02/14/akitando-138-meu-comeco-de-carreira-durante-a-bolha-1997-a-2002-bug-do-milenio-crash/ | completo | Atemporal |
| 2024-12-14 | Refletindo Sobre Alcance de Redes Sociais | https://akitaonrails.com/2024/12/14/refletindo-sobre-alcance-de-redes-sociais-dff9d8fb-b54f-47f8-a013-4e37a54687e3/ | completo | Atual |
