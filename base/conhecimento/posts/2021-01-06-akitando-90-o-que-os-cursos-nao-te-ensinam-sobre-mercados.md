# [Akitando] #90 - O que os Cursos NÃO te Ensinam sobre Mercados

- **Fonte:** https://akitaonrails.com/2021/01/06/akitando-90-o-que-os-cursos-nao-te-ensinam-sobre-mercados/ · vídeo https://www.youtube.com/watch?v=L0hTOY5n9G8
- **Data:** 06/01/2021 · **Tipo:** transcrição Akitando #90 (palestra no #DoWhile da Rocketseat, 15/12/2020)
- **Situação em 2026:** Atemporal · resumo das teses centrais do canal (oferta e procura, matemática, aprender a aprender, ferramenta não é time); a previsão de fim do ciclo de abundância se confirmou em 2022-2023.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Ferramentas envelhecem e mercados têm ciclos; o que segura a carreira é pensamento matemático, fundamentos e a capacidade de aprender sozinho, sem apego a linguagem ou marca.

## Quando a LLM deve consultar este cartão
- O PM pergunta "qual tecnologia aprender/usar para durar" ou mostra apego a uma ferramenta.
- Decidir busca textual em banco (`LIKE`) vs. motor de busca (Elasticsearch etc.).
- Avaliar um framework/fornecedor "oficial" que parece ter vazamento de memória ou defeito; como reportar um problema técnico a quem tem autoridade.
- Qualquer tarefa com senhas, credenciais no frontend, recuperação de senha.
- Calcular juros, rendimentos, propostas salariais, projeções.
- Priorizar entre "mais funcionalidades" e "otimizar o que existe" quando o mercado aperta.

