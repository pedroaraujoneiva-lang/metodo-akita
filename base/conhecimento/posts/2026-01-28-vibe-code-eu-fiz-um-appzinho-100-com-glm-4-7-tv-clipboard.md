# Vibe Code: Eu fiz um appzinho 100% com GLM 4.7 (TV Clipboard)

- **Fonte:** https://akitaonrails.com/2026/01/28/vibe-code-eu-fiz-um-appzinho-100-com-glm-4-7-tv-clipboard/ · código: https://github.com/akitaonrails/tvclipboard
- **Data:** 28/01/2026 · **Tipo:** relato de projeto / tutorial de processo
- **Situação em 2026:** Atual · é o retrato mais detalhado do fluxo dele com agentes em 2026 e uma aula de "o que falta depois que funciona".
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Um app simples (clipboard celular → TV via QR Code e WebSocket, em Go) "funcionou" em 1 hora e 10 commits; os outros 90% do tempo (12 h, 43 commits, ~250 prompts, ~US$ 40 com GLM 4.7 no Crush) foram sessão, segurança, concorrência, configuração, testes, limpeza e revisão, e mesmo assim revisões com Claude Code e GPT 5.2 Codex ainda acharam problemas.

## Quando a LLM deve consultar este cartão
- Qualquer projeto novo do PM feito com agente: este é o roteiro de "pronto de verdade".
- Revisar um app que "já funciona" para levá-lo a produção.
- Planejar o fluxo de commits, testes e revisão com agente.
- Explicar ao PM por que "funcionou" não é "acabou" (Pareto 80/20 ou 90/10).

## Fluxo de trabalho dele com o agente (o processo)
1. Prompts pequenos, uma funcionalidade por vez; checa se funciona e está correta; manda o agente fazer `git commit`; próxima funcionalidade. [A]
2. Testes desde o começo: o agente roda os testes, percebe sozinho que errou e corrige. "Todo feedback automatizado é importante pra LLM ter contexto." [A]
3. Escolheu linguagem com compilador, formatador, linter, testes e race detector embutidos (Go) justamente para dar feedback à LLM. [A]
4. Refatorações periódicas pedidas explicitamente (separar em pacotes, tirar JS inline, deduplicar, IIFE). [A]
5. Fica "atrás do ombro" do agente o tempo todo: "para tudo, tá errado", "desfaz e faz deste outro jeito", "você já errou isso antes". [A]
6. Ao final, revisão profunda com outro modelo (Claude Code focado em segurança e testes) e depois com um terceiro (GPT 5.2 Codex); cada um achou mais problemas. [A]
7. Interrompe o agente quando ele toma decisão errada (GPT 5.2 começou a reimplementar código morto; o GLM criou goroutine de limpeza desnecessária num FIFO). [A]
8. Commits do agente são aceitáveis, mas fique de olho: às vezes precisa juntar (squash) ou desfazer (`--amend`). [A]

## Regras práticas (o que vai além de "funcionar")
1. Pense em sessão: links de QR Code descartáveis e que expiram; tokens curtos com armazenamento no servidor quando for o caso. [A]
2. Separe responsabilidades em pacotes/módulos com testes no mesmo pacote. [A]
3. Mantenha um `Dockerfile` que funciona e configuração por variáveis de ambiente e argumentos de linha de comando, documentados no README. [A]
4. Cache busting em arquivos estáticos (versão na URL) para não caçar bug que é cache do navegador; confira se cobriu CSS também. [A]
5. Separe dev de produção: "localhost" não serve para o celular nem dentro do Docker; tenha uma configuração explícita de URL pública. "Funcionar significa funcionar fora da sua máquina." [A]
6. Javascript: nada no escopo global, fechar WebSockets, limpar timers (leaks), expor só o necessário. Ordem: primeiro funcionar, depois funcionar direito, depois rápido. [A]
7. Concorrência: rode o detector de race conditions (`go test -race`) e repita após cada mudança; servidor não pode dar `panic`; implemente graceful shutdown (SIGINT/SIGTERM). [A]
8. Segurança, assumindo todo usuário malicioso: sanitizar saída (usar `textContent`, não `innerHTML`, contra XSS); limite de tamanho de mensagem no backend; rate limiting; CORS/checagem de origem com "deny all, allow específico"; respeitar permissões do navegador; criptografia quando não houver TLS (Web Crypto só em HTTPS/localhost). [A]
9. Proteção contra DDoS de verdade fica num serviço na frente (Cloudflare); o rate limit na app é fallback. [A]
10. Não deixe a LLM escrever texto legal (licença): copie do site oficial. [A]
11. Cobertura de testes no backend e no frontend (ele levou o JS de 0 a 73%), linters (golangci-lint, ESLint). [A]
12. Remova código morto e testes órfãos quando muda um requisito; a LLM deixa sobras e não sabe se mantém o código ou tira o teste. [A]
13. A LLM não escolhe bibliotecas por você: com prompts pequenos ela escreve tudo do zero. Decida antes qual biblioteca/framework usar. [A]
14. Mensagens ao usuário sem texto fixo no código (i18n); tradução é algo em que a LLM vai bem. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Pareto: "funcionar" é 10-20% do esforço; o resto é o que importa | 1 h vs 12 h | Atemporal | Sim |
| Trabalhar com LLM é mentorar um "estagiário super motivado, cego e com memória de peixe": repete os mesmos erros no próximo projeto | Experiência | Jan/2026 | Sim (mitigável com AGENTS.md e regras persistentes [C]) |
| Um sênior de Go faria sozinho em metade do tempo | Estimativa | Jan/2026 | Opinião |
| "Não preciso contratar programador" é falácia; não-programador não deve pôr vibe code em produção sem revisão de programador experiente | Bugs sempre na primeira versão | 2026 | Sim |
| Topo da curva em S; não vai melhorar muito, o processo continuará o mesmo | Arquitetura igual desde transformers | Jan/2026 | Opinião contestável; ele mantém a tese apesar do salto que ele mesmo relatou em jan/2026 [C] |
| GLM 4.7 tem qualidade parecida com Opus/Codex/Gemini, mas é 2x+ mais lento e mais barato | Uso | Jan/2026 | Datado |
| Go: binário sem dependências, ferramental completo, stdlib rica, channels; "porque eu quero" | — | 2026 | Sim |
| Nunca comunique nada importante por WhatsApp | Desconfiança da empresa | Opinião | Opinião pessoal |
| Licença: permissiva (MIT/BSD) se não liga; GPL para restringir; AGPL se pode virar SaaS | — | Atemporal | Sim |
| Software nunca está finalizado | Três revisões, três rodadas de problemas | Atemporal | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Go (net/http, WebSockets, `-race`, `-coverprofile`, golangci-lint) | Backend simples | Serviços pequenos, binário único | — | Linux/Docker | Atual |
| JS puro + IIFE + ESLint | Frontend mínimo | App pequeno | App grande (use framework/TS) | Navegador | Atual |
| GLM 4.7 via OpenRouter + Crush | Agente que escreveu o código | Custo menor | Pressa | — | Jan/2026 |
| Claude Code (Opus 4.5), GPT 5.2 Codex | Revisão de segurança e testes | Revisão final | — | — | Jan/2026 |
| Docker / Docker Hub | Distribuir | Sempre | — | — | Atual |
| Cloudflare (DDoS, Zero Trust) | Proteger serviço exposto | Home server na internet | — | — | Atual |
| Web Crypto API (AES-GCM) | Ofuscar sem TLS | Rede local sem HTTPS | Substituir TLS | Navegador | Atual |
| LocalSend | Transferir arquivos na rede local | — | — | Multiplataforma | Atual |

