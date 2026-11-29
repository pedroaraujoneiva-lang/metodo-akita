# Controvérsia de IA em contribuições de projetos de código aberto - minha opinião

- **Fonte:** https://akitaonrails.com/2026/06/05/controversia-ia-contribuicoes-projetos-codigo-aberto-minha-opiniao/
- **Data:** 05/06/2026 · **Tipo:** ensaio (com fluxo real de revisão de PR)
- **Situação em 2026:** Atual · descreve o fluxo de revisão com agentes que ele ainda usa; os casos (rsync, Zig, curl, Bun) são de 2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
IA em contribuição open source veio para ficar; a saída não é proibir, é usar IA para triar e auditar, mantendo a decisão final com o humano.

## Quando a LLM deve consultar este cartão
- Revisar um PR (pull request, pedido de mudança no código), feito por humano ou por IA.
- Depois de juntar vários PRs ou muitas mudanças num dia: auditoria geral.
- Mexer em projeto que já tem usuários (compatibilidade, migração de dados).
- PM pergunta se pode confiar no código que a IA gerou, ou se dá para cortar QA.
- Definir política de contribuições num projeto aberto.

## Regras práticas
1. Ao revisar PR, não confie no autor: a descrição do PR é hipótese, o diff (as linhas mudadas) é a evidência. Audite o código inteiro e confira se cumpre o objetivo. [A]
2. Na revisão, não aceite regressão nem queda de qualidade, e confira a cobertura de testes. Se o PR mexe em build ou suporte a sistema operacional, confira CI (GitHub Actions), build limpo, ligações e documentação. [A]
3. O agente investiga e resume; o humano aprova. Termine a revisão com resumo do que o PR faz, o que achou, e peça aprovação antes de seguir. [A]
4. Depois de vários merges no mesmo dia, rode uma auditoria do código tocado: regressão, duplicação, código morto, "magic values" que devem virar constantes documentadas; siga clean code, confirme testes e refatore. [A]
5. Se o projeto já está em uso: não quebre compatibilidade; mudança de schema de banco ou de estrutura de arquivos do usuário exige migração limpa; upgrade não pode corromper dados. [A]
6. Depois de um conjunto grande de mudanças, faça deploy (ex.: `bin/deploy` no servidor dele) e teste online: health check e "funciona como antes". [A]
7. Teste manual é a última linha de defesa: teste automático pega o que você lembrou de especificar; uso real pega o que você nem sabia. Use o próprio software que você mantém. [A]
8. Onde você não consegue testar à mão (macOS, Windows), dependa mais de CI multiplataforma. [A]
9. Mantenedor de projeto com volume alto: faça a primeira triagem com LLM (resumir, comparar diff com objetivo, apontar "isso mexe em schema", "descrição não bate com o código"), sem aprovação automática. [A]
10. Se a empresa colocar IA no fluxo, reforce QA (mais teste, revisão, validação); senão troca custo de desenvolvimento por custo de bug em produção. [A]
11. Não existe linguagem ou ferramenta que garanta software sem bug (Halting problem, teorema de Rice); use tipos, testes, fuzzing, análise estática, mas sem fantasia de perfeição. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| IA em open source veio para ficar | caixa de Pandora aberta; detectar IA em código é impossível | jun/2026 | Sim |
| Mantenedor tem direito de banir IA | open source não é democracia; quem mantém decide | Zig (política "No LLM") | Sim |
| Banir é adiar uma guerra perdida em projeto grande | volume sobe; vira "teatro de compliance" | — | Sim, é opinião |
| Banir pode ser certo para mantenedor solo sem CI ou comunidade que quer formar contribuidores | otimiza formação, não volume | — | Sim |
| Regressão não nasceu com IA | caso rsync: casos válidos mas raros não cobertos por testes | rsync 3.4.3, maio/2026 | Sim |
| Relatório de segurança falso é pior que PR ruim | obriga alguém experiente a provar que o bug não existe | curl suspendeu bug bounty (fev/2026) | Sim |
| "IA é um espelho" | amplifica o relaxado e o engenheiro | frase recorrente dele | Sim |
| O ai-memory foi escrito todo por IA | ele nunca abriu editor para escrever à mão | — | Fato |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code, Codex, OpenCode, Cursor, Gemini CLI | Agentes de código | Fluxo normal | — | — | Atual |
| Cross-check com outro modelo (Claude + Codex + Gemini) | Revisão cruzada | Mudanças grandes | — | — | Atual |
| GitHub Actions | CI em Linux, macOS, Windows | Sempre, e mais ainda onde você não testa à mão | — | — | Atual |
| `gh` (GitHub CLI) | Consultar PRs | Revisão pelo agente | — | — | Atual |
| ai-jail | Sandbox para agentes | Rodar agente com segurança | — | Linux/macOS | Atual (ver cartões ai-jail) |
| ai-memory | Memória para agentes | Projetos com agentes | — | — | Atual (ver cartões ai-memory) |
| ai-usagebar | Widget Waybar de uso dos planos de LLM | Omarchy | — | Linux/Omarchy | Atual |

