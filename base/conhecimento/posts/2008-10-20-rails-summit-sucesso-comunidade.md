# Rails Summit: Sucesso = Comunidade

- **Fonte:** https://akitaonrails.com/2008/10/20/rails-summit-sucesso-comunidade/
- **Data:** 20/10/2008 · **Tipo:** ensaio (retrospectiva de evento)
- **Situação em 2026:** Atemporal · o evento é histórico, mas a retrospectiva traz valores que ele mantém: programador poliglota, evangelizar sem dogma, pragmatismo e planejamento que aceita o imprevisto.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O sucesso do Rails Summit 2008 (500+ pessoas, feito em 4 meses) veio da comunidade, não da infraestrutura; os melhores programadores são poliglotas e um evangelizador responsável nunca diz "Java é uma porcaria, use Ruby".

## Quando a LLM deve consultar este cartão
- O PM pergunta se deve escolher a stack "da moda" ou a que a equipe já domina.
- Planejar um lançamento, evento ou entrega com prazo curto e muitos riscos.
- Decidir se o projeto pode usar mais de uma linguagem.
- Entender a postura do Akita sobre dogma tecnológico e retrospectivas honestas.

## Regras práticas
1. Quando o prazo é curto e a equipe só domina uma tecnologia, use a que a equipe sabe: o site do evento saiu em ASP.NET porque não havia programador Rails disponível. Seja pragmático. [A]
2. Não aposte em planejamento detalhado antecipado (Big Design Up Front); o importante é como você responde ao inesperado. [A]
3. Para pontos de alto risco, tenha redundância: link dedicado para palestras remotas, gerador a diesel (que salvou o segundo dia), teste na véspera. A precaução se paga. [A]
4. Mesmo testando na véspera, tenha um plano B na hora (o Chad emprestou o notebook quando o iChat falhou). [A]
5. Ao depurar algo que "deveria funcionar", procure o detalhe simples: após horas recompilando JRuby e trocando JDKs, o problema era um symlink faltando. [A]
6. Faça retrospectiva pública e honesta: liste o que deu errado (site, tradução, gravação perdida) e peça desculpas sem rodeio. [A prática · D regra]
7. Aprenda outras linguagens além da favorita: "O melhor Javeiro será aquele que souber Ruby, Python, Erlang". Quem só sabe uma e acha que ela resolve tudo será mau codificador. [A]
8. Ao defender uma tecnologia, mostre como o jeito de pensar ajuda mesmo quem não vai usá-la; não ataque as outras. [A]
9. Slides de palestra técnica devem ilustrar, não ser lidos; quem lê slide é "o pior tipo". [A]
10. Para ficar bom em falar em público, pratique várias vezes antes do evento grande (ele fez palestras em faculdades durante um mês). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Os melhores programadores são poliglotas | Conhecer várias linguagens tira da "gaiola" | 2008 | Sim, tema recorrente |
| Evangelizar não é dogmatizar | Dogma descreve ignorância; quer gente que pensa por si | 2008 | Sim; ele admite ter sido irresponsável antes |
| A JVM é excelente; o problema é tratar Java como a única linguagem | "Java mindset", WORA, crítica do Spolsky às JavaSchools | 2008 | Sim em essência [D] |
| Pessoas boas escolhem Ruby, não o contrário | Comunidade formada por experientes vindos de Java, PHP | 2008 | Histórico |
| Evento de tecnologia tem obrigação de ter Wi-Fi e tomadas | Evento sem interação é evento de vendas | 2008 | Sim |
| Comunidade boa é auto-organizada, sem hierarquia | Igual a open source e à filosofia ágil | 2008 | Valor permanente |
| Qualidade das pessoas importa mais que quantidade | Atrair e formar gente excelente | 2008 | Sim |
| Não se considera bom programador | Cita vários brasileiros melhores que ele | 2008 | Postura de humildade técnica [D] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Git / GitHub | Versionamento e colaboração por fork | Sempre | — | Todos | Padrão absoluto [C] |
| ASP.NET | Site do evento, feito pela equipe existente | Quando a equipe domina | — | Windows (na época) | .NET hoje é multiplataforma [C] |
| JRuby | Ruby na JVM | Integração com Java | — | JVM | Ativo |
| iChat / Skype | Vídeo e compartilhamento de tela remoto | — | — | macOS | Ambos descontinuados; hoje Zoom/Meet/Teams [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para trocar a stack da equipe para algo novo num prazo curto, ele usaria a stack que a equipe já domina e deixaria a novidade para depois. [A/D]
- Se o PM quiser um plano de projeto com todos os detalhes fechados de antemão, ele faria um plano enxuto, com redundância nos pontos de risco e espaço para reagir. [A/D]
- Se o PM perguntar "qual linguagem eu devo aprender?", ele diria: mais de uma, para pensar diferente. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** pragmatismo de stack, redundância em pontos críticos e honestidade na retrospectiva.
- **Concordo em parte:** "pessoas boas escolhem Ruby" tem viés de seleção de early adopters; vale para qualquer comunidade nova, não é mérito da linguagem. [C]
- **Discordo / alternativa:** a brincadeira coletiva com fotos de funcionárias ("Morena open source") seria hoje vista como assédio em evento; política de conduta é obrigatória em eventos modernos. [C]

## Termos explicados para o PM
- **Big Design Up Front (BDUF):** desenhar o sistema inteiro antes de começar a construir.
- **Poliglota (programação):** quem programa bem em várias linguagens.
- **Early adopters / early majority:** primeiros a adotar uma tecnologia / a primeira grande onda que vem depois.
- **Symlink:** atalho de arquivo no Linux/macOS.

## Ligações
- Largada para o Maior Evento de Rails da América Latina!: https://akitaonrails.com/2008/08/01/largada-para-o-maior-evento-de-rails-da-am-rica-latina/
- [Rails Summit 2009] Retrospectiva: https://akitaonrails.com/2009/10/17/rails-summit-2009-retrospectiva/
