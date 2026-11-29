# Seu Próprio Co-Pilot Gratuito Universal que funciona Local: AIDER-OLLAMA-QWEN

- **Fonte:** https://akitaonrails.com/2025/04/25/seu-proprio-co-pilot-gratuito-universal-que-funciona-local-aider-ollama-qwen/
- **Data:** 25/04/2025 · **Tipo:** tutorial + opinião
- **Situação em 2026:** Atual (princípios) / Datado (ferramenta) · a disciplina de revisão (sem auto-commit, um teste por vez, rodar e devolver o erro) segue no fluxo dele em 2026; o Aider foi trocado por agentes como Crush, OpenCode e Claude Code em jan/2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
LLM é só mais uma ferramenta: com Aider (aberto, multi-modelo, "watch files"), auto-commit desligado, pedidos pequenos e revisão humana, um programador tira proveito real, inclusive com modelo local via Ollama; pedir "faça tudo de uma vez" queima dinheiro e gera lixo.

## Quando a LLM deve consultar este cartão
- Configurar um agente de código (qualquer um) para trabalhar com o PM.
- Decidir o tamanho de cada pedido ao agente e como revisar.
- Escolher entre modelo pago, modelo local ou combinação (arquiteto + editor).
- Pedir testes unitários a uma IA.
- Explicar ao PM de onde vem a "mágica" das ferramentas (prompts de sistema + comandos).

## Regras práticas
1. **Desligue o commit automático** do agente (`auto-commits: false`). Revise as mudanças e organize commits de verdade; o agente diz que refatorou, mas nem sempre acertou, e o commit sobe errado. [A]
2. **Peça uma coisa pequena por vez.** Para testes, um método por vez: gerar um teste, rodar, se passar e o código estiver limpo, seguir. "Faz teste pra tudo de uma vez" gerou 800 linhas cheias de mocks, não rodou e gastou ~US$ 3 em 30 min sem resolver. [A]
3. **Rode e devolva o erro real ao agente** (`/run python -m unittest ...`) em vez de descrever o erro de cabeça. [A]
4. Se o agente insiste em mexer onde não precisa e ignora o erro trivial, pare de insistir: reduza o escopo (um método, um comentário) ou conserte você mesmo. [A, do anti-padrão · D conduta]
5. Use o fluxo "comentário + gatilho": escreva no editor um comentário com o pedido junto do código e salve; o agente em outro terminal aplica. Desfazer é `git checkout`/undo. [A]
6. Coloque convenções do projeto num arquivo (`CONVENTIONS.md`); ferramentas injetam isso no prompt. Não há outro mecanismo: é prompt. [A]
7. Para problema difícil, separe "arquiteto" (modelo que raciocina e descreve o plano) de "editor" (modelo que escreve código); custa mais, use só quando um modelo sozinho está sofrendo. [A]
8. Acompanhe o custo por mensagem/sessão; centralize créditos num agregador (OpenRouter) para trocar de modelo sem várias contas. [A]
9. Com modelo local (Ollama), confira se a GPU está sendo usada (senão roda lento na CPU) e aumente a janela de contexto (padrão 2k é pouco). [A]
10. Use o modo verboso para ver o que a ferramenta manda ao modelo; é assim que se entende e se depura. [A]
11. Leia a documentação da ferramenta e, quando ela falha, o código-fonte e as issues (ele achou assim que o certo é `ollama_chat/` e não `ollama/`). [A]
12. Agente só deve rodar comandos limitados e checados, nunca fora do diretório do projeto. Ferramenta aberta é auditável; fechada é "confia no pai". [A]
13. Chat web (ChatGPT/Claude/Gemini colando arquivos) é ruim para projeto: mistura arquivos, repete erros corrigidos, chuta caminhos e versões porque não roda nada, degrada com muitos arquivos e gasta créditos re-explicando. Use ferramenta que lê o repositório e roda comandos. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Funcionário virtual", "projeto inteiro sem saber programar" é balela | Experiência com chat web | Abr/2025 | Ele mantém a ideia em 2026 (vibe coding sem saber programar dá lixo), mas reconhece que com agentes e alguém experiente sai produto inteiro [D] |
| Auto-commit é coisa de amador; ponto negativo para júnior | Commit sem revisão sobe erro | 2025 | Sim |
| Gemini e Claude superiores ao GPT-4o em código; OpenAI melhor em respostas "verbais" | Experiência pessoal | Abr/2025 | Datado; ranking muda (ver cartões de 2026) |
| Qwen 2.5 Coder é o melhor aberto, mas mais lento que Gemini | Teste local | Abr/2025 | Superado por Qwen3, GLM etc. |
| Bom programador aprende pontos fortes/fracos, como controlar e criar contingências | — | Atemporal | Sim |
| Desdém por "prompt engineering" de curso, mas prompt bem feito (qualidade, não tamanho) é o principal | Guias da Microsoft e Google valem | 2025 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Aider | Agente de código no terminal, multi-LLM, watch-files, modo arquiteto | Pair programming com qualquer editor | Pedidos gigantes | Python ≥ 3.12, Linux/macOS | Ainda existe; ele migrou para Crush/OpenCode/Claude Code [D] |
| LiteLLM | Abstrai APIs de vários LLMs | Por baixo do Aider | — | Python | Atual |
| Ollama | Servidor local de modelos | LLM local com GPU 24 GB | Sem GPU (lento) | Linux (Arch: `ollama ollama_cuda`) | Atual |
| OpenRouter | Uma conta para vários provedores | Testar modelos | — | Web/API | Atual |
| Gemini 2.5 Pro, Claude 3.7 Sonnet, GPT-4o/o1/o3-mini | Modelos pagos | — | — | API | Gerações seguintes em 2026 |
| Qwen 2.5 Coder 32B | Modelo local de código | Pedidos pequenos | — | 24 GB VRAM | Superado |
| NeoVim | Editor dele | — | — | Linux | Atual |

