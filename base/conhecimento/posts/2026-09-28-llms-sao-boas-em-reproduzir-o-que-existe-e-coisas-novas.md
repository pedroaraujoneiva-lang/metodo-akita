# Os Limites das LLMs: Boas em reproduzir o que existe. Caras pro que não existe

- **Fonte:** https://akitaonrails.com/2026/09/28/llms-sao-boas-em-reproduzir-o-que-existe-e-coisas-novas/
- **Data:** 28/09/2026 · **Tipo:** ensaio (com dados de projetos próprios e pesquisa)
- **Situação em 2026:** Atual · é a tese dele sobre os limites das LLMs, sustentada por 4 projetos e pesquisas (GSM-Symbolic, LiveCodeBench, ARC-AGI, METR).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
LLMs reproduzem muito bem o que é público (CRUD, integrações, mashups, forks); em problemas inéditos, sem referência nem oráculo, viram "força bruta direcionada" cara, giram e regridem; o modelo não aprende com suas sessões, então o ativo que acumula é seu (contexto, testes, documentação).

## Quando a LLM deve consultar este cartão
- Estimar prazo/viabilidade de um projeto com IA: é reprodução (rápido) ou inédito (caro)?
- O agente começou a girar (tenta, reverte, tenta de novo) sem avançar.
- Trabalhar com código privado, legado ou domínio sem documentação pública.
- PM pergunta se a IA "aprende" com o projeto ou se vai substituir programadores.

## Regras práticas
1. Classifique o problema antes: se já foi resolvido publicamente (existe mapa), espere velocidade; se é inédito, espere lentidão, giro e custo alto. [A]
2. Quando o agente girar, dê-lhe um oráculo: um resultado de referência a igualar (imagem, trajetória gravada, emulador exato, testes). Sem definição de "certo", ele gira indefinidamente. [A]
3. Caçe material de referência (projeto abandonado, paper, disassembly, port manual) e ponha no contexto; isso "aquece a distribuição". [A]
4. Reconheça o giro: mensagens de "tentativa revertida", hipóteses fechadas sem avanço, tokens subindo sem progresso. Pare e mude de abordagem (ou de problema). [A]
5. Peça ao agente para auditar as conclusões das sessões anteriores (uma geração nova reverteu conclusões exageradas da anterior). [A]
6. Faça QA visual você mesmo quando o resultado é visual; agentes não percebem glitches gráficos sozinhos. [A]
7. Otimização profunda depende de invariantes que só o humano conhece ("este registrador é sempre índice de objeto"); forneça-as ao agente. [A]
8. O modelo é um arquivo congelado; suas sessões não o ensinam. Documente decisões, testes, CLAUDE.md/AGENTS.md: é o único ativo que acumula. [A]
9. Em código maduro e privado, IA pode até deixar devs experientes mais lentos (METR: −19% contra expectativa de +24%); meça no seu caso. [A]
10. Benchmarks em código público famoso (SWE-bench: Python, 12 repositórios) medem o território com mapa; desconfie da extrapolação. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| LLM vai substituir a parte do trabalho que é reprodução | CRUD, formulários, migrações já existem mil vezes no treino | set/2026 | Sim (opinião fundamentada) |
| O inédito continua humano | invariantes não publicadas; sem teste que defina "certo" | — | Sim |
| 81,5% da atividade do GitHub é privada | Octoverse 2025; modelos são cegos para o fechado | — | Fato citado |
| COBOL legado não vai ser resolvido tão cedo | quase todo código é privado | revisão de opinião dele | Opinião |
| AlphaEvolve, o3, AlphaGo = força bruta direcionada com verificador barato | novidade sai, mas cara | — | Sim |
| IA treinando IA (RL) só funciona com recompensa verificável e gera arquivo novo congelado | AlphaZero, DeepSeek-R1-Zero | — | Sim |
| Retornos de escala do pré-treino encolheram | Reuters 2024, Sutskever NeurIPS 2024 | — | Sim |
| A indústria de IA deve ao open source | treinou no patrimônio público sem pagar | — | Opinião |
| nes-to-sms pausado | 349 commits, 4 meses, 4 gerações de Claude; só SMB (com disassembly pública) ficou pronto | set/2026 | Fato |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| The Stack v2 (BigCode) | Dataset público de código | Entender o que o modelo viu | — | — | Atual |
| ARC-AGI, GSM-Symbolic, GSM1k, LiveCodeBench | Testes de generalização | Avaliar raciocínio vs memorização | — | — | Atual |
| Emulador ciclo-exato, frame-diff | Oráculo | Projetos de baixo nível | — | — | Atual |
| Ghidra | Engenharia reversa | Reconstruir código | — | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir algo que nunca foi feito publicamente, ele avisaria do custo e procuraria primeiro um oráculo e referências. [A]
- Se o projeto é um mashup de peças conhecidas, ele seguiria rápido com o agente. [A]
- Se o agente gira por dias, ele pausaria e mudaria para um problema com referência (como fez trocando nes-to-sms por gg-to-sms). [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a distinção reprodução vs inédito é a melhor heurística para planejar trabalho com agentes.
- **Concordo em parte:** "o modelo não aprende" vale para os pesos; memória externa (ai-memory, docs) dá continuidade prática, que ele mesmo recomenda.
- **Discordo / alternativa:** nada.

## Termos explicados para o PM
- **Oráculo:** referência que diz se o resultado está certo.
- **Contaminação:** a prova estava nos dados de treino.
- **Força bruta direcionada:** tentativa e erro guiada pelo modelo, sem "insight".
- **Pesos congelados:** o modelo publicado não muda com o uso.
- **Steelman:** responder à melhor versão do argumento contrário.

## Ligações
- Cartão 2026-09-07 (NES→SMS), 2026-10-13 (engenharia reversa com IA), 2026-09-09 (Navier-Stokes e Hugging Face).
