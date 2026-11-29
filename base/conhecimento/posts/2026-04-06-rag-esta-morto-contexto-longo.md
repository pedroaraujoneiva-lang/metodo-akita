# RAG Está Morto? Contexto Longo, Grep e o Fim do Vector DB Obrigatório

- **Fonte:** https://akitaonrails.com/2026/04/06/rag-esta-morto-contexto-longo/
- **Data:** 06/04/2026 · **Tipo:** ensaio técnico (arquitetura de aplicações com LLM)
- **Situação em 2026:** Atual · com janelas de 1M tokens e prompt caching, a recomendação "comece lexical, adicione vetor só se faltar" segue válida; preços citados mudam.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Com modelos lendo 200K–1M tokens, o retriever pode voltar a ser "burro" (grep/BM25 com alta cobertura) e o LLM faz a filtragem fina: na maioria dos casos de "chat com documentos", isso bate uma stack RAG com vector DB em custo, manutenção e depuração.

## Quando a LLM deve consultar este cartão
- O PM pede "um chat com os nossos documentos/manuais/base interna".
- Alguém propõe Pinecone, Weaviate, pgvector, LangChain para busca em textos.
- Projetar memória ou busca para um agente.
- Estimar custo de enviar documentos grandes ao LLM.

## Regras práticas
1. Comece com busca lexical (ripgrep, SQLite FTS5, Tantivy, `LIKE`/`tsvector` no Postgres) e adicione embeddings só para as classes de pergunta em que ficar provado, com dados reais, que o lexical falha. [A]
2. "Lazy retrieval": guarde os documentos brutos organizados em pastas → filtro lexical devolve 100–300 hits → carregue arquivos inteiros ou janelas grandes → peça ao LLM para achar o relevante, descartar o resto e citar o arquivo. [A]
3. Para chat com várias perguntas, exponha a busca como ferramentas (`search_files`, `read_file`) e deixe o modelo decidir o que procurar e abrir, como o Claude Code faz com Glob/Grep/Read. [A]
4. No prompt, mande responder só com base nos documentos, citar o arquivo e dizer quando a resposta não está lá. [A]
5. Use prompt caching quando várias perguntas usam o mesmo conjunto de documentos: as perguntas seguintes ficam muito mais baratas. [A]
6. Faça a conta completa: token é a parte barata; engenheiro montando e mantendo pipeline de embeddings (40–80 h) custa mais que dezenas de milhares de consultas longas. [A]
7. Vector DB ainda ganha em: bases gigantes (centenas de GB), vocabulário do usuário muito diferente do documento (suporte ao cliente), imagens/áudio, latência crítica com pouco orçamento de input, e auditoria de qual trecho foi consultado. [A]
8. Se precisar de retrieval pesado, a combinação robusta é híbrida (lexical + vetor + reranker), não vetor puro; se só puder um, BM25. [A]
9. Memória de agente: índice pequeno sempre carregado + arquivos de tópico + grep nos registros; trate memória como pista e verifique. [A]
10. Cuidado com "context poisoning": texto com cara de instrução vindo de arquivos lidos pode ser preservado na compactação como se fosse pedido do usuário. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Na maioria dos casos, grep + contexto longo bate RAG clássico | Mais barato, sempre atualizado, falhas transparentes | abr/2026, janelas de 1M | Sim |
| Problemas do vector DB: falsos vizinhos, chunking que corta a resposta, falhas opacas, índice que envelhece | Experiência + BEIR | — | Sim |
| A Anthropic não usa vector DB no Claude Code | Evidência do vazamento | mar/2026 | Sim (para aquela versão) |
| RAG não morreu; o "R" ficou mais burro e barato | Gargalo virou raciocínio sobre contexto | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ripgrep (`rg`) | Busca lexical rápida | Arquivos no disco | Terabytes sem índice | Todos | Atual |
| SQLite FTS5, Tantivy, Elasticsearch (BM25) | Busca lexical indexada | Bases grandes | — | Todos | Atual |
| Postgres `tsvector` | Full-text em banco | Dados já no Postgres | — | — | Atual |
| Pinecone, Weaviate, Qdrant, Chroma, Milvus, pgvector | Vector DB | Casos da regra 7 | Chat com docs comum | — | Atual |
| LangChain, LlamaIndex | Frameworks RAG | — | Ele recomenda "muito menos LangChain" | — | Atual |
| ruby_llm (tools) | LLM + ferramentas em Ruby | — | — | — | Atual |
| Claude Sonnet/Opus 4.6, Gemini 3.1 Pro, GLM 5 | Leitores de contexto longo | — | — | — | Versões de abr/2026 |

## Receitas e comandos
- Script one-shot (~40 linhas Ruby): extrai termos de 4+ letras da pergunta, `rg -l -i -e "termo1|termo2"`, carrega arquivos até ~600 mil caracteres, manda ao modelo com instrução de citar arquivos. [A]
- Versão chat: classes `SearchFiles` e `ReadFile` herdando de `RubyLLM::Tool`, `chat.with_tools(...).with_instructions(...)`. [A]
- Escala: 100K tokens ≈ 75 mil palavras (um romance curto); 1M ≈ a trilogia do Senhor dos Anéis + O Hobbit. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "um chatbot com nossos PDFs", ele converteria para texto, faria busca lexical + contexto longo + citações, e só pensaria em vetor depois de ver falhas reais. [A]
- Se alguém propuser vector DB "porque todo mundo usa", ele pediria a conta de custo de engenharia vs tokens. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** começar simples e lexical; ferramentas de busca para o agente; citação obrigatória.
- **Concordo em parte:** "Lost in the middle" melhorou, mas modelos ainda perdem detalhes em contextos muito longos; para respostas críticas, peça citação literal do trecho e confira. [C]
- **Discordo / alternativa:** em português, busca lexical sofre com flexões e sinônimos; use stemming (FTS com dicionário português) ou peça ao LLM para gerar variações de termos antes do grep. [C]

## Termos explicados para o PM
- **RAG:** buscar trechos relevantes e entregá-los ao LLM junto com a pergunta.
- **Embedding / vector DB:** transformar texto em números para buscar por "semelhança de sentido".
- **BM25 / busca lexical:** busca por palavras, como o Ctrl+F turbinado com ranking.
- **Chunking:** cortar documentos em pedaços; pode separar a pergunta da resposta.
- **Prompt caching:** o provedor guarda a parte repetida do prompt e cobra menos nas próximas vezes.
- **Reranker:** modelo que reordena os resultados da busca pelo que realmente responde.

## Ligações
- O código fonte do Claude Code vazou: https://akitaonrails.com/2026/03/31/codigo-fonte-do-claude-code-vazou-o-que-achamos-dentro/
- Testando LLMs (benchmark com preços): https://akitaonrails.com/2026/04/05/testando-llms-open-source-e-comerciais-quem-consegue-bater-o-claude-opus/
