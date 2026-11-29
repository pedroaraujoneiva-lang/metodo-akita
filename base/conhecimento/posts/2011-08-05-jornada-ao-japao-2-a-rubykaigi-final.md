# [Jornada ao Japão #2] A RubyKaigi Final

- **Fonte:** https://akitaonrails.com/2011/08/05/jornada-ao-japao-2-a-rubykaigi-final/
- **Data:** 05/08/2011 · **Tipo:** post (cobertura de evento com análise de comunidade)
- **Situação em 2026:** Atemporal na análise · o evento é histórico (a RubyKaigi voltou em 2013 e segue até hoje [C]); as lições sobre organização de times, comunicação entre culturas e prática deliberada valem.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Times com donos claros por área (Ruby Core) e times de posse coletiva (Rails Core) têm prós e contras e podem aprender um com o outro; comunicação entre culturas falha por protocolos implícitos, não só por idioma; e gente boa de palco se forma praticando em grupos pequenos.

## Quando a LLM deve consultar este cartão
- Organizar responsabilidades num time ou projeto ("quem é dono de quê?").
- Projeto com pessoas de culturas/idiomas diferentes, ou com um cliente que se comunica de outro jeito.
- O PM quer aprender a apresentar ou ensinar.
- Decidir se um projeto voluntário ou interno é sustentável ou deve ser reorganizado.

## Regras práticas
1. Ao dividir responsabilidades, pese os dois modelos: dono por área dá cuidado e clareza, mas cria cerimônia e áreas órfãs; posse coletiva dá agilidade, mas ninguém fecha a entrega (ex.: Rails 3.1 sem release manager atrasou meses). Tenha ao menos um responsável pelo "release". [A, relatando Aaron Patterson · D regra]
2. Mantenha no núcleo do projeto só o essencial; o que pode evoluir sozinho vira pacote separado (gems). [A, relatando Patterson]
3. Em comunicação entre culturas, confirme se a mensagem foi entendida como pergunta ou como afirmação; protocolos implícitos geram mal-entendidos (Yehuda esperando resposta que o Ruby Core não percebeu que devia dar). [A]
4. Não assuma que o outro fala seu idioma, nem que falta de inglês é arrogância; frequentemente é só falta de habilidade. [A]
5. Para melhorar em apresentar, pratique primeiro em grupos pequenos e frequentes (meetups regionais), com feedback, antes de grandes palcos. "A perfeição vem com prática; a prática vem com repetição e feedback." Ele já tinha quase 100 palestras e ainda se via ruim em vários pontos. [A]
6. Iniciativa que depende de queimar a motivação de voluntários não é sustentável; ou se estrutura (organização, pagamento) ou se encerra e reorganiza. Saber parar no teto é coragem. [A, endossando "RubyKaigi must die"]
7. Desconfie de entusiasmo uniforme demais ("se soa suave demais, há algo por trás"); hype passa, e comunidade sustentável precisa esfriar. [A, citação endossada]
8. Para comunidade crescer, comece um grupo local mesmo com uma ou duas pessoas; persistência e consistência atraem gente. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| A comunidade brasileira pulou a fase de grupos regionais | Cresceu rápido e foi direto a conferência grande | 2011 | Diagnóstico histórico |
| Ensaios de Paul Graham são leitura obrigatória | Para qualquer programador sério | 2011 | Sim, como referência [D] |
| Linguagens serão desenhadas para humanos, não para desempenho bruto | Relatando Matz (Lei de Moore) | 2011 | Em parte: o fim da Lei de Moore trouxe Rust/Go de volta à pauta de desempenho [C] |
| Dá para ser ferrenho sem perder a gentileza | "Matz is nice" + Matz "odeia perder" | 2011 | Sim, retrato do próprio Akita [D] |
| RubyCentral (organização sem fins lucrativos) criou ecossistema sustentável | 11 RubyConfs, 6 RailsConfs | 2011 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby 1.9.3 / `private_constant` | Esconder constantes internas de um módulo | Bibliotecas Ruby | — | Qualquer | Ruby está na 3.x; recurso ainda existe [C] |
| IRC/Twitter projetados no telão | Tradução comunitária em tempo real | Eventos com idiomas mistos | — | — | Hoje: legendas automáticas por IA [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM montar um time sem dono de entrega, ele recomendaria nomear um responsável pelo release mesmo com posse coletiva do código. [D]
- Se o PM quiser falar num evento grande sem experiência, ele sugeriria praticar antes em encontros pequenos. [A/D]
- Se um projeto interno vive de horas extras voluntárias, ele questionaria a sustentabilidade e proporia estruturar ou encerrar. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a comparação de modelos de time e a regra de praticar em público pequeno.
- **Concordo em parte:** "quem não fala inglês não tem habilidade" é generalização; em 2026 tradução automática reduziu essa barreira, mas protocolos culturais continuam. [C]
- **Discordo / alternativa:** nada relevante.

## Termos explicados para o PM
- **Committer:** pessoa com permissão para gravar mudanças direto no código de um projeto open source.
- **Release manager:** quem organiza e fecha uma versão para lançamento.
- **Lightning talk:** palestra relâmpago de cerca de 5 minutos.

## Ligações
- [Jornada ao Japão #1] Explorando a Cidade de Tóquio: https://akitaonrails.com/2011/07/26/jornada-ao-japao-1-explorando-a-cidade-de-toquio/
- [Jornada ao Japão #3] Entrevistas Exclusivas em Vídeo: https://akitaonrails.com/2011/11/28/jornada-ao-japao-3-entrevistas-exclusivas-em-video/
