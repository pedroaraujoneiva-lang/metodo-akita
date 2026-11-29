# [Akitando] #138 - Meu Começo de Carreira Durante a Bolha - 1997 a 2002, Bug do Milênio, Crash

- **Fonte:** https://akitaonrails.com/2023/02/14/akitando-138-meu-comeco-de-carreira-durante-a-bolha-1997-a-2002-bug-do-milenio-crash/ · vídeo https://www.youtube.com/watch?v=4_59jz7BOMA
- **Data:** 14/02/2023 · **Tipo:** transcrição Akitando #138 (relato autobiográfico com lições)
- **Situação em 2026:** Atemporal · as tecnologias (Director, ASP, CD-ROM) são históricas, mas as lições (não se definir por ferramenta, networking pelo trabalho, cuidado com dados e operações irreversíveis, Y2K como erro de modelagem) continuam válidas.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Ele atravessou a bolha e o crash de 2001 ileso porque nunca se definiu por uma linguagem: especializou-se em resolver problemas com tecnologia, aprendendo uma plataforma nova por ano, e foi indicado de emprego em emprego por colegas que confiavam no trabalho dele.

## Quando a LLM deve consultar este cartão
- Modelar datas e campos que "economizam espaço" (bug do milênio).
- Decidir entre reescrever um sistema legado do zero ou ajustar o existente sob prazo curto.
- Migrar dados de um sistema antigo (limpeza, conferência, tolerância a erro).
- Antes de rodar operações em lote irreversíveis (envio de e-mails, cobranças, impressão de boletos, publicação).
- O PM se sente perdido com excesso de informação/influencers ou quer "a ferramenta ideal para os próximos 5 anos".
- Chegar num projeto novo e encontrar código ruim (como dar a crítica).

## Regras práticas
1. Não economize bytes em campos de data: o Y2K nasceu de gravar o ano com 2 dígitos ("98 − 90"); em 2000, "00 − 98" quebra. Use ano com 4 dígitos/tipos de data completos. [A] Em 2026: datas ISO 8601 e tipos `date`/`timestamp` do banco; atenção ao "problema de 2038" em timestamps Unix de 32 bits. [C]
2. Problemas de data estouram antes da data: boletos semestrais emitidos em agosto de 1999 já venciam em 2000. Teste o futuro (datas de vencimento, renovação) agora. [A]
3. Sob prazo curto, prefira ajustar o legado a reescrever tudo: ele admite que, se soubesse o trabalho, teria sugerido o plano convencional (recompilar e corrigir datas no Clipper) em vez de reescrever em ASP/SQL Server em 6 meses. [A]
4. Em migração de dados, faça engenharia reversa do formato antigo, limpe registros corrompidos e confira com consultas SQL; em dados financeiros, não pode haver "uma vírgula fora do lugar", porque cada erro vira fila no atendimento. [A]
5. Arquivo de banco compartilhado em rede (DBF/FAT16) corrompe com queda de luz; use servidor de banco de verdade, com transações. [A base · D regra]
6. Antes de uma operação irreversível em lote, pare e revise; ele lembrou de um bug à meia-noite e voltou correndo para parar a impressão dos boletos. [A] Para a LLM: faça um teste com amostra pequena e peça confirmação do PM antes de disparar o lote. [D]
7. Entregas irreversíveis (CD prensado, e hoje app em loja, e-mail em massa, migração) exigem mais rigor do que deploys que se corrigem em minutos. [A base · D exemplos]
8. Não se defina por linguagem ("programador ASP"); defina-se por resolver problemas. Ele aprendeu Delphi, HTML, JS, Flash, ASP, PHP, Perl, SQL Server, MySQL, Apache, Python e depois SAP e Java em 6 anos. [A]
9. Não espere 2-3 anos "para ver se a tecnologia vinga" nem espere existir curso; quando sai algo novo, só há documentação e livro em inglês. [A]
10. Networking verdadeiro é o colega (até o júnior ao lado) confiar no seu trabalho o bastante para te chamar depois; não é cartão de visita nem mensagem engraçadinha no LinkedIn. [A]
11. Ao chegar num projeto e ver código ruim, não mande um "textão" de críticas a todos; provavelmente todos já sabem e alguém já está consertando. [A]
12. Varar noites não é mérito: ele fazia isso porque prometia mais do que conseguia entregar. Hoje diria mais "não". [A]
13. Livro técnico é investimento, não despesa (prática que levou para a Codeminer). [A]
14. Leia os originais (Stroustrup, Ritchie, Minsky) e clássicos com mais de 10 anos, em vez de cópias e podcasts longos de influencers. [A]
15. Crash não acaba com a tecnologia: empresas continuam precisando manter e evoluir sistemas, e as sobreviventes se consolidam (Google e Amazon cresceram na seca de 2002-2008). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Ninguém (nem ele) sabe o que será relevante em 5 anos | Design Patterns, UML, Ágil não eram consenso em 1995 | 2023 | Sim |
| Excesso de informação e opiniões conflitantes atrapalha iniciantes | Ele não tinha influencers e só usava o tempo consigo | 2023 | Sim; com IA o volume aumentou [C] |
| Google e Stack Overflow ajudariam; o resto (bolha dev) é inútil | Opinião alheia não substitui prática | 2023 | Sim, como alerta |
| HPG: modelo de gastar sem lucro para ser vendido ("engordar o porco") | Foi vendido ao iG em 6 meses | ~2000 | Dá certo para menos de 1% |
| "Só porque é gringo não quer dizer que é melhor" | Código macarrônico de terceirizada americana | 2000 | Sim |
| Não mudaria nada da carreira | Erros formaram quem ele é | 2023 | Pessoal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Macromedia Director (Lingo), Shockwave, Flash (ActionScript) | CD-ROMs e animação web | — | — | Windows/Mac | Obsoletos (Flash encerrado em 2020) [C] |
| ASP clássico, IIS, Index Server, Windows NT 4 | Sites dinâmicos e busca em PDFs | — | — | Windows | Obsoletos |
| SQL Server 6.5/7 | Primeiro banco SQL dele (baixável, ao contrário do Oracle) | — | — | Windows | SQL Server segue atual em versões novas |
| Clipper + DBF em rede Novell/FAT16 | Sistema legado da STI | — | Multiusuário, dados críticos | DOS | Obsoleto |
| PHP, Perl, regex, Linux, Apache | ieG e HPG | — | — | Linux | PHP e regex atuais |
| Zope (depois Plone) | CMS em Python | — | — | — | Nicho |
| DOSBox-X | Rodar programas antigos de DOS/Windows | Nostalgia, legado | — | Qualquer | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM propuser reescrever um sistema legado com prazo apertado, ele pesaria primeiro ajustar o que existe (lição do Y2K). [A/D]
- Se a LLM for gravar datas, ela usaria formato completo e tipos próprios, nunca abreviações para economizar espaço. [A/D]
- Se a tarefa for migrar dados financeiros, ele exigiria limpeza e conferência linha a linha via SQL antes de virar a chave. [A]
- Se houver um disparo em massa irreversível, ele revisaria duas vezes e pararia tudo ao menor sinal de bug. [A]
- Se o PM perguntar "qual tecnologia vai durar?", ele diria para não tentar adivinhar e aprender a aprender. [A]
- Se o PM perguntar "o que eu faço da minha carreira?", ele mandaria ver "Não Terceirize suas Decisões" e perguntaria como está o inglês. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** não se definir por ferramenta, networking pelo trabalho, cuidado com dados e operações irreversíveis, não varar noites como estratégia.
- **Concordo em parte:** "podcast de 3 horas é inútil". Conteúdo longo de qualidade existe; o critério dele (preferir fonte original e clássica) é o que vale. [C]
- **Discordo / alternativa:** "não existe falta de oportunidade, existe falta de vontade" ignora diferenças de contexto (região, renda), que ele mesmo reconhece em #69; use como motivação, não como diagnóstico. [C]

