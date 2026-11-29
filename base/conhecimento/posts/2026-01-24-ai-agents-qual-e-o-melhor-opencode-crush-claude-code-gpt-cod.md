# AI Agents: Qual é o melhor? OpenCode, Crush, Claude Code, GPT Codex, Copilot, Cursor, Windsurf, Antigravity?

- **Fonte:** https://akitaonrails.com/2026/01/24/ai-agents-qual-e-o-melhor-opencode-crush-claude-code-gpt-codex-copilot-cursor-windsurf-antigravity/
- **Data:** 24/01/2026 · **Tipo:** ensaio/análise
- **Situação em 2026:** Atual · o conceito de "harness" e o custo de skills no system prompt seguem válidos; o ranking de ferramentas muda.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Todo agente é system prompt + ferramentas + formato de edição + laço; cada fabricante treina seu modelo no próprio "harness", então Claude rende mais no Claude Code e GPT no Codex CLI, e skills/MCPs ajudam mas custam tokens em toda sessão.

## Quando a LLM deve consultar este cartão
- Escolher agente/ferramenta para o PM.
- Decidir quantas skills, MCPs e plugins instalar.
- Explicar por que o mesmo modelo se comporta diferente em ferramentas diferentes.

## Regras práticas
1. Para tirar o máximo de Claude, use Claude Code; de GPT, use Codex CLI (ou parceiros com o mesmo harness). [A]
2. Não instale toda skill que aparecer: cada uma custa ~80-250 tokens no system prompt de toda sessão (50 skills ≈ 4k-12,5k tokens), mesmo sem usar. [A]
3. Lembre que tudo é prompt: skills, regras, AGENTS.md entram como texto no contexto; não há mágica proprietária além disso e do treino no harness. [A]
4. Escolha por teste técnico no seu projeto, não por opinião alheia. [A]
5. Se você valoriza não ficar preso a fornecedor, use agentes abertos (Crush, OpenCode) com modelos fortes ou abertos (GLM, MiniMax). [A]
6. Elementos do system prompt público do Codex que valem como boas práticas: ser conciso; editar com patch (não `sed`/`echo`); buscar com `rg`; obedecer AGENTS.md; usar plano para tarefas de vários passos; nunca fazer `git commit` sem ordem explícita. [A, citando o Codex]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Continua no Crush; usa Claude Code pontualmente | Claude via Crush está muito bom para ele | Jan/2026 | Opinião (em 2026 ele usa muito Claude Code nos projetos de vibe code) [D] |
| Skills da Anthropic "não têm nada muito interessante" | São para Word/PDF etc. | Jan/2026 | Opinião |
| "Guerra dos agentes" como guerra dos navegadores; open source vai correr atrás | Harness proprietário | Jan/2026 | Plausível |
| Não existe modelo verdadeiramente aberto, só "grátis" | Pesos sem dados/treino | 2026 | Sim, para a maioria [C] |
| Estamos numa bolha de IA | — | 2026 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Agent Skills (Anthropic) | Pacotes de instruções/scripts que o agente chama | Necessidades específicas | Instalar em massa | Claude Code, Crush, outros | Atual |
| Codex CLI | Agente da OpenAI com harness próprio (apply_patch, rg, update_plan) | Modelos GPT | — | Terminal | Atual |
| Claude Code | Agente da Anthropic | Modelos Claude | — | Terminal | Atual |
| Crush / OpenCode | Agentes abertos | Independência de fornecedor | Quando precisa do harness proprietário | Terminal | Atual |
| Cursor, Windsurf, Copilot, Antigravity | IDEs/assistentes | — | — | IDE | Atual |

## Receitas e comandos
```bash
cd ~/.config/crush/ && git clone https://github.com/anthropics/skills.git anthropic_skills && ln -s anthropic_skills/skills skills
# crush.json: "options": { "skills_paths": ["~/.config/crush/skills"] }
```

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "qual agente usar?", ele responderia "depende do modelo que dá melhor resultado no seu projeto; use o harness desse fabricante, ou um agente aberto se quer independência". [A]
- Se o PM quiser instalar dezenas de plugins, ele mostraria o custo em tokens por sessão. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** harness importa; skills custam contexto; testar no próprio projeto.
- **Concordo em parte:** ferramentas carregam skills de forma preguiçosa (só metadados no início), então o custo existe mas é menor que carregar tudo; a conta dele é de metadados, correta [C].

## Termos explicados para o PM
- **Harness:** o "arreio" do modelo: prompt, ferramentas, formato de edição e laço de execução.
- **Skill:** pacote de instruções e scripts que o agente usa quando a tarefa pede.
- **Patch:** descrição das mudanças num arquivo.

## Ligações
- Hello World de LLM (como agentes funcionam) · https://akitaonrails.com/2025/04/25/hello-world-de-llm-criando-seu-proprio-chat-de-i-a-que-roda-local/
- Omarchy 3 - Crush · https://akitaonrails.com/2026/01/09/omarchy-3-um-dos-melhores-agentes-pra-programacao-crush/
