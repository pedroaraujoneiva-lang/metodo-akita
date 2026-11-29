# VS Code é o novo Cartão Perfurado

- **Fonte:** https://akitaonrails.com/2026/04/11/vs-code-e-o-novo-cartao-perfurado/
- **Data:** 11/04/2026 · **Tipo:** ensaio
- **Situação em 2026:** Atual · descreve a posição dele em abril/2026: o agente virou a interface principal, o editor ficou secundário, e fundamento importa mais.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Digitar código à mão no editor está virando o que o cartão perfurado foi: um mecanismo de input de uma era passada; programar nunca foi digitar, e o que sobra quando o agente escreve (arquitetura, trade-offs, segurança, performance, decisão) exige mais fundamento, não menos.

## Quando a LLM deve consultar este cartão
- Definir o papel do PM e da LLM numa sessão de trabalho (quem decide o quê).
- O PM quer microgerenciar cada linha, ou o oposto, quer deixar a LLM dar push sem revisão.
- O PM pergunta se precisa aprender a programar.
- Tarefas de administração de servidor Linux com agente.
- Decisões que dependem de contexto do sistema (volume de dados, latência, transação).

## Regras práticas
1. Não use o agente como autocomplete dentro do editor ("gera esse arquivinho"); trate-o como par: o humano age como tech lead/PO/QA, define intenção, contexto e critério, pede plano, testes, refatoração, comparação de alternativas e autorrevisão. [A]
2. Equilíbrio do pêndulo: nem largar o volante (push cego), nem virar fiscal de vírgula que mata a velocidade. O que sustenta a velocidade são práticas de XP: refatoração contínua, testes, CI, revisão, mudanças pequenas e incrementais. [A]
3. O agente não conhece o contexto do sistema: quais tabelas vão crescer, qual endpoint precisa de 80 ms, onde precisa de transação, idempotência, lock, auditoria, dado sensível. A LLM deve perguntar ou registrar esse contexto antes de decidir. [A/D]
4. Exemplo clássico: `SELECT *` que funciona com 300 linhas e derruba produção com um milhão. Pense em volume real antes de aprovar query. [A]
5. Use o agente para trabalho braçal de shell/servidor (instalar serviços, Docker, firewall, kernel, logs); o humano revisa direção e risco. [A]
6. Antes de dar algo como pronto, responda: aguenta carga? está legível? seguro? fácil de manter? conversa com o resto? resolve o problema certo? Se não, saiba dizer por quê e como corrigir. [A]
7. Aproveite a fase de preços subsidiados: use intensamente agora e reavalie se o preço mudar. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| VS Code é o novo cartão perfurado | Cada era tem seu mecanismo de input; o atual é o agente | abr/2026 | Sim |
| Claude Code virou o novo terminal dele | Não tem mais paciência para trabalho braçal de shell | abr/2026 | Sim |
| A virada de qualidade foi no fim de 2025 | Modelos melhores, cache de prompt, tool calling, interfaces de agente | abr/2026 | Sim |
| Entre 2023 e 2024 IA era útil só para experiente "segurar o bicho na coleira" | Alucinação, loops, contexto perdido | retrospectiva | Histórico |
| Ciência da Computação importa mais agora | Júnior sem base terceiriza ignorância; com base, aprende mais rápido | abr/2026 | Sim |
| Prompt é interface, como framework e IDE | Programar = instruir a máquina dentro de restrições reais | abr/2026 | Sim |
| "Não é sustentável" não muda nada hoje | Não há ação prática; reavaliar se preços mudarem | abr/2026 | Opinião; postura pragmática |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code (plano Max 20x) | Agente principal / "novo terminal" | Código e administração de servidor | Push cego | Linux | Atual |
| Codex (plano Pro) | Agente secundário | — | — | — | Atual |
| OpenCode | Agente open source | — | — | — | Atual |
| VS Code | Editor | Leitura/ajuste pontual | Como centro do trabalho | Qualquer | Atual, papel reduzido |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para revisar cada linha gerada, ele diria que isso mata o ganho; melhor confiar em testes, CI e revisão de direção. [A]
- Se o PM pedir para a LLM subir direto para produção sem revisão, ele diria que isso é terceirizar responsabilidade. [A]
- Se uma query ou endpoint for aprovado só porque "funciona local", ele perguntaria pelo volume de produção. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a distinção entre "input de código" e "engenharia de software" é o ponto central e correto.
- **Concordo em parte:** "aproveite o subsídio sem pudor" é estratégia pessoal; para o PM, convém monitorar custo de uso de LLM (ele mesmo criou o ai-usagebar em maio). [D]
- **Discordo / alternativa:** o PM não tem o fundamento que o Akita exige; a solução prática é a LLM explicar trade-offs em linguagem simples e o PM decidir com base nisso, enquanto aprende os fundamentos aos poucos. [C]

## Termos explicados para o PM
- **Cartão perfurado:** cartão de papel com furos que era o jeito de passar programas ao computador nos anos 1950–70.
- **Tech lead / PO / QA:** líder técnico, dono do produto, responsável por testar qualidade.
- **Idempotência:** fazer a mesma operação duas vezes dá o mesmo resultado (ex.: cobrar uma vez só mesmo se o botão for clicado duas vezes).
- **Latência:** tempo de resposta.

## Ligações
- RANT: o Akita abriu as pernas pra IA?? (24/02/2026): https://akitaonrails.com/2026/02/24/rant-o-akita-abriu-as-pernas-pra-ia/
- Migrando meu Home Server com Claude Code (31/03/2026, fora do lote): https://akitaonrails.com/2026/03/31/migrando-meu-home-server-com-claude-code/
- Akitando #80 (2020): https://akitaonrails.com/2020/06/04/akitando-80-o-guia-hardcore-de-introducao-a-computacao/ (cartão `akitando-080.md`)
- Akitando #86 (2020): https://akitaonrails.com/2020/10/23/akitando-86-o-computador-de-turing-e-von-neumann-por-que-calculadoras-nao-sao-computadores/