## Correções
| No original | Correto |
|---|---|
| Pico da NASDAQ em março de 2001 e crash em outubro de 2001 | O pico foi em 10/03/2000; a queda total (~78%) foi até outubro de 2002 [C] |
| "DOXBox-X" | DOSBox-X |
| O.J. Simpson "julgado culpado" em 1997 | Foi absolvido no criminal (1995) e responsabilizado no processo civil (1997) [C] |
| Steve Jobs "anunciou sua volta" em 1997 | Voltou com a compra da NeXT (anunciada em dez/1996); virou CEO interino em set/1997 [C] |
| "Fabio Fernandez" / "o Fernandes" | Mesmo nome escrito de dois jeitos; conferir a grafia correta [C] |

## Termos explicados para o PM
- **Bug do milênio (Y2K):** sistemas que gravavam o ano com 2 dígitos e erravam contas a partir de 2000.
- **Legado:** sistema antigo que ainda roda o negócio.
- **Migração de dados:** levar dados de um sistema para outro, limpando e conferindo.
- **Operação irreversível:** ação que não se desfaz (enviar, imprimir, cobrar, prensar).
- **Go-horse:** código feito às pressas, sem cuidado ("vai que dá").
- **Regex (expressão regular):** padrão para achar e substituir texto.

## Ligações
- [Akitando] #90 - O que os Cursos NÃO te Ensinam (o programador de VB dos anos 90; ferramenta não é time): https://akitaonrails.com/2021/01/06/akitando-90-o-que-os-cursos-nao-te-ensinam-sobre-mercados/
- [Akitando] #132 - A Bolha de Startups Estourou? (comparação com o crash de 2001): https://akitaonrails.com/2022/11/22/akitando-132-rant-a-bolha-de-startups-estourou/
- [Akitando] #100 - "engordar o porco": https://akitaonrails.com/2021/06/22/akitando-100-mercado-financeiro-pos-pandemia-a-tempestade-perfeita/
- Citados: "Meus Primeiros 5 Anos", "Sua Linguagem Não é Especial", "Você não entende nada de Enterprise" (SAP), "História do Ruby on Rails", "Não Terceirize suas Decisões", vídeo sobre inglês, playlist "Eu Avisei".
