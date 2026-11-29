# Por que as LLMs não te dão o resultado esperado | Por que eu prefiro Claude Code hoje

- **Fonte:** https://akitaonrails.com/2026/04/15/como-falar-com-o-claude-code-efetivamente/ (o slug não bate com o título; é o mesmo post)
- **Data:** 15/04/2026 · **Tipo:** ensaio / método de trabalho
- **Situação em 2026:** Atual · o método de comunicação com agentes é atemporal; a preferência Claude Code vs Codex é datada pelo próprio autor ("15 de abril de 2026").
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Quando o agente "não entrega", quase sempre o problema é a pergunta: comunique quatro coisas (o que quer, como quer em linhas gerais, o que NÃO quer, como validar), acompanhe a execução como num pair programming, e depois que o contexto estiver firme passe a perguntar em vez de mandar.

## Quando a LLM deve consultar este cartão
- Sempre que o PM pedir algo novo: para saber o que perguntar de volta antes de começar.
- Quando o PM reclamar que "a IA fez errado".
- Tarefas longas e arriscadas (mover/apagar arquivos, migrações de dados).
- Escolher entre Claude Code e Codex.
- Decidir se usa Spec Driven Development / templates enormes de prompt.

## Regras práticas
1. Todo pedido relevante precisa de quatro blocos: (1) objetivo final; (2) como fazer, em linhas gerais, deixando espaço para sugestão melhor; (3) o que NÃO quer (os pressupostos que ficam na cabeça e viram bug); (4) como validar que deu certo (resultado esperado, teste, sinal de pronto). [A] → Se o PM não der algum dos quatro, a LLM deve perguntar antes de começar, principalmente o 3 e o 4. [D]
2. Conhecimento de domínio e de ambiente não se adivinha: se não está no código, nos docs ou no pedido, não existe para o modelo. [A] → Registre o que o PM disser em `docs/` ou no `CLAUDE.md`/`AGENTS.md`. [D]
3. Em operações em lote: crie `docs/` como base de conhecimento viva e `docs/scripts/` com etapas numeradas (`01_...py`, `02_...py`); cada etapa idempotente para poder reexecutar; estado de progresso num catálogo SQLite, não em memória. [A]
4. Proteja o que não pode ser perdido: zero deleção nas pastas de origem; só arquivos temporários podem ser apagados. [A]
5. Gate humano entre planejar e aplicar: a fase que executa mudanças só roda se existir um arquivo de aprovação (ex.: `docs/.phase4-approved`) criado depois que o humano revisa o plano. [A] → Para o PM: em qualquer operação destrutiva ou irreversível, a LLM apresenta o plano e espera aprovação explícita. [D]
6. Durante a execução, o humano não sai da sala: pede status, intervém (ex.: "sobe o paralelismo, tenho CPU e rede sobrando, verifique estabilidade"). [A] → A LLM deve dar status claros e curtos durante tarefas longas. [D]
7. Depois dos primeiros turnos de contexto, troque prescrição por pergunta: "dado tudo que conversamos, qual a melhor abordagem? pesquise, compare opções e proponha". Perguntar bem exige ter contextualizado antes. [A]
8. O prompt inicial é ponto de partida, não contrato: continue mandando correções, pontos esquecidos, erros factuais, ajustes de tom até o commit. [A]
9. Invista no pedido proporcionalmente à importância do resultado: experimento descartável → pedido curto; resultado importante → contexto completo. [A]
10. Não precisa de spec de 10 páginas, nem de framework de Spec Driven Development; precisa de disciplina de comunicação. Templates enormes tratam sintoma, não causa. [A]
11. Quando um agente emperra numa tarefa difícil, tente o outro (Claude ↔ Codex); muitas vezes o outro resolve. [A]
12. Com Codex, trabalhe de forma serial: perguntas menores, uma por vez; interromper sai caro. Com Claude Code dá para abrir frentes paralelas. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| O problema é comunicação, não o modelo | 500+ horas, ~400 mil linhas; nunca viu Claude/Codex sair do trilho com bom pedido | abr/2026 | Sim |
| Quando o modelo não consegue, ele avisa em vez de inventar (com restrições claras) | Experiência dele | abr/2026 | Em geral; a LLM deve de fato avisar [D] |
| Claude Opus e GPT-5.4 xHigh estão empatados como modelo | Benchmarks próprios | abr/2026 | Datado (modelos mudam) |
| Claude Code é melhor hoje por causa do harness | To-do list visível e confiável; continua tarefa e abre outra em paralelo após ESC | 15/04/2026 | Datado; ele previu que o Codex poderia alcançar |
| Spec Driven Development trata sintoma | Comunicação ruim em volume maior continua ruim | abr/2026 | Opinião dele |
| A IA substitui quem não sabe perguntar nem validar | O bom profissional fica mais produtivo | abr/2026 | Sim |
| "42": resposta certa para pergunta mal formulada | Trabalho do engenheiro é afinar a pergunta antes | abr/2026 | Atemporal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code (Claude Opus) | Agente principal | Tarefas longas com planejamento e paralelismo | — | Linux | Atual (preferido em abr/2026) |
| Codex (GPT-5.4 xHigh) | Agente alternativo | Desatar tarefas em que o Claude emperra | Fluxo com muitas interrupções | — | Atual |
| Kimi, MiniMax | Modelos baratos/abertos | — | — | — | Ver post de benchmark de 05/04/2026 (fora do lote) |
| SQLite como catálogo de progresso | Estado durável de pipeline | Operações longas em lote | — | Qualquer | Atual |
| NFS / 10GbE / Synology | Contexto de ambiente do exemplo | — | — | — | — |

