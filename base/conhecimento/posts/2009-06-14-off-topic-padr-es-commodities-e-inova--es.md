# [Off-Topic] Padrões, Commodities e Inovações

- **Fonte:** https://akitaonrails.com/2009/06/14/off-topic-padr-es-commodities-e-inova--es/
- **Data:** 14/06/2009 · **Tipo:** ensaio (Lean, gestão)
- **Situação em 2026:** Atemporal · os exemplos (bateria do MacBook, Zara de 2007) são datados, mas a lição Lean sobre valor ao cliente e padrões vivos é atual. Catálogo dizia "Datado".
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento meu

## Em uma frase
Lean e Ágil são cultura, não processo: entregue valor ao cliente rápido, em lotes pequenos, elimine desperdício e trate "padrões" como retrato do hoje, que deve melhorar sempre.

## Quando a LLM deve consultar este cartão
- O PM quer escrever um "processo padrão" ou checklist que todos sigam para sempre.
- Decidir tamanho de entrega (lote grande x pequeno) e frequência de releases.
- Questionar requisitos "óbvios" herdados ("sempre foi assim").
- Priorizar funcionalidades por valor ao cliente.

## Regras práticas
1. Ao definir um padrão de trabalho (code review, deploy, checklist), registre-o como "como fazemos hoje" e revise periodicamente; padrão que não muda em meses é sinal de estagnação. [A, via Taiichi Ohno]
2. Produza em lotes pequenos e com ciclo curto, porque previsões de demanda falham; o desperdício está em fazer demais (caso Zara: ~85% vendido a preço cheio). [A]
3. Questione premissas "óbvias" do produto (ex.: "bateria tem que ser removível"); remova o que não traz valor direto ao usuário. [A]
4. Ouça quem está perto do cliente (gerente de loja na Zara) e reaja rápido. [A] Em software: suporte, analytics, feedback de usuário. [D]
5. Custo mais baixo por unidade (terceirizar barato) pode sair caro se piorar o tempo de entrega; olhe o fluxo inteiro. [A]
6. Dê espaço para erro com reflexão (Hansei) e melhoria contínua (Kaizen). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Lean é filosofia, como Ágil | Centro é fluxo contínuo e valor ao cliente | 2009 | Sim |
| Departamentos que empurram padrões são "cegos" | Ignoram os olhos da empresa, os funcionários | 2009 | Sim |
| Apple é exemplo de Lean | Remove desperdício, integra hardware e SO | 2009 | Em parte (Apple também é criticada por baterias não removíveis e reparo difícil) [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um grande lançamento com muitas funcionalidades de uma vez, ele tenderia a quebrar em entregas pequenas e medir a reação. [D]
- Se o PM pedir um documento de "padrões obrigatórios" da equipe, ele aceitaria como linha de base revisável, não como lei. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** lotes pequenos, padrão como baseline, valor ao cliente (base de DevOps e entrega contínua).
- **Concordo em parte:** o exemplo da bateria ignora custos de reparabilidade e meio ambiente, hoje alvo de regulação (direito de reparo na UE). [C]

## Termos explicados para o PM
- **Lean:** filosofia do Sistema Toyota de Produção; foco em fluxo e eliminar desperdício.
- **Kaizen:** melhoria contínua, em passos pequenos. **Hansei:** reflexão honesta sobre erros.
- **Baseline:** ponto de partida usado para comparar melhorias.

## Ligações
- Tradução: Conselhos para Gerentes de Desenvolvimento de Software (2009), citado no post.
