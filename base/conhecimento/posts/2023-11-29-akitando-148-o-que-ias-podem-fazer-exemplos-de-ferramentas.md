# [Akitando] #148 - O que IAs podem fazer? | Exemplos de Ferramentas

- **Fonte:** https://akitaonrails.com/2023/11/29/akitando-148-o-que-ias-podem-fazer-exemplos-de-ferramentas/ · vídeo https://www.youtube.com/watch?v=CZSGIeRmYn8
- **Data:** 29/11/2023 · **Tipo:** transcrição Akitando #148 (episódio gerado por IA)
- **Situação em 2026:** Datado · as ferramentas e limites (HeyGen de 1 min, ChatGPT sem memória) mudaram; a tese "IA substitui trabalho de baixo valor, não bons profissionais" ele mantém.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Experimento de um episódio inteiro feito com avatar (HeyGen) e voz (ElevenLabs): impressiona, mas em 2023 ainda não economizava tempo; ferramentas de IA servem para automatizar o repetitivo, não para substituir bons profissionais.

## Quando a LLM deve consultar este cartão
- O PM quer gerar vídeo/voz com IA ou automatizar edição de vídeo.
- Avaliar se uma ferramenta de IA realmente economiza tempo e dinheiro.
- Implementar "converse com seus documentos" (RAG: embeddings + banco vetorial + LLM).
- Usar IA no terminal para lembrar comandos.

## Regras práticas
1. Antes de adotar ferramenta de IA para produzir conteúdo, compare custo e tempo com fazer do jeito tradicional (ele gastou ~US$ 40 e 14 min de geração para 14 min de vídeo que gravaria em ~30 min). [A]
2. Use LLM para tarefas de estrutura repetitiva: HTML/CSS básico, testes unitários, e-mails formais, resumos. [A]
3. Use um chat de IA no terminal para lembrar opções de comandos (ex.: `docker run --rm`), mas entenda o comando antes de colar; colar sem entender estraga a máquina. [A]
4. Para perguntar sobre documentos próprios, use o padrão: gerar embeddings, guardar em banco vetorial e consultar com o LLM (RAG). [A, descrevendo eesel]
5. Não aposte em ferramenta de IA específica a longo prazo; o mercado é volátil, elas aparecem e somem. [A]
6. Em edição de vídeo, explore funções de IA já integradas (DaVinci Resolve: reiluminar, isolar voz, legendas automáticas; Photoshop: preenchimento generativo). [A]
7. Para imagens comerciais, prefira gerador treinado com imagens licenciadas (Adobe Firefly) para reduzir risco de processo. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| LLM é auto-corretor glorificado, sem cognição | Ver #142 | Nov/2023 | Ele mantém a mecânica; muda a avaliação de utilidade em 2026 |
| AGI continua ficção científica | Faltam descobertas | Crise OpenAI/Altman, nov/2023 | Ele mantém em 2025 |
| Automação substitui trabalho simples, com ou sem IA | Caixas self-service, Canva, templates | Atemporal | Sim |
| Nenhum gerador de texto chega a 10% de um bom programador | — | 2023 | Superado pela própria prática dele em 2026 [D] |
| Avatar de IA pode ser "backup virtual" se ele não puder gravar | — | 2023 | Opinião pessoal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| HeyGen | Avatar de vídeo e dublagem | Vídeos curtos | Vídeos longos (2023) | Web | Evoluiu; conferir limites atuais [C] |
| ElevenLabs | Voz sintética | Narração | — | Web | Atual |
| DaVinci Resolve 18.5+ | Edição com IA | Edição de vídeo | — | Win/macOS/Linux | Atual |
| Adobe Firefly / Photoshop | Imagens generativas licenciadas | Uso comercial | — | Win/macOS | Atual |
| eesel.ai | Chat sobre documentos (RAG) | — | — | Web | Conferir [C] |
| GitHub Copilot | Autocompletar | Tarefas repetitivas | — | VS Code, Vim | Atual |
| AI Chat no terminal | Perguntar comandos | Linha de comando | Colar sem entender | Linux/macOS | Atual (vários) |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser "fazer vídeos com avatar de IA para economizar tempo", ele mediria custo e tempo de verdade antes. [D]
- Se o PM quiser um chatbot sobre documentos da empresa, ele apontaria embeddings + banco vetorial + LLM. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** medir custo/tempo antes de adotar; desconfiar de hype; RAG para documentos.
- **Concordo em parte:** "ChatGPT não tem memória" já não vale (memória e projetos existem em 2026); o ponto de "use ferramentas que aumentam o contexto" continua.
- **Discordo / alternativa:** "nenhum gerador chega a 10% de um programador" está superado; a ressalva certa em 2026 é que precisa de alguém que saiba dirigir e revisar.

## Termos explicados para o PM
- **RAG (geração aumentada por recuperação):** antes de responder, o sistema busca trechos relevantes nos seus documentos e entrega ao LLM junto da pergunta.
- **Banco vetorial:** banco que guarda textos como vetores (listas de números) para achar os parecidos.

## Ligações
- [Akitando] #142 - Entendendo COMO ChatGPT Funciona · https://akitaonrails.com/2023/06/19/akitando-142-entendendo-como-chatgpt-funciona-rodando-sua-propria-ia/
