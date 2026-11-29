# metodo-akita

Base de conhecimento e skill para uma LLM programar e decidir na lógica de Fabio Akita (blog AkitaOnRails e canal Akitando, 2006 a nov/2026). O PM decide; a LLM propõe, contrapõe e constrói.

Uso pessoal, sem fins comerciais. Fonte original sob CC BY-NC-SA 4.0: crédito a Fabio Akita, uso não comercial, compartilhar sob a mesma licença.

## Estrutura

| Pasta | O que tem |
|---|---|
| `skill/SKILL.md` | A skill `metodo-akita` (versão em uso: v3, 29/11/2026, 20/20 no teste) |
| `base/METODO-AKITA.md` | O método completo, com a fonte de cada regra |
| `base/conhecimento/posts/` | 750 cartões, um por post ou vídeo |
| `base/conhecimento/temas/` | 17 sínteses por tema |
| `base/conhecimento/INDICE.md` | Todos os cartões por data e situação |
| `catalogo/` | Catálogo dos 841 itens (JSON e CSV), 6.719 referências externas, relatórios e lotes de leitura |
| `galaxia/` | Dados para a Galáxia de Estudos (grade de 8 semestres, núcleo BASE, posts por disciplina, página "Como instruir uma LLM") e a pesquisa das grades de 10 universidades |
| `scripts/` | Scripts que extraíram e classificaram o acervo |
| `testes/` | Teste de cobertura da skill (perguntas e gabarito) |
| `docs/` | Decisões, instruções de instalação e instruções dos ajudantes |

## Regras do repositório

- Repositório privado, na conta pessoal. Commits com e-mail noreply do GitHub.
- Nada de dados da empresa ou dados pessoais nos arquivos.
- Mudou a skill? Rode `testes/PERGUNTAS.md` numa conversa nova e compare com `testes/GABARITO.md` antes de publicar a versão.
- Todo erro achado na skill vira uma pergunta nova no teste.
