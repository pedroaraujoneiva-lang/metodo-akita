# Hot take: Harness, Loop Engineering, Graph Engineering são Bullshit

- **Fonte:** https://akitaonrails.com/2026/08/18/hot-take-harness-loop-engineering-graph-engineering-sao-bullshit/
- **Data:** 18/08/2026 · **Tipo:** ensaio (com dados do benchmark)
- **Situação em 2026:** Atual · é a posição dele sobre orquestração de agentes, spec-driven development e "disciplinas" novas; central para como a LLM deve trabalhar com o PM.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Harness/Loop/Graph Engineering e spec-driven development são práticas pequenas infladas para vender curso; o que funciona é um agente forte num loop simples com testes, revisão, CI, deploy e memória do projeto: "a ideia é 10% do trabalho; 90% é engenharia de software".

## Quando a LLM deve consultar este cartão
- PM propõe montar vários agentes orquestrados, um "pipeline" de agentes ou um framework de agente.
- PM pede uma especificação completa antes de codar, ou "spec como fonte da verdade".
- Escolher harness ou configurar o ambiente de agentes.
- PM viu um curso/certificação de "X engineering" e quer adotar.

## Regras práticas
1. Prefira um agente forte, sozinho, num loop simples (executa → verifica com testes → itera), com ferramentas e memória. O melhor resultado do benchmark (Fable 5, 96) veio assim. [A]
2. Não orquestre vários agentes para trabalho coeso como construir um app: erros se multiplicam (10 etapas a 90% = ~35% de acerto), decisões implícitas divergem, gasta-se ~15× mais tokens; nenhuma combinação planner+executor bateu o Opus sozinho. [A]
3. Orquestração é legítima para trabalho paralelo e independente (varrer 10 mil arquivos, map-reduce) e para operação de frota sem supervisão, onde verificador independente e orçamento duro viram questão de segurança. [A]
4. Escolha um harness decente pelo custo (cache nativo do provedor: Grok 5× mais barato no CLI oficial; Terra barato por cache no Codex) e por dar estrutura a modelo fraco; para modelo de fronteira, o harness é ruído. Isso é "uma tarde lendo documentação", não disciplina. [A]
5. "Loop engineering" = teste e revisão; use suíte de testes como verificador objetivo e não aceite "pronto" sem evidência. [A]
6. Não modele como grafo um fluxo que é uma linha reta com um `if`. [A]
7. Não trate spec como fonte da verdade: spec precisa o bastante para gerar código correto já é um programa em prosa, que não compila e apodrece no primeiro hotfix. Escreva uma página de objetivos e valide rodando: "precisão mora em teste, não em parágrafo". [A]
8. Spec pesada só para time grande, código legado, trabalho assíncrono entre fusos (o velho documento de design). [A]
9. Software emerge da iteração; o LLM barateou iterar, então expandir planejamento agora é a direção errada. [A]
10. Fluxo dele (Agile Vibe Coding): XP com LLM — testes, Clean Code, CI, pair programming, deploy. Dirija o agente como um par muito rápido: diga o que quer e o que não quer, acompanhe, corrija enquanto é barato, saiba validar. Nem largar o volante, nem virar fiscal de vírgula. [A]
11. Guarde o conhecimento do projeto no projeto (wiki destilada do trabalho, via ai-memory), não na sessão de uma ferramenta; assim troca-se de harness sem perder contexto. [A]
12. Diante de qualquer técnica nova: "onde estão os projetos que ficaram melhores por causa dela?". Peça o recibo. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Quando a tecnologia vira commodity, o dinheiro migra para a taxonomia | nomes novos → cursos → certificações que expiram | ago/2026 | Opinião forte |
| Hermes Agent (framework pessoal) é um "segundo emprego" | manter tools, loops, roteamento; o motor é o mesmo | — | Opinião |
| Multi-agente: Cognition ("Don't Build Multi-Agents"), Anthropic (15× tokens; código pouco paralelizável), Berkeley (68% dos agentes em produção ≤10 passos) | fontes externas citadas | — | Sim |
| MiniMax M3: 24 sob orquestrador vs 91 limpo | "você mediu o encanamento" | benchmark dele | Sim |
| SDD é MDA/UML com LLM pendurado ("Waterfall 2.0") | Thoughtworks Radar em "Assess"; Bitter Lesson | — | Opinião bem fundamentada |
| Nada disso é inútil; o erro é vender como bala de prata | microservices, DDD, hexagonal: mesma história | — | Sim |
| Gartner: "agent washing"; 40% dos projetos agênticos cancelados até 2027 | previsão pública | — | Previsão |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code, Codex, Kimi CLI | Harnesses que ele alterna diariamente | Trabalho normal | — | — | Atual |
| ai-memory | Memória do projeto fora do harness | Trocar de ferramenta | — | — | Atual |
| LangGraph / graph engineering | Workflows ramificados | Fluxo realmente ramificado | Fluxo linear | — | Atual |
| Hermes Agent | Montar agente pessoal | Hobby/privacidade | Como pré-requisito de produtividade | — | Atual |
| Ferramentas de SDD (spec-as-source) | Spec gera código | — | Projetos pequenos/novos | — | Em "Assess" (Thoughtworks) |
| Oh My Pi | Harness customizável | — | — | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "vamos montar um time de agentes: um planeja, um codifica, um revisa", ele usaria um agente bom com testes e revisão humana, e reservaria paralelismo para tarefas independentes. [A]
- Se o PM pedir "escreve a spec completa primeiro", ele escreveria uma página de objetivos e critérios, e validaria rodando. [A]
- Se o PM quiser comprar curso/ferramenta de "X engineering", ele pediria evidência de projetos reais melhores. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** agente único + testes + memória como padrão; desconfiança de orquestração para trabalho coeso.
- **Concordo em parte:** subagentes curtos e isolados para pesquisa/leitura em paralelo (ex.: explorar várias partes de um código) economizam contexto do agente principal; é um caso de "trabalho independente", que ele mesmo admite. [C]
- **Discordo / alternativa:** spec curta "ancorada" (objetivo, restrições, critérios de aceite) ajuda o PM não-dev a decidir; o próprio post separa "spec-anchored" (valor) de "spec-as-source" (hype). [C]

## Termos explicados para o PM
- **Harness:** o programa que dá ferramentas ao modelo (Claude Code, Codex...).
- **Orquestração multi-agente:** vários agentes passando trabalho entre si sob um coordenador.
- **Spec-driven development (SDD):** escrever especificação detalhada e gerar o código a partir dela.
- **XP (eXtreme Programming):** método ágil com testes, par, integração contínua e entregas pequenas.
- **Map-reduce:** dividir um trabalho grande em pedaços independentes e juntar os resultados.
- **FOMO:** medo de ficar para trás, usado como tática de venda.

## Ligações
- Vale a pena misturar 2 modelos: https://akitaonrails.com/2026/04/25/llm-benchmarks-vale-a-pena-misturar-2-modelos/
- Como falar com o Claude Code efetivamente: https://akitaonrails.com/2026/04/15/como-falar-com-o-claude-code-efetivamente/
- Clean Code para agentes de IA: https://akitaonrails.com/2026/04/20/clean-code-para-agentes-de-ia/
- Akitando #144 Modelagem de software: https://akitaonrails.com/2023/08/11/akitando-144-modelagem-de-software-e-dificil-ver-vs-enxergar/
- Cartões 2026-06-24, 2026-06-14, 2026-07-20.