## Receitas e comandos
Estrutura do pedido (paráfrase do exemplo das ROMs):
```
Objetivo: consolidar ROMS/ e ROMS2/ em ROMS_FINAL/ por plataforma, nomes No-Intro/Redump/TOSEC.
NÃO quero: deduplicar por nome (só sha1+tamanho); misturar romsets de emuladores diferentes;
  tratar regiões diferentes como duplicata; apagar nada nas origens.
Método: docs/ como base viva; docs/scripts/01_walk_and_hash.py, 02_classify.py...;
  cada etapa idempotente; progresso em SQLite.
Validação/gate: fase de execução só roda se existir docs/.phase4-approved, criado por mim
  depois de revisar o plano.
```

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "organiza/migra/limpa X", ele exigiria plano por etapas, idempotência, nada destrutivo nas origens e aprovação antes de executar. [A]
- Se o PM disser "a IA fez errado", ele perguntaria: o que exatamente foi pedido, o que não queria, como seria validado? [A]
- Se o contexto já está bem estabelecido, ele pediria ao agente pesquisar e propor a melhor abordagem em vez de ditar a solução. [A]
- Se for experimento descartável, ele pediria curto e aceitaria errar. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** os quatro blocos e o gate humano antes de ações irreversíveis são o núcleo de um bom fluxo com agentes.
- **Concordo em parte:** "nunca vi sair do trilho" reflete um usuário muito experiente; com pedidos de um PM iniciante, a LLM precisa compensar perguntando mais. [D]
- **Discordo / alternativa:** documentos curtos de spec (não de 10 páginas) ajudam quando o PM não consegue manter o contexto na conversa; o próprio Akita usa IDEA.md e CLAUDE.md, que são specs leves. [C]

## Termos explicados para o PM
- **Harness:** a "carcaça" do agente: a ferramenta que envolve o modelo, gerencia tarefas, arquivos, comandos.
- **Idempotente:** pode rodar de novo sem estragar nada nem duplicar.
- **Gate humano:** ponto em que o processo para e espera aprovação de uma pessoa.
- **Spec Driven Development:** escrever especificação formal detalhada antes de pedir código ao agente.
- **Deduplicar:** remover cópias repetidas.

## Ligações
- Programadores são péssimos comunicadores (UDP vs TCP) (02/11/2013, fora do lote): https://akitaonrails.com/2013/11/02/off-topic-programadores-sao-pessimos-comunicadores-udp-vs-tcp/
- Testando LLMs open source e comerciais (05/04/2026, fora do lote): https://akitaonrails.com/2026/04/05/testando-llms-open-source-e-comerciais-quem-consegue-bater-o-claude-opus/
- 37 dias de Imersão em Vibe Coding (05/03/2026): https://akitaonrails.com/2026/03/05/37-dias-de-imersão-em-vibe-coding-conclusão-quanto-a-modelos-de-negócio/
- Primeiras Impressões usando Oh-My-Pi e OpenCode (25/05/2026): https://akitaonrails.com/2026/05/25/primeiras-impressoes-usando-oh-my-pi-e-opencode/
