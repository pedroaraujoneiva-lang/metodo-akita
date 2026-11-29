# [Tradução] Conselhos para Gerentes de Desenvolvimento de Software

- **Fonte:** https://akitaonrails.com/2009/06/05/tradu--o-conselhos-para-gerentes-de-desenvolvimento-de-software/
- **Data:** 05/06/2009 · **Tipo:** tradução (Gerald Weinberg) com notas do Akita
- **Situação em 2026:** Atemporal · cultura de culpa versus cultura congruente explica até hoje por que projetos escondem atrasos.
- **Marcação:** [A] o Akita diz ou endossa ao traduzir · [D] deduzido · [C] complemento seu

## Em uma frase
Se o gerente culpa a equipe, ele é o problema: cultura de culpa faz as pessoas esconderem fatos, prometerem o impossível e evitarem soluções criativas; cultura congruente traz problemas à tona cedo e cumpre o prometido.

## Quando a LLM deve consultar este cartão
- Relação PM ↔ programador (inclusive PM ↔ LLM): como reportar atrasos e problemas.
- Desenhar rituais de acompanhamento (status, reuniões).
- Dar feedback a alguém do time ou fornecedor.

## Regras práticas
1. O gerente é responsável por quem contratou, aceitou e treinou; crédito é da equipe, culpa é do gerente. [A]
2. Ao assumir uma equipe, entreviste todos, ganhe o apoio deles (ou faça mudanças) antes de aceitar. [A]
3. Dê feedback como impressão, não como fato absoluto, e pergunte a percepção do outro ("me parece que você sempre se atrasa; você percebe isso também?"). Evite "sempre", "nunca". [A]
4. Confronte comportamento inaceitável com fatos, sem culpar: o objetivo é terminar o projeto, não decidir quem tem razão. [A]
5. "Não ter problemas é um problema": se ninguém reporta nada, os problemas estão debaixo do tapete. [A, nota do Akita]
6. Comprometa-se só com planos negociados abertamente; quem aceita tudo e depois "tem coisa demais" criou o próprio problema. [A]
7. Diante de prazo duro, pergunte "o que vocês precisam para conseguir?" em vez de "sem desculpas". [A]
8. Relatório falso, teste fingido e gambiarra escondida são sintomas de cultura de culpa, não só de mau caráter. [A]
9. Mude começando por você, em ambientes seguros; não imponha congruência aos outros. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Troque "relatório falso" por qualquer gambiarra de código | A mesma cultura gera ambos | 2009 | Sim |
| Reengenharia e metodologia da moda são fuga dos problemas reais | — | 2009 | Sim |

## Tecnologias, ferramentas e linguagens citadas
Nenhuma ferramenta; obra citada: "Beyond Blaming" e entrevistas de Gerald Weinberg.

## Como o Akita decidiria (heurísticas)
- Se algo vai atrasar, a LLM deve avisar o PM assim que souber, com fatos e proposta, nunca maquiar o status (ex.: dizer que testes passam sem rodá-los). [D]
- Se o PM perguntar "como cobro o fornecedor sem estragar a relação", ele usaria feedback com fatos e pergunta de percepção. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** integralmente; é a base do que hoje se chama segurança psicológica (pesquisa do Google, Projeto Aristóteles). [C]
- **Complemento:** em relação PM–LLM, o equivalente do "relatório falso" é a LLM afirmar que algo funciona sem ter testado; a regra é transparência total sobre o que foi verificado. [C]

## Termos explicados para o PM
- **Cultura de culpa:** ambiente onde errar é punido, então todos escondem erros.
- **Congruência:** dizer o que se pensa e sente levando em conta o outro e o contexto.
- **Passivo-agressivo:** reagir com sabotagem silenciosa em vez de conversa aberta.

## Ligações
- [Off-Topic] As 5 disfunções de equipes em código — https://akitaonrails.com/2009/05/31/off-topic-as-5-disfun--es-de-equipes-em-c-digo/
- [Off-Topic] Autoridade vs Responsabilidade — https://akitaonrails.com/2009/07/05/off-topic-autoridade-vs-responsabilidade/