## Receitas e comandos
```bash
python -m pip install aider-install && aider-install
# ~/.aider.conf.yml (a partir do sample.aider.conf.yml): auto-commits: false
aider --watch-files                                   # comentário "... AI!" no editor dispara
aider --watch-files --architect --editor-model gemini # arquiteto + editor
yay -S ollama ollama_cuda
OLLAMA_FLASH_ATTENTION=1 OLLAMA_CONTEXT_LENGTH=8192 ollama serve
export OLLAMA_API_BASE=http://127.0.0.1:11434
ollama pull qwen2.5-coder:32b
# ~/.aider.model.settings.yml:  - name: ollama/qwen2.5-coder:32b  extra_params: {num_ctx: 65536}
aider --model ollama_chat/qwen2.5-coder:32b          # ollama_chat/, não ollama/
aider --model openrouter/openai/gpt-4o
```
Dentro do chat: `/add arquivo`, `/run comando` (joga a saída no chat), `/web url`, `/git ...`. (Aider v0.82, abril de 2025.)

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "gera os testes do projeto todo", ele dividiria em um teste por método, rodando cada um. [A]
- Se o agente quiser commitar sozinho, ele desligaria e revisaria o diff. [A]
- Se um modelo está patinando num problema, ele trocaria de modelo ou usaria arquiteto + editor, antes de insistir no mesmo prompt. [A]
- Se o PM perguntar "qual ferramenta é a melhor?", ele responderia que depende e que o bom é conhecer pontos fortes e fracos e ter contingência (inclusive modelo local). [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** todas as regras de disciplina (sem auto-commit, passos pequenos, rodar e devolver erro, auditar comandos). Valem para qualquer agente.
- **Concordo em parte:** "um teste por método" é ótimo para agentes fracos/locais; agentes de 2026 conseguem lotes maiores de testes com qualidade, desde que haja revisão e os testes rodem a cada passo. O próprio Akita em 2026 entrega projetos com centenas de testes feitos com agentes.
- **Discordo / alternativa:** o veredito "balela" envelheceu; ver "RANT: IA acabou com os programadores?" (2026), onde ele ajusta a posição.

## Termos explicados para o PM
- **Auto-commit:** o agente salvar no histórico do Git sozinho, sem você revisar.
- **Diff:** a lista do que mudou entre a versão anterior e a nova.
- **Modo arquiteto/editor:** um modelo planeja em texto, outro escreve o código.
- **Rate limit:** limite de pedidos por minuto que o provedor permite.
- **Mock:** objeto falso usado em teste para simular uma dependência; em excesso, o teste deixa de testar algo real.

## Ligações
- Hello World de LLM · https://akitaonrails.com/2025/04/25/hello-world-de-llm-criando-seu-proprio-chat-de-i-a-que-roda-local/
- Testando LLMs com Aider na RunPod · https://akitaonrails.com/2025/04/27/testando-llms-com-aider-na-runpod-qual-usar-pra-codigo/
- AI Agents: Qual é o melhor? (2026) · https://akitaonrails.com/2026/01/24/ai-agents-qual-e-o-melhor-opencode-crush-claude-code-gpt-codex-copilot-cursor-windsurf-antigravity/
