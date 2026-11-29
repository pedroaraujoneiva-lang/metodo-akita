# [Off-Topic] Comentando o Marco Civil Aprovado

- **Fonte:** https://akitaonrails.com/2014/03/30/off-topic-comentando-o-marco-civil-aprovado/
- **Data:** 30/03/2014 · **Tipo:** ensaio (comentário artigo por artigo do texto aprovado na Câmara)
- **Situação em 2026:** Datado · o Marco Civil (Lei 12.965/2014) está em vigor, mas a proteção de dados passou a ser regida pela LGPD (2018) e o STF revisou a responsabilidade das plataformas do art. 19 em 2025; os comentários são opinião política do autor.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O Akita aceita a neutralidade de rede como princípio, mas critica o resto do Marco Civil por criar órgãos reguladores e custos e por legalizar o acesso do Estado a registros dos usuários mediante ordem judicial; ele recomenda ler a lei antes de opinar.

## Quando a LLM deve consultar este cartão
- Projeto web no Brasil que guarda logs de acesso, dados pessoais ou conteúdo gerado por usuários (comentários, uploads).
- O PM pergunta "quanto tempo preciso guardar logs?" ou "respondo pelo que o usuário posta?".
- Explicar neutralidade de rede.
- **Não** use este cartão para tomar posição política em nome do PM.

## Regras práticas
1. Leia o texto da lei antes de opinar ou decidir; a maioria comenta sem ter lido. [A]
2. Provedor de aplicação (empresa com fins econômicos) deve guardar registros de acesso (data, hora, IP) por 6 meses, em sigilo e ambiente seguro (art. 15). [A texto citado] Planeje logs com retenção e controle de acesso desde o início. [D]
3. Provedor de conexão guarda registros de conexão por 1 ano e não pode guardar registros de acesso a aplicações (arts. 13 e 14). [A texto citado]
4. Dados pessoais só podem ser usados para a finalidade informada, com consentimento destacado das outras cláusulas, e devem ser excluídos ao fim da relação se o usuário pedir (art. 7º). [A texto citado] Hoje isso é detalhado pela LGPD; siga a LGPD. [C]
5. Registros só são entregues a terceiros com ordem judicial; dados cadastrais (qualificação, filiação, endereço) podem ser requisitados por autoridade administrativa competente (art. 10). [A texto citado]
6. Para conteúdo de terceiros (comentários), o texto aprovado só responsabilizava a aplicação se ela não removesse após ordem judicial específica (art. 19); para nudez íntima não autorizada, basta notificação do participante (art. 21). [A texto citado] Em 2025 o STF ampliou as hipóteses de responsabilidade; confira o estado atual antes de desenhar moderação. [C]
7. IP não identifica uma pessoa com segurança; não trate IP como identidade. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Neutralidade de rede é princípio válido | Isonomia no tráfego | 2014 | Opinião; a neutralidade segue na lei [C] |
| Neutralidade deveria ser tratada pelo Direito do Consumidor | Não precisa de lei nova | 2014 | Opinião política |
| A lei "quebra a privacidade por lei" e dá ao governo o monopólio da quebra | Tudo termina em "salvo ordem judicial" | Pós-Snowden | Opinião; contexto mudou com a LGPD [C] |
| Termos vagos ("finalidade social", "boas práticas") geram órgãos reguladores e burocracia | Quem interpreta tem o poder | 2014 | Opinião política (viés liberal) |
| Garantir acesso/inovação não é papel do Estado | Todo direito não fundamental custa a alguém | 2014 | Opinião política |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Registros de acesso (logs com IP e horário) | Cumprir o art. 15 | Toda aplicação comercial no Brasil | Guardar além do necessário sem base legal (LGPD) [C] | Servidor | Atual |
| Traffic shaping | Provedor priorizar/degradar tráfego | — | Vedado pela neutralidade, salvo exceções técnicas/emergência | Rede | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar sobre uma regra legal, ele leria o texto original antes de aceitar a interpretação de terceiros. [A]
- Se o PM pedir para coletar dados "por garantia", a lógica da lei (e da LGPD) diz: colete só o necessário para a finalidade declarada. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** ler a fonte primária; tratar IP com cautela; privacidade como requisito de projeto.
- **Concordo em parte:** a previsão de "órgão regulador" se realizou de outra forma: a ANPD foi criada pela LGPD, não pelo Marco Civil. [C]
- **Discordo / alternativa:** as opiniões políticas do post são do autor e não devem orientar decisões técnicas. Para o PM, o que importa é cumprir Marco Civil + LGPD: retenção de logs de 6 meses, consentimento, minimização de dados, canal para pedidos do titular. [C]

## Correções
| No original | Correto |
|---|---|
| Comentário sobre art. 19 diz que o site "não responde criminalmente" | O art. 19 trata de responsabilidade **civil**, não criminal [C] |
| Texto comentado é o da Câmara (25/03/2014) | A lei sancionada é a 12.965 de 23/04/2014; a numeração de artigos mudou um pouco (ex.: guarda de registros no art. 13 e 15 da lei) — confira no texto oficial [C] |

## Termos explicados para o PM
- **Neutralidade de rede:** a operadora deve tratar todo tráfego igual, sem acelerar ou travar sites específicos.
- **Provedor de conexão × provedor de aplicação:** quem te liga à internet (operadora) × quem oferece um serviço nela (seu site/app).
- **Registro de acesso:** anotação de quem (IP) acessou o serviço e quando.
- **LGPD:** Lei Geral de Proteção de Dados (2018), que regula coleta e uso de dados pessoais.

## Ligações
- [Discussão] Como proteger nosso trabalho de provedores de DNS sofrendo ataques DDoS?: https://akitaonrails.com/2016/10/31/discussao-como-proteger-nosso-trabalho-de-provedores-de-dns-sofrendo-ataques-ddos/
