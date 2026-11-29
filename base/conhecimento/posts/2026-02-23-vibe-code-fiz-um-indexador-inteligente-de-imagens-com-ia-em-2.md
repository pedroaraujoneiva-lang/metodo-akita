# Vibe Code: Fiz um Indexador Inteligente de Imagens com IA em 2 dias | Frank Sherlock

- **Fonte:** https://akitaonrails.com/2026/02/23/vibe-code-fiz-um-indexador-inteligente-de-imagens-com-ia-em-2-dias/
- **Data:** 23/02/2026 · **Tipo:** relato de projeto + benchmark (Frank Sherlock)
- **Situação em 2026:** Atual · o método (benchmark antes de escolher modelo, PoC, arquitetura defensiva) é atemporal; os modelos citados (qwen2.5vl etc.) envelhecem rápido e devem ser re-testados.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
"A ideia é 10% do trabalho, os outros 90% são engenharia": antes de construir, valide a suposição mais arriscada com benchmark e prova de conceito; depois o agente executa rápido, mas as decisões de arquitetura e as "perguntas chatas" são do humano.

## Quando a LLM deve consultar este cartão
- Escolher um modelo de IA (visão, OCR, transcrição) para um produto.
- Projetos que processam muitos arquivos locais (scan, indexação, catálogo, NAS).
- App desktop multiplataforma (Linux, macOS, Windows), Tauri vs Electron.
- Parsing de JSON vindo de LLM.
- Projetar cancelamento, retomada após falha, migrações de banco.
- Escolher entre Claude Code e Codex para uma fase do trabalho.

## Regras práticas
1. Valide primeiro a suposição mais arriscada do projeto (ex.: "o modelo de visão classifica bem?") com scripts pequenos antes de escrever o app. [A]
2. Para escolher modelo, monte benchmark com corpus rotulado (ground truth em JSON) e meça acurácia, validade do JSON e latência; repita rodadas para significância. Não escolha "porque li que é bom". [A]
3. Maior ou mais novo não é melhor por padrão: o qwen2.5vl:7b bateu o llava:13b e os qwen3-vl; o 32B deu ganho mínimo com 29x mais tempo. Pese ganho vs custo no volume real. [A]
4. Faça projeção de custo (tempo e dinheiro) para o volume real antes de decidir local vs API na nuvem. [A]
5. Faça uma prova de conceito do pipeline completo numa linguagem rápida de iterar (Python) e use-a como "documento de design executável" para a versão final. [A]
6. Parsing de JSON de LLM: cascata de 3 tentativas (parse direto → extrair por balanceamento de chaves → regex por campo). [A]
7. Nunca escreva nos diretórios do usuário que você escaneia; cache, thumbnails e banco vão para a pasta de dados do app. [A]
8. Scan incremental: compare data de modificação + tamanho; só processe novos/alterados; detecte arquivos movidos por fingerprint (hash dos primeiros 64 KB) para não reprocessar; checkpoint por arquivo para retomar após crash. [A]
9. Cancelamento cooperativo: flag atômica checada antes e depois de cada unidade de trabalho, para responder em ~1 s. [A]
10. SQLite em app desktop: modo WAL, health check no início, backup antes de migração, migrações formais numeradas que nunca são editadas depois de publicadas (e registre essa regra no CLAUDE.md). [A]
11. Dependências opcionais degradam com elegância (Surya ausente → usa OCR do Ollama) e o usuário vê aviso, não erro. [A]
12. Isole todo código específico de sistema operacional num módulo `platform/` desde o primeiro commit multiplataforma. [A]
13. CI em matriz com os 3 sistemas, com formatação, lint com warnings como erro e auditoria de dependências; release automática por tag. [A]
14. Peça explicitamente para o agente quebrar o frontend em componentes e hooks com testes; por padrão o Claude enfia tudo no `App.tsx`. [A]
15. Use Codex para pesquisa/experimentação e Claude Code quando já se sabe o que construir (opinião dele em fev/2026). [A]
16. Decida a hora de parar de adicionar features e publicar; o custo marginal baixo de implementar tenta a nunca terminar. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| A ideia é 10%, engenharia é 90% | O gap entre "roda na minha máquina" e software real é enorme | fev/2026 | Sim |
| Faça benchmark, não adivinhe | 2 h de benchmark pouparam dias de retrabalho | fev/2026 | Sim |
| Codex melhor para exploração, Claude para execução | Codex sugeriu modelos melhores; engasgou ao portar para Tauri | fev/2026 | Datado em parte: em abr/2026 ele diz preferir Claude Code no geral (ver cartão de 15/04/2026) |
| Tauri em vez de Electron | Menor footprint, Rust nativo, sem Node em produção | fev/2026 | Sim |
| LLM local compensa para grandes volumes | ~US$ 34 de luz vs ~US$ 5.000 de API para 500 mil imagens | fev/2026 | Sim, com ceticismo (ele próprio diz "conta de papel de pão") |
| Nenhuma decisão de arquitetura veio do LLM | Ele teve que pedir cada uma | fev/2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Code | Construção do app | Quando o que fazer já está claro | — | Linux | Atual |
| OpenAI Codex | Pesquisa e código exploratório | Benchmarks, experimentos | Port grande de PoC | Linux | Atual |
| Ollama | Servir LLM local (porta 11434) | IA local, privacidade | — | Linux/macOS/Windows | Atual |
| qwen2.5vl (3b/7b/32b) | Visão local | Classificar imagens | Re-testar contra modelos novos | GPU | Datado rápido; re-benchmark |
| Surya OCR | OCR de alta cobertura (5x mais lento) | Documentos, recibos | Quando velocidade importa | Python venv | Atual |
| Tauri (Rust + React/TS) | App desktop multiplataforma | Apps leves | — | Linux/macOS/Windows | Atual |
| SQLite + FTS5, rusqlite_migration | Banco local + busca de texto | Apps desktop | — | Qualquer | Atual |
| PDFium (pdfium-render) | Texto e render de PDF | Indexar PDFs | — | Binário por plataforma | Atual |
| GitHub Actions + tauri-action | CI em matriz e release | Multiplataforma | — | Nuvem | Atual |
| cargo fmt / clippy / audit, dunce | Formato, lint, auditoria; paths no Windows | Rust | — | Qualquer | Atual |
| uv | Ambiente Python da pesquisa | Scripts Python | — | Qualquer | Atual |