## Regras práticas
1. Antes de aceitar números (rendimento, proposta salarial, projeção), refaça a conta com juros compostos, inflação e taxas. 0,5% ao mês dá ~6% ao ano, não 42%; tirando inflação e taxa, sobra quase nada. [A]
2. Escolha a ferramenta pelo problema: "Python é martelo, JavaScript é chave de fenda". Não defenda tecnologia como time de futebol; zero lealdade a marcas. [A]
3. Quando a situação pedir trocar de ferramenta, troque; defender "time que já perdeu" (o programador de Visual Basic dos anos 90) é sinal de que a ferramenta controla você. [A]
4. Não tente adivinhar a linguagem dos próximos 10 anos; se daqui a 10 anos você usa a mesma ferramenta de hoje, limitou a carreira. [A]
5. Para busca textual em base grande, não use `SELECT ... LIKE '%termo%'` sem pensar: é lento e escala mal; use um motor de busca (ele cita Elastic). [A] Em 2026, para apps pequenos, o full-text search do próprio PostgreSQL ou SQLite FTS5 costuma bastar antes de subir um Elasticsearch. [C]
6. Nunca grave senha de usuário em texto aberto e nunca coloque senha de banco de dados no JavaScript do frontend. Site que "envia sua senha esquecida por e-mail" é inseguro. [A] Use hash lento próprio para senhas (bcrypt/Argon2) e fluxo de redefinição por link temporário. [C]
7. Desconfie de framework "certificado" se o comportamento cheira mal: faça um teste de estresse e meça (ele provou que o framework da BEA/Oracle vazava memória). Leve a evidência a quem decide. [A]
8. Se reportou com evidência e foi ignorado, registre e siga; não é sua responsabilidade forçar. ("Eu avisei.") [A] Para a LLM: avise o PM por escrito, com a medição, e deixe a decisão com ele. [D]
9. Em mercado em queda, o valor muda de "produzir funcionalidade nova" para "otimizar e tirar mais valor do que já existe": mesmo software 2× mais rápido, mesma infraestrutura com 3× mais usuários, menos cliques até o produto. [A]
10. Cursos são rodinhas de bicicleta: úteis no começo, mas tire cedo. Prefira cursos que ensinam a aprender (fundamentos) aos que ensinam ferramentas (validade curta). [A]
11. Aprender = ver o problema, admitir o que falta, buscar sozinho, testar hipóteses, falhar, criticar o próprio erro e repetir. Não é decorar para prova. [A]
12. Fundamentos de computação estão grátis em aulas gravadas de grandes universidades (Stanford, Harvard); exigem ~2 anos de disciplina. [A]
13. Machine learning é, no fundo, estatística e probabilidade (ex.: teorema de Bayes); sem essa base, não dá para escolher a ferramenta certa. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Estamos saindo do ciclo de abundância que começou ~2010 | Oferta de iniciantes vai superar a demanda | Dez/2020 | Sim, confirmou-se com as demissões de 2022-2023 [C] |
| A maioria dos programadores não sabe matemática básica | 30 anos acompanhando devs | 2020 | Opinião; útil como alerta |
| Seu valor é proporcional à produtividade e raciocínio rápido | Oferta e procura | 2020 | Sim |
| Faculdade não é obrigatória, mas os 2 anos de matemática economizaram anos | Experiência pessoal (não se formou) | 2020 | Sim |
| Aprende uma linguagem nova em 1 mês (antes, 1 ano) | Desapego acumulado | 2020 | Sim, como relato |
| Tecnologia não é time de futebol | Ferramenta é ferramenta | 2020 | Sim |
| Aprender tem que doer | O que é fácil todos sabem e vale pouco | 2020 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| `SELECT ... LIKE` (SQL) | Busca textual simples | Base pequena, busca por prefixo | Volume alto, busca "contém" | Qualquer banco | Atemporal |
| Elasticsearch | Busca textual em volume | Alto volume, relevância | App pequeno (overhead operacional) [C] | Servidor | Atual; alternativas: OpenSearch, Meilisearch, Postgres FTS [C] |
| Framework proprietário BEA (WebLogic/Workshop) [C nome provável] | Projeto Atena da Vivo, 2004 | — | Exemplo de "certificado" que vazava memória | Java | Histórico |
| Visual Basic, Delphi, Java (anos 90); PHP, ASP, Flash (2000); Objective-C, Ruby, JS (2010); Python, Flutter, React (2020) | Mostra ciclos de linguagens | — | — | — | Ilustra que tudo muda |
| dBase | Primeira linguagem dele (anos 80) | — | — | — | Obsoleto |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "qual a melhor linguagem?", ele diria que depende do problema e que apego a linguagem é erro. [A]
- Se o PM quiser busca por texto num catálogo grande, ele rejeitaria `LIKE` e pensaria em índice de busca adequado, justificando pela complexidade. [A]
- Se a LLM encontrar senha em texto aberto ou credencial no frontend, deve tratar como defeito grave e corrigir antes de qualquer outra coisa. [A base · D prioridade]
- Se o mercado apertar, ele priorizaria desempenho, qualidade e conversão do produto existente em vez de novas funcionalidades. [A]
- Se uma ferramenta "oficial" se comportar mal, ele mediria com teste de estresse antes de discutir. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** oferta e procura, matemática como base, segurança de senhas, medir antes de acusar, ferramenta não é time.
- **Concordo em parte:** "cursos de tutorial só ensinam copiar e colar". Em 2026 o equivalente é aceitar código de IA sem entender; o remédio é o mesmo (entender por que cada passo existe). [C]
- **Discordo / alternativa:** a matemática pesada (cálculo, álgebra linear) é essencial para quem vai para dados/ML ou sistemas de baixo nível; para o PM, aritmética financeira, estatística básica e noção de complexidade (Big-O) já cobrem a maioria das decisões. [C]

## Correções
| No original | Correto |
|---|---|
| Sete fundos de 0,5% = 3,5% ao mês | Continua 0,5% ao mês sobre o total (errata do vídeo) |
| "apenar a seguir" | apenas a seguir |
| 0,5% ao mês "perto de seis por cento" ao ano | ≈ 6,17% (1,005^12) [C, confere] |

## Termos explicados para o PM
- **Lei da oferta e procura:** quanto mais gente sabe fazer algo, menos esse algo vale.
- **Juros compostos:** juros sobre juros; não se somam taxas mensais.
- **Teste de estresse:** carregar o sistema até o limite para ver onde ele quebra.
- **Vazamento de memória:** programa que pega memória e nunca devolve, até travar.
- **Hash de senha:** transformação de mão única; o sistema compara o resultado sem guardar a senha.

## Ligações
- [Akitando] #69 - Respondendo suas Perguntas sobre Carreira: https://akitaonrails.com/2019/12/11/akitando-69-respondendo-suas-perguntas-sobre-carreira-via-instagram/
- [Akitando] #111 - Média Salarial NÃO Existe: https://akitaonrails.com/2021/12/20/akitando-111-rant-media-salarial-nao-existe-entendendo-power-laws/
- [Akitando] #132 - A Bolha de Startups Estourou?: https://akitaonrails.com/2022/11/22/akitando-132-rant-a-bolha-de-startups-estourou/
