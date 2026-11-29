# [Off-Topic] O Mito do "Legado"

- **Fonte:** https://akitaonrails.com/2012/08/15/off-topic-o-mito-do-legado/
- **Data:** 15/08/2012 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · a "histeria do amador" de querer reescrever tudo continua comum, inclusive em LLMs que propõem reescrever em vez de corrigir.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Querer jogar fora todo código herdado é histeria de amador: código legado está em produção gerando valor; entenda o contexto, melhore aos poucos e reescreva só partes com justificativa real.

## Quando a LLM deve consultar este cartão
- Herdar ou manter sistema existente.
- O PM (ou a LLM) propõe "reescrever do zero".
- Avaliar críticas de um novo dev ao código antigo.

## Regras práticas
1. Não proponha reescrita total como primeira opção; "eu faria melhor" não é justificativa. [A]
2. Antes de julgar o código, entenda o contexto: requisitos que mudaram, prazos, departamentos, dívida técnica acumulada contra a vontade dos devs. [A]
3. Pese defeitos contra qualidades (volume, criticidade, gravidade); achar defeitos não prova que tudo é ruim. [A]
4. Lembre que o código legado está gerando resultado; a grande reescrita frequentemente nunca vai ao ar. [A]
5. Em manutenção com prazo curto: entenda a regra de negócio, os dados e o fluxo; faça limpeza mínima e o mínimo necessário para atender. [A]
6. Melhore o ambiente que gera código ruim (urgências, prioridades conflitantes), não só o código. [A]
7. Todo código novo vira legado no minuto seguinte, inclusive o seu. [A]
8. "Lidar com legado é para adultos; greenfield qualquer criança faz" (Rodrigo Yoshima). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Quem chegou depois, no mesmo contexto inicial, faria código igual ou pior | Restrições moldam o código | 2012 | Sim, como tendência |
| Legado bem tratado vira oportunidade (história do ASP+DCOM que rendeu projeto de 1,5 ano) | Relacionamento | 2012 | Sim |

## Tecnologias, ferramentas e linguagens citadas
Nenhuma relevante (ASP e DCOM como exemplo de legado ruim; ambos obsoletos).

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "vale reescrever?", ele exigiria primeiro entender o sistema e listar o que realmente impede evoluir, e proporia melhorias incrementais. [A/D]
- Se a LLM se pegar sugerindo reescrever um módulo inteiro para corrigir um bug, deve parar e propor a correção mínima. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** integralmente.
- **Complemento:** técnicas como "strangler fig" (substituir partes gradualmente) e testes de caracterização antes de mexer ajudam a melhorar legado com segurança. [C]

## Termos explicados para o PM
- **Legado:** sistema já existente e em uso.
- **Greenfield:** projeto do zero.
- **Big rewrite:** reescrever tudo de uma vez (alto risco).

## Ligações
- Tradução: Dívida Técnica — https://akitaonrails.com/2008/12/18/tradu-o-d-vida-t-cnica/
- [Off-Topic] Adendo à controvérsia HAML, SASS, Coffeescript: Tamanho do Documento — https://akitaonrails.com/2011/04/19/off-topic-adendo-a-controversia-haml-sass-coffeescript-tamanho-do-documento/