## Receitas e comandos
Prompts dele (paráfrase fiel):
- **Revisar PR:** "Cheque o último PR aberto. Não confie no autor; audite o código inteiro a fundo; garanta que cumpre o objetivo. Veja se precisa ajustar antes do merge: sem regressão, sem queda de qualidade, cobertura de testes correta. Se mexe em build ou SO, confira CI, build limpo, wiring e documentação. Resuma o que o PR faz, o que achou, e me peça aprovação."
- **Auditoria do dia:** "Cheque os commits de hoje. Auditoria completa do código tocado: regressão, duplicação, código morto, magic values que viram constantes documentadas. Clean code, cobertura de testes, refatore o que precisar."
- **Projeto em produção:** "Este projeto já está em uso. Não quebre compatibilidade. Mudança em schema ou arquivos do usuário precisa de migração limpa. Upgrade não pode corromper dados."
- **Final:** "Rode `bin/deploy` no home server e teste online. Confira health e se funciona como antes."

## Como o Akita decidiria (heurísticas)
- Se o PM quiser mergear um PR "porque foi feito pela IA e os testes passam", ele exigiria auditoria e aprovação humana. [A]
- Se chegar um PR com 3.800 linhas, ele usa o agente para mapear risco e decide o que endurecer; não finge ler tudo à mão. [A]
- Se o PM quiser cortar programadores por causa da IA, ele exigiria reforçar QA antes. [A]
- Se o projeto tem usuários, toda mudança de formato de dado vem com migração. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** "PR de IA = começa a auditoria"; teste manual e uso real; migração obrigatória.
- **Concordo em parte:** "triagem com LLM elimina 80% do trabalho braçal" é estimativa dele, não medida.
- **Discordo / alternativa:** nada central. Para projeto crítico de segurança, além do agente revisor vale exigir que o contribuidor declare uso de IA, para calibrar a revisão. [C]

## Termos explicados para o PM
- **AI slop:** conteúdo gerado por IA em massa e de baixa qualidade.
- **PR (pull request):** proposta de mudança no código, revisada antes de entrar.
- **Merge:** juntar a mudança ao código principal.
- **Regressão:** algo que funcionava e parou de funcionar depois de uma mudança.
- **CI (integração contínua):** robô que compila e roda os testes a cada mudança.
- **CVE:** número oficial de uma vulnerabilidade de segurança.
- **Bug bounty:** recompensa paga a quem acha falha de segurança.
- **Migração:** script que converte os dados antigos para o novo formato.

## Ligações
- VS Code é o novo cartão perfurado: https://akitaonrails.com/2026/04/11/vs-code-e-o-novo-cartao-perfurado/
- Terminando a maratona de IA: https://akitaonrails.com/2026/05/14/terminando-maratona-ia-sucesso-ou-fracasso/
- ai-jail: https://akitaonrails.com/2026/03/01/ai-jail-sandbox-para-agentes-de-ia-de-shell-script-a-ferramenta-real/
- ai-memory: https://akitaonrails.com/2026/05/23/criei-sistema-memoria-agentes-codigo-ai-memory/