## Receitas e comandos
```bash
git clone https://github.com/akitaonrails/tvclipboard.git && cd tvclipboard && git fetch --tags && git checkout v0.1  # versão "só funciona"
docker run -d --name tvclipboard -p 3333:3333 akitaonrails/tvclipboard:latest
go test -race ./... ; go test -coverprofile=cover.out ./...
# docker-compose: TVCLIPBOARD_PUBLIC_URL=https://clip.example.com ; TVCLIPBOARD_SESSION_TIMEOUT=...
```

## Como o Akita decidiria (heurísticas)
- Se o PM disser "já funciona, pode lançar", ele percorreria a lista: sessão, segurança, concorrência, config dev/prod, Docker, testes, limpeza, revisão por outro modelo. [A]
- Se o PM pedir um app pequeno, ele não usaria framework; se for app grande, usaria framework popular e bem documentado. [A]
- Se o agente "inventar" infraestrutura desnecessária (goroutine de limpeza, criptografia sem motivo), ele mandaria desfazer. [A]
- Se terminar um projeto com agente, ele pediria revisão a um modelo diferente antes de produção. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** praticamente todo o roteiro; é um checklist de produção excelente para o PM.
- **Concordo em parte:** "memória de peixe dourado" é real entre sessões, mas um `AGENTS.md`/`CLAUDE.md` com as lições do projeto (o que o Akita faz no FrankMD e no M.Akita Chronicles) reduz a repetição de erros.
- **Discordo / alternativa:** a previsão de estagnação contradiz o salto que ele mesmo descreve de 2025 para 2026; trate como opinião.

## Correções
| No original | Correto |
|---|---|
| "Transformers saiu em 2021" | O paper "Attention Is All You Need" é de 2017 |
| "O GPT original surgiu ao mesmo tempo que a bolha estourou (2022)" | O ChatGPT é de nov/2022; o GPT original é de 2018 |

## Termos explicados para o PM
- **Race condition:** duas tarefas mexendo no mesmo dado ao mesmo tempo e corrompendo o resultado.
- **XSS:** injetar script malicioso numa página que outros vão abrir.
- **Rate limiting:** limitar quantas requisições alguém pode fazer por segundo.
- **CORS / origem:** regras sobre quais sites podem usar os recursos do seu servidor.
- **Cache busting:** mudar o endereço do arquivo a cada versão para o navegador não usar a cópia velha.
- **Dead code:** código que ninguém usa mais.
- **Squash:** juntar vários commits num só.

## Ligações
- Vibe Code: Qual LLM é a MELHOR?? · https://akitaonrails.com/2026/01/29/vibe-code-qual-llm-é-a-melhor-vamos-falar-a-real/
- Vibe Code: Editor de Markdown com Claude Code (FrankMD) Parte 1 · https://akitaonrails.com/2026/02/01/vibe-code-fiz-um-editor-de-markdown-do-zero-com-claude-code-frankmd-part-1/
- [Akitando #11] Projetos: Aprendendo a Priorizar · https://akitaonrails.com/2018/09/18/akitando-11-projetos-aprendendo-a-priorizar/
