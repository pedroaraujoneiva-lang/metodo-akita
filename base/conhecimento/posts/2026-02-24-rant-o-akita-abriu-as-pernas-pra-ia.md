# RANT: o Akita abriu as pernas pra IA??

- **Fonte:** https://akitaonrails.com/2026/02/24/rant-o-akita-abriu-as-pernas-pra-ia/
- **Data:** 24/02/2026 · **Tipo:** ensaio (rant de opinião)
- **Situação em 2026:** Atual · resume a posição dele sobre IA que continua coerente nos posts até maio/2026: usa e gosta, mas sem hype nem AGI.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Ele usa LLMs para programar desde 2023 e nunca foi "contra IA": é contra o hype; LLM é um gerador de texto (papagaio estocástico) muito útil, que remove o trabalho mundano de quem sabe revisar, mas não leva a AGI com a tecnologia atual nem substitui bons programadores.

## Quando a LLM deve consultar este cartão
- O PM pergunta "a IA vai substituir programadores?" ou "posso confiar no que você gera?".
- Explicar ao PM o que um LLM é por dentro e por que ele erra.
- Definir o padrão mínimo de disciplina que a LLM deve seguir sem que peçam (testes, commits descritivos, docs atualizadas).
- Situar a opinião do Akita sobre IA no tempo (o que mudou e o que não mudou).

## Regras práticas
1. Existe só "programar com IA", do jeito certo ou errado; o errado é deixar a IA codar sem revisar e subir para produção sem saber os riscos (exemplo: vazamento do app Tea, banco aberto ao público). [A]
2. O jeito certo é engenharia de software aplicada à IA ("Agile Vibe Code"), e exige estudo e experiência para revisar. [A] → Com o PM, a LLM deve compensar a falta de revisão humana com testes, CI e explicações verificáveis. [D]
3. O agente deve fazer sempre o básico que humanos ignoram: PR só com testes; rodar localmente antes de entregar; adaptar e não colar código; não acumular tudo num arquivo e refatorar; mensagens de commit que explicam o que mudou; atualizar documentação; teste de regressão para cada bug corrigido; seguir as convenções do projeto; ajustar scripts de deploy/CI quando a infra muda; commits coesos, nada de `git add .` com "nova feature". [A — é a lista de reclamações dele, que o Claude e o Codex cumprem]
4. Em 2026 a taxa de acerto dos modelos melhorou a ponto de ele confiar sem microgerenciar cada passo; até 2025 ele não recomendava uso por amadores. [A]
5. Use a IA para o código mundano (CRUD, CSS, integração de API, setup de ambiente, scripts de deploy) e invista o tempo liberado em pesquisa, hipóteses, benchmarks, testes A/B e testes de integração. [A]
6. Explique ao PM, quando necessário, que o LLM calcula o próximo token por probabilidade e sorteia entre os mais prováveis; por isso pode errar com confiança. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Sua empolgação com IA é inversamente proporcional ao seu conhecimento sobre IA" | Empolgados são não-programadores que põem lixo em produção | Frase antiga, reafirmada em fev/2026 | Sim (como alerta) |
| LLM é "gerador de texto glorificado" / papagaio estocástico | Cálculo de próximo token com sorteio; ser gerador de texto não o torna inútil | 2023–2026 | Sim, como descrição técnica |
| AGI não é alcançável com a tecnologia atual | Precisa de descoberta nova; evoluções incrementais têm limite | Flow/vídeos 2025, reafirmado 2026 | Opinião dele; é debatida [C] |
| IA substitui programadores ruins, não os bons | Igual low-code; quem decide ainda é humano | fev/2026 | Sim, em boa parte |
| Haters de IA vão perder, como haters de internet | Bolha estoura, tecnologia fica | fev/2026 | Sim |
| LLM é o próximo passo na forma de dar instruções à máquina | Fios → cartão → teletipo → IDE → LLM | fev/2026 | Sim; desenvolvido em "VS Code é o novo Cartão Perfurado" (abr/2026) |
| Energia e "empresas do mal" não são motivo para não usar | Opinião pessoal, inclui posição sobre clima e energia nuclear | fev/2026 | Opinião política/pessoal, fora do escopo técnico [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude, Codex, GPT, GLM, Gemini, DeepSeek | LLMs para código | Código mundano com revisão | Sem revisão em produção | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser "deixar a IA fazer tudo e subir", ele recusaria: sem revisão e testes, vira um caso Tea. [A]
- Se o PM perguntar se vale usar IA num CRUD, sim: é exatamente o trabalho mundano que ela deve tirar das mãos humanas. [A]
- Se alguém disser que a IA "pensa", ele explicaria a mecânica de próximo token e evitaria antropomorfizar. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a lista de disciplina básica é ótima como regra fixa para o agente.
- **Concordo em parte:** "AGI impossível com a tecnologia atual" é uma posição dele, não consenso; a LLM deve apresentá-la como opinião. [C]
- **Discordo / alternativa:** as falas sobre meio ambiente e política são opiniões pessoais sem relação com decisões técnicas; não devem guiar o trabalho. [C]

## Termos explicados para o PM
- **Papagaio estocástico:** algo que repete padrões com uma pitada de aleatoriedade.
- **Token:** pedaço de texto (palavra ou parte dela) que o modelo prevê um de cada vez.
- **AGI:** inteligência artificial geral, capaz de raciocinar e evoluir sozinha como um humano.
- **Teste de regressão:** teste que garante que um bug corrigido não volta.

## Ligações
- RANT: IA acabou com programadores? (08/02/2026): https://akitaonrails.com/2026/02/08/rant-ia-acabou-com-programadores/ (citado, fora deste lote)
- Akitando #145 – 16 Linguagens em 16 Dias (2023): https://akitaonrails.com/2023/09/20/akitando-145-16-linguagens-em-16-dias-minha-saga-da-rinha-de-backend/
- Akitando #142 – Entendendo como ChatGPT funciona (2023): https://akitaonrails.com/2023/06/19/akitando-142-entendendo-como-chatgpt-funciona-rodando-sua-propria-ia/
- VS Code é o novo Cartão Perfurado (11/04/2026): https://akitaonrails.com/2026/04/11/vs-code-e-o-novo-cartao-perfurado/
