# LLM Benchmarks: Os últimos Deepseek v4, parem de perguntar
- **Fonte:** https://akitaonrails.com/2026/08/22/llm-benchmarks-os-ultimos-deepseek-v4-parem-de-perguntar/ · **Data:** 22/08/2026 · **Situação em 2026:** Superado · números do v2 substituídos pelo v4 (set/2026); a conclusão (DeepSeek barato mas não o melhor chinês) é de ago/2026.
- **O que é:** benchmark v2 dos snapshots DeepSeek v4 Flash 0731 (90) e Pro 0813 (91), ambos Tier A e os mais baratos do pelotão ($0,82 e $5,01), mas lentos (82-88 min) e verbosos (Flash: 44 milhões de tokens); Kimi K3 e GLM 5.3 continuam preferidos dele.
- **Ideia útil para a LLM:**
  - O benchmark dele mede um recorte estreito (web app fácil em Rails); nota próxima não significa modelo equivalente em kernel, game engine ou segurança ofensiva. [A]
  - Compare tempo de parede e tokens, não só nota e preço: o espalhamento no Tier A vai de 15 a 155 minutos. [A]
  - Concorrência com SQLite: faça leitura-modificação-escrita dentro de `BEGIN IMMEDIATE` (melhor solução do grupo). [A]
  - Bugs de harness são corrigidos com o tempo (`reasoning_content` do DeepSeek resolvido no opencode 1.18.4); reavalie modelos descartados por causa do encaixe. [A]
  - Para "máxima competência por dólar em tarefa web simples", DeepSeek v4 Flash; para o melhor do grupo chinês, Kimi K3 e GLM 5.3 (ago/2026). [A]
