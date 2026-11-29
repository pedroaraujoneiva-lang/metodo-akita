# Como Driveclub e shadPS4 Quase Derrotaram a IA e a Mim: Como Aprender

- **Fonte:** https://akitaonrails.com/2026/04/23/driveclub-shadps4-e-ia-como-aprender/
- **Data:** 23/04/2026 · **Tipo:** ensaio (depuração com agentes + aprendizado)
- **Situação em 2026:** Atemporal · o método de depuração (baseline reproduzível, "shotgun", fases documentadas, rodízio de modelos, insistir na causa-raiz) e a resposta sobre como juniores aprendem independem da ferramenta.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Três a quatro dias, 31 fases, 44 commits e 6.867 linhas de anotações para descobrir que um bug de tela preta se resolvia com um inteiro de configuração (`readbacks_mode: 2`); a IA acelerou a busca, mas não descobriu sozinha, sugeriu parar várias vezes e entrou em loop: a perseverança e o entendimento da cadeia foram humanos.

## Quando a LLM deve consultar este cartão
- Depurar um bug difícil num sistema que ninguém do time conhece.
- O agente está em loop repetindo hipóteses ou sugerindo "aceitar e documentar".
- O PM pergunta como alguém aprende na era da IA, ou se a IA substitui o júnior.
- Decidir entre aceitar uma mitigação e buscar a causa-raiz.

## Regras práticas
1. **Sessão zero:** antes de investigar, garanta que a linha de base funciona e que o bug reproduz por comando em 100% das vezes. Sem isso, cada experimento é inconclusivo. [A]
2. **Técnica "shotgun":** não aprofunde uma hipótese de cada vez numa árvore enorme. Dispare em uma categoria inteira de uma vez (mudar todas as texturas, todos os buffers) e veja se algo reage; se nada reage, a categoria inteira está descartada em segundos. Só então desça no galho que reagiu. [A]
3. Sondas que não acham a resposta não são desperdício: são o mapa do sistema desconhecido. [A]
4. **Documente cada fase** (hipótese, o que tentou, o que aprendeu, por que não fechou) em arquivos no repositório; ele produziu 54 documentos. [A]
5. **Rodízio de modelos:** quando um agente entra em loop, troque para outro (Claude Code ↔ Codex) por algumas horas para trazer ângulos novos e depois volte para integrar. Se o agente repetir a mesma "solução" em sequência, mate a sessão e comece uma nova. [A]
6. A IA não descobre por iniciativa própria: você precisa saber pelo menos que a classe de problema existe ("feedback loop GPU→CPU", "readback") para guiá-la. Perguntar direto "conserta isso" traz respostas de fórum desatualizadas e erradas. [A]
7. Use a IA para agregar e acelerar: ler código em paralelo, indexar fóruns, compilar, parsear logs de 60 MB, cruzar documentos. [A]
8. Quando a IA sugerir "aceitar e documentar", avalie: muitas vezes é o certo; mas se a mitigação é cara, específica e não generaliza, a assimetria entre custo e entendimento aponta para algo mais fundo. Continue se ainda há a "coceira". [A]
9. Instrumentação de diagnóstico não é código de produção: não tente subir 15 mil linhas de probes como contribuição; publique como material de estudo. [A]
10. Informação técnica de projetos em evolução fica datada e contraditória (opções que mudam de booleano para enum); confira contra a versão instalada. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "A IA não faz tudo. A IA faz o que você pede." | Não tem iniciativa de domínio | abr/2026 | Sim |
| Sênior é quem já foi júnior em cada tópico e volta a ser júnior em cada domínio novo | Ele era júnior em PS4 no domingo | — | Atemporal |
| Para juniores: "Não pergunte. Mergulhe." e insista no porquê | Conhecer o terreno para reconhecer a resposta | — | Atemporal |
| Nenhum LLM sozinho fechou o problema | Ambos entraram em loop | abr/2026 | Sim (para sessões longas e difíceis) |
| Sugerir parar é comportamento correto da IA | Mitigações eram pontos legítimos de parada | — | Sim |
| Curiosidade antiga (vídeos sobre 6502, emuladores) rendeu juros | Vocabulário de base | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code + Codex (alternados) | Investigação longa | Quando um entra em loop | — | — | Atual |
| shadPS4 (`readbacks_mode`: Disabled/Relaxed/Precise) | Emulador PS4 | — | Precise em AMD (cai para < 12 FPS) | Linux | Em desenvolvimento ativo |
| Vulkan, SPIR-V, mprotect | Contexto técnico do bug | — | — | Linux | Atual |
| DriveClubFS | Extrair arquivos do jogo | — | — | .NET | Atual |

## Receitas e comandos
- Config por jogo: `{"GPU": {"readbacks_mode": 2}}` (Precise). Explicação: o jogo calcula exposição por um laço GPU→CPU; sem sincronizar a leitura, a CPU lê zeros e satura a exposição até ficar tudo preto. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM trouxer um bug intermitente, ele primeiro faria o bug reproduzir sempre. [A]
- Se a investigação estiver travada numa hipótese, ele faria varreduras amplas para descartar categorias. [A]
- Se o agente propuser uma gambiarra que funciona, ele aceitaria como mitigação documentada e decidiria conscientemente se vale buscar a causa. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** baseline reproduzível, shotgun, documentação por fase, rodízio de modelos, insistência na causa.
- **Concordo em parte:** 4 dias das 8h à meia-noite para um hobby; em projeto com prazo, defina antes um orçamento de tempo para a causa-raiz e um ponto de parada aceitável. [C]
- **Discordo / alternativa:** sessões gigantes degradam o agente; prefira sessões curtas por fase, com o documento da fase anterior como contexto inicial, para reduzir loops. [C]

## Termos explicados para o PM
- **Causa-raiz:** o motivo real do problema, não só o sintoma.
- **Mitigação:** remendo que esconde o problema sem resolvê-lo.
- **Baseline:** estado de referência conhecido, para comparar cada mudança.
- **Probe/sonda:** código temporário que mede ou altera algo para ver o efeito.
- **Loop do agente:** quando o agente repete as mesmas tentativas sem progredir.

## Ligações
- Retrogames de corrida no Distrobox: https://akitaonrails.com/2026/04/19/retrogames-de-corrida-favoritos-no-distrobox/
- Distrobox de Emulação com Claude Code: https://akitaonrails.com/2026/04/11/distrobox-de-emulacao-com-claude-code/
- Akitando #80 (introdução à computação): https://akitaonrails.com/2020/06/04/akitando-80-o-guia-hardcore-de-introducao-a-computacao/
