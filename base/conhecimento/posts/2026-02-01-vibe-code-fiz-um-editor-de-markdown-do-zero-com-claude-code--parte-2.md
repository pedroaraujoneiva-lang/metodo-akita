# Vibe Code: Fiz um Editor de Markdown do zero com Claude Code (FrankMD) PARTE 2

- **Fonte:** https://akitaonrails.com/2026/02/01/vibe-code-fiz-um-editor-de-markdown-do-zero-com-claude-code-frankmd-parte-2/
- **Data:** 01/02/2026 · **Tipo:** relato de processo (post-mortem)
- **Situação em 2026:** Atual · é o retrato do fluxo dele com Claude Code e a primeira vez que ele admite o "developer 10x" (para quem já é sênior).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita
- **Nota de arquivo:** slug igual ao da Parte 1 até 60 caracteres; sufixo `-parte-2` adicionado para não sobrescrever.

## Em uma frase
Com Claude Code (plano Max) ele fez em ~30 h o que levaria ~200 h (6-7x mais rápido): 130+ PRs, ~33 mil linhas, ~70% de cobertura; mas metade do trabalho foi refatorar a bagunça de "estagiário" (CSS e JS em arquivos gigantes, rotas não-REST), corrigir bugs, adicionar testes e parar de reinventar a roda.

## Quando a LLM deve consultar este cartão
- Planejar um projeto médio com agente (especialmente Rails).
- Escrever o CLAUDE.md/AGENTS.md antes de começar.
- Relatar um bug ao agente (ou o PM relatar a você).
- Decidir plano de assinatura x API.

## Regras práticas
1. **Escreva o CLAUDE.md (ou CONTRIBUTING.md) no início** com arquitetura e convenções; sem isso o agente faz como estagiário (ex.: em Rails, não usou rotas RESTful e ele teve um refactor de ~1000 linhas). [A]
2. **Peça explicitamente para manter arquivos pequenos e separados por domínio**; o agente acumula tudo num arquivo (CSS de 1000+ linhas, JS de 4-5 mil) enquanto "funciona". [A]
3. **Funcionalidades pequenas, cada uma com abstração correta e testes imediatos; refatore periodicamente.** As três regras do vibe coding são as mesmas da programação tradicional. [A]
4. **Não pare de olhar:** quando ele foi ver YouTube e só aprovava permissões, a qualidade desandou. [A]
5. **Não reinvente a roda:** horas brigando com syntax highlight num textarea customizado se resolveram trocando por um componente pronto (CodeMirror). [A]
6. **Grandes refatorações com LLM vão bem se houver boa suíte de testes.** [A]
7. **Ao relatar bug, dê evidência:** o que parou, qual elemento, qual mensagem exata, o que fez antes, o que mudou, logs do servidor, comando para reproduzir. "Parou de funcionar" não serve nem para humano nem para LLM. [A]
8. Quando não se sabe em qual commit o bug entrou, faça bisect (o Claude propôs testar commit a commit). [A]
9. Se o agente fica em tentativa e erro no mesmo lugar sem progresso, pare e pense na causa externa (ex.: `.gitignore` com `notes/` fazia o Tailwind ignorar `app/views/notes/`; 2 horas perdidas). [A]
10. **Performance precisa ser pedida:** o agente fez auto-save a cada tecla e estatísticas agressivas; especifique como quer (debounce, só atualizar preview se visível). [A]
11. Peça checagens periódicas de vazamentos (Claude deixa `setTimeout` sem `clearTimeout`), segurança e código morto após cada refatoração. [A]
12. Vigie consistência: o agente mudou uma funcionalidade de server-side para client-side sem motivo; pergunte "por quê?". [A]
13. Use LLM para i18n e para renomear o projeto inteiro (rebranding): ela diferencia texto, variável e código muito bem. [A]
14. Escolha o plano certo: o plano Max do Claude Code (~US$ 100/mês) é muito mais barato que o mesmo modelo por API (US$ 100 em 2-3 h via OpenRouter). Ao bater o limite, descanse em vez de trocar para API. [A]
15. Não trabalhe em hiperfoco por 30 h em 3 dias; o certo seria em 5 dias. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Finalmente chegamos ao elusivo Developer 10x. Basta que você seja sênior primeiro." | 6-7x mais rápido | Fev/2026 | Marco da mudança de opinião [D] |
| A maior parte do vibe coding é refatoração, correção e testes | Metade do projeto | 2026 | Sim |
| Código sem assistência humana sai na pior qualidade possível | Teria CSS de 2000 linhas, JS de 8000, zero testes, "castelo de cartas" | 2026 | Sim |
| LLM brilha em i18n e tradução | — | 2026 | Sim |
| Escopo bem documentado (editor) é ~90% fácil; app científico seria bem mais difícil | — | 2026 | Sim |
| 33 mil linhas é projeto pequeno; grandes têm 300 mil+ | — | 2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code (plano Max 5x) | Agente principal | Projetos longos | — | Terminal | Atual |
| Rails 8 RESTful resources | Rotas | Sempre em Rails | — | — | Atual |
| Hotwire/Stimulus | JS em Rails | — | — | — | Atual |
| CodeMirror | Editor de código no navegador | Syntax highlight, numeração | — | Navegador | Atual |
| Tailwind (respeita `.gitignore`) | CSS | — | — | — | Atual |
| git bisect | Achar commit que introduziu bug | Regressões | — | — | Atual |
| Tokei | Contar linhas | — | — | CLI | Atual |

## Como o Akita decidiria (heurísticas)
- Antes de começar um projeto com agente, ele escreveria as regras de arquitetura e convenções num arquivo lido pelo agente. [A]
- Se uma funcionalidade "artesanal" virar um poço de bugs, ele trocaria por biblioteca consolidada. [A]
- Se o PM disser "parou de funcionar", ele pediria passos, mensagem exata e o que mudou. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** praticamente tudo; o item 1 (CLAUDE.md desde o início) é o conselho mais valioso para o projeto do PM.
- **Concordo em parte:** "6-7x" é estimativa dele para quem já sabe Rails; para um PM não-dev, o ganho depende de ter alguém que revise.

## Termos explicados para o PM
- **RESTful:** convenção de URLs e verbos HTTP (GET, PATCH, DELETE) por recurso; em Rails vem quase de graça.
- **Debounce:** esperar a pessoa parar de digitar antes de salvar/processar.
- **Bisect:** busca binária no histórico para achar o commit culpado.
- **Débito técnico:** "dívida" de código mal organizado que cobra juros em manutenção.

## Ligações
- FrankMD Parte 1 · https://akitaonrails.com/2026/02/01/vibe-code-fiz-um-editor-de-markdown-do-zero-com-claude-code-frankmd-part-1/
- Vibe Code: TV Clipboard · https://akitaonrails.com/2026/01/28/vibe-code-eu-fiz-um-appzinho-100-com-glm-4-7-tv-clipboard/
