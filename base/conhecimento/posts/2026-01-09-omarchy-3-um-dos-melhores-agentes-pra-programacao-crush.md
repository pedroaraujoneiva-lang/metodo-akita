# Omarchy 3 - Um dos Melhores Agentes pra Programação: Crush

- **Fonte:** https://akitaonrails.com/2026/01/09/omarchy-3-um-dos-melhores-agentes-pra-programacao-crush/
- **Data:** 09/01/2026 · **Tipo:** post (primeiras impressões)
- **Situação em 2026:** Atual · marca a virada de opinião dele: agentes + modelos de fronteira resolveram o mesmo desafio de Zig que falhou em maio/2025.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Com o agente Crush e o Claude Opus 4.5, ele refatorou scripts do blog sem introduzir bugs e terminou o chat em Zig 0.15 + llama.cpp que nenhum LLM conseguiu em 2025, compilando, rodando, corrigindo segfault e vazamento de memória, por ~US$ 8.

## Quando a LLM deve consultar este cartão
- Escolher agente de código em 2026.
- Começar a trabalhar num projeto existente (gerar AGENTS.md).
- Calibrar a expectativa do PM: o que mudou de 2025 para 2026.

## Regras práticas
1. Ao entrar num projeto, deixe o agente analisar o código e escrever um `AGENTS.md` com o resumo (estrutura, comandos, convenções); revise. Ele descobriu até um script que o próprio Akita esquecia de usar. [A]
2. Peça refatorações focadas ("refatore este script"), e verifique que o agente rodou a versão modificada para checar que continua funcionando. [A]
3. Bom resultado de refatoração = só o necessário, sem código desnecessário, mais idiomático, com checagem de erro e constantes separadas; pode até achar bugs. [A]
4. Para linguagem/versão nova, o agente deve consultar a documentação atual e iterar com o compilador (`zig build`, ler erro, corrigir) até gerar o binário. [A]
5. "Compila" não é "funciona": rode o binário; se falhar (segfault), mande o agente executar e investigar. [A]
6. Acompanhe o custo da sessão; US$ 5-8 para uma tarefa difícil é aceitável quando entrega resultado, ao contrário de 2025. [A]
7. Revise o PR/commit gerado (ele mostra o diff publicamente). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Aider "parou no tempo" comparado a Cursor/Windsurf | — | Jan/2026 | Opinião de época |
| Crush e OpenCode já estão muito bons para o dia a dia | Testes no blog e no Zig | Jan/2026 | Sim (ver comparativo de 24/01) |
| "Finalmente as ferramentas e LLMs chegaram num ponto prático"; salto grande sobre 2025 | Mesmo desafio que falhou | Jan/2026 | Sim |
| Apps de terminal (TUI) são mais interessantes hoje para ferramentas de dev | Charm (BubbleTea, Gum) | 2026 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Crush (Charm) | Agente de código TUI | Dia a dia, qualquer modelo | — | Terminal, Linux (Omarchy) | Atual |
| OpenCode | Agente open source | Alternativa | — | Terminal | Atual |
| Claude Opus 4.5 | Modelo | Tarefas difíceis | Orçamento apertado | API/OpenRouter | Atual (jan/2026) |
| Omarchy 3 | Distro Linux do DHH | Ambiente dele | — | Arch | Atual |
| Hugo | Blog estático | — | — | — | Atual |
| Zig 0.15 | Linguagem | Experimentos | Produção | — | Mudou API de IO |

## Como o Akita decidiria (heurísticas)
- Se o PM trouxer um projeto existente, ele começaria pedindo ao agente um `AGENTS.md` do projeto e refatorações pequenas para ganhar confiança. [D]
- Se o código compila mas quebra ao rodar, ele mandaria o agente executar e depurar o erro real. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** fluxo AGENTS.md → tarefas focadas → agente roda e verifica → humano revisa diff.
- **Concordo em parte:** "um dos melhores agentes" é impressão inicial de um dia; no comparativo de 24/01 ele detalha prós e contras.

## Termos explicados para o PM
- **AGENTS.md:** arquivo com instruções e resumo do projeto que o agente lê em toda sessão.
- **TUI:** aplicativo com interface no terminal.
- **Segmentation fault:** o programa tentou acessar memória que não devia e caiu.
- **Memory leak:** memória reservada que nunca é liberada.

## Ligações
- Quando LLMs não Funcionam pra Programar? (2025, o mesmo desafio falhando) · https://akitaonrails.com/2025/05/01/quando-llms-nao-funcionam-pra-programar-um-caso-de-uso-mais-real/
- AI Agents: Garantindo a Proteção do seu Sistema · https://akitaonrails.com/2026/01/10/ai-agents-garantindo-a-protecao-do-seu-sistema/
- AI Agents: Instalando LSPs pro Crush · https://akitaonrails.com/2026/01/21/ai-agents-instalando-lsps-pro-crush/