## Receitas e comandos
- CI Rust: `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo audit`, `cargo test`, `npm test` em Linux, macOS e Windows. [A]
- No Windows, use `dunce::canonicalize` no lugar de `std::fs::canonicalize` (prefixo `\\?\` quebra comparações). [A]
- Seleção de modelo por hardware: sem GPU → 3b; ≥ 6 GB VRAM → 7b; Apple Silicon ≥ 48 GB → 32b; detecção via `nvidia-smi`, `system_profiler`, `sysinfo`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "um app que usa IA para X", ele primeiro faria um benchmark pequeno com dados rotulados para provar que o modelo dá conta. [A]
- Se houver dados pessoais/sensíveis em grande volume, ele processaria localmente. [A]
- Se o PM quiser app desktop, Tauri; e abstração de plataforma desde cedo. [A]
- Se o agente entregar um componente gigante, ele mandaria quebrar em componentes + hooks + testes. [A]
- Ele faria as "perguntas chatas": e se cancelar no meio? e se o banco corromper? e se não tiver GPU? e se a dependência faltar? e se o arquivo mudar de lugar? [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** benchmark com ground truth antes de escolher modelo é a prática correta e pouco seguida.
- **Concordo em parte:** a divisão "Codex explora, Claude executa" foi uma impressão de fevereiro; dois meses depois ele consolidou preferência pelo Claude Code. Trate como observação de época. [D]
- **Discordo / alternativa:** para o PM, as "perguntas chatas" devem virar checklist fixo que a LLM aplica sozinha em todo projeto (cancelamento, falha no meio, dados corrompidos, hardware fraco, dependência ausente). [C]

## Termos explicados para o PM
- **Ground truth:** gabarito com a resposta certa, para medir acerto.
- **PoC (prova de conceito):** versão mínima para provar que a ideia funciona.
- **Fingerprint / hash:** "impressão digital" do arquivo, igual se o conteúdo for igual.
- **WAL:** modo do SQLite que deixa ler enquanto se escreve.
- **Migração:** script versionado que altera a estrutura do banco.
- **Degradação graciosa:** se uma parte falta, o sistema continua funcionando com menos recursos.
- **CI em matriz:** rodar os testes em vários sistemas ao mesmo tempo.

## Ligações
- Do Zero à Pós-Produção em 1 Semana (20/02/2026): https://akitaonrails.com/2026/02/20/do-zero-a-pos-producao-em-1-semana-como-usar-ia-em-projetos-de-verdade-bastidores-do-the-m-akita-chronicles/
- Por que as LLMs não te dão o resultado esperado (15/04/2026): https://akitaonrails.com/2026/04/15/por-que-as-llms-nao-te-dao-o-resultado-esperado-por-que-eu-prefiro-claude-code-hoje/
