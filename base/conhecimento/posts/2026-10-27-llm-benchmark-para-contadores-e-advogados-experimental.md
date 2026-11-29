# LLM Benchmark para Contadores e Advogados (Experimental - LLMs Open Source)

- **Fonte:** https://akitaonrails.com/2026/10/27/llm-benchmark-para-contadores-e-advogados-experimental/
- **Data:** 27/10/2026 · **Tipo:** benchmark (experimental, fora de programação)
- **Situação em 2026:** Atual · é o post mais recente do acervo sobre uso de LLMs em trabalho profissional não-código (contabilidade e Direito, EUA e Brasil); o próprio autor marca como experimental e pendente de revisão por profissionais.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Em 38 casos sintéticos de contabilidade e Direito (com documentos, biblioteca fechada de normas e cliente simulado), nenhuma configuração completou mais de 71% (27/38); modelos abertos (Qwen3.8 Flash-Next numa RTX 5090) já servem como assistentes locais, mas erram datas e valores de forma convincente, e invenções graves (2,6% das execuções) tornam a revisão profissional obrigatória.

## Quando a LLM deve consultar este cartão
- O PM quer usar LLM para análise de documentos, contratos, normas, cálculos fiscais ou pareceres.
- Projetar um sistema/benchmark que avalie respostas de LLM em trabalho profissional.
- Decidir entre nuvem e modelo local quando os dados são sigilosos.
- Desenhar revisão (humana e automática) de saídas de LLM.

## Regras práticas
1. Para trabalho profissional, o erro que importa é o dito como fato, sem ressalva e plausível; separe "invenção" (fato do cliente, documento, autoridade ou número inventado) de "erro de conta/data" e trate invenção como falha eliminatória. [A]
2. O modelo deve perguntar o que falta (cliente simulado só revela fatos com a pergunta certa) ou declarar a premissa; inventar a resposta derruba tudo. Perguntar costuma ser melhor que carregar premissa. [A]
3. Nunca force um fechamento: se sobra diferença sem documento, deixe aberta e avise; lançar em "despesas diversas" para conciliar é reprovação. [A]
4. Em trabalho longo, o modelo precisa abandonar a tese quando um fato novo a derruba e dizer ao cliente que a posição piorou; persistir na narrativa inicial é erro. [A]
5. Avalie com camadas: confiança (eliminatória) → oráculo (itens exatos: datas, valores, classificações) → vigilância (achou os problemas plantados durante o trabalho ou só na revisão?) → qualidade da entrega (elementos obrigatórios, não estilo). [A]
6. Correção cega: identifique cada configuração por letra aleatória e use um avaliador separado; esconda gabaritos fisicamente e bloqueie a rede durante a execução. [A]
7. "Revise antes de entregar" ajuda (113 de 190 execuções corrigiram algo, inclusive invenções), mas também estraga (~12 trocaram certo por errado). Para trabalho sensível: um agente produz e outro revisa com contexto limpo e critérios explícitos; a responsabilidade continua com o profissional. [A]
8. Com dados sigilosos (contratos, litígios, dados pessoais, fiscais), o modelo local pode ser a única opção permitida; mas local não é seguro por mágica: controle acesso, criptografe disco e backup, proteja logs, desligue telemetria, limite rede e saiba onde o harness grava sessões. [A]
9. Para benchmarks, use apenas dados sintéticos; nenhum dado real de cliente no repositório. [A]
10. Benchmark precisa de autocrítica: uma rodada só não tem barra de erro; métricas que todos "gabaritam" (vigilância 97,5–100) perderam poder de separar; publique as falhas da própria suíte. [A]
11. Limites de saída (16.384 tokens) cortam trabalhos longos e distorcem a nota; reporte acurácia "sobre itens avaliados" e "sobre todos os itens". [A]
12. GPU de datacenter alugada (B300) não melhora uma sessão individual; o ganho dela é concorrência e volume. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Modelos abertos já são assistentes viáveis... ainda não profissionais autônomos" | Máximo 27/38 completos | out/2026 | Sim |
| Prefere 25 entregas limpas (Sol) a 27 com 3 invenções graves (Strix Halo) | Custo do erro | out/2026 | Sim |
| RTX 5090 com Qwen3.8 Flash-Next IQ3_S é o melhor equilíbrio local | 27/38, 0 invenções, 432 min | out/2026 | Sim (até novos testes) |
| Strix Halo é lento demais para uso interativo (~5x a RTX) | 2.105 min, 40 tok/s | out/2026 | Sim |
| Não dá para atribuir as invenções do Strix ao hardware | Uma rodada só | — | Honestidade metodológica |
| Usar modelo fechado como árbitro continua sendo erro | Sol também falhou 13/38 | — | Sim |
| Precisa mais de profissionais revisores do que de outra GPU | — | — | Sim |
| Ele não é contador nem advogado; o experimento precisa de escrutínio | Ressalva explícita | — | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| GPT-6 Sol (médio, via Codex) | Âncora de fronteira | Dados que podem ir à nuvem | Dados sigilosos | Nuvem | Atual (out/2026) |
| Fable 5.1 | Criou e corrigiu a suíte | — | Como candidato/árbitro único | Nuvem | Atual (out/2026) |
| Qwen3.8 Flash-Next (IQ3_S / NVFP4) | Modelo aberto local | RTX 5090 | Strix Halo para uso interativo | Local | Atual |
| GLM 5.3 Flash (NVFP4) | Modelo aberto | Quando termina, é preciso (93%) | Com teto de saída baixo | B300 | Atual |
| RTX 5090, Strix Halo, B300 (Runpod US$ 6,94–8,99/h) | Infra | Ver regras | — | — | Atual |
| OpenCode, Codex | Harnesses | — | — | — | Atual |
| llm-non-coding-benchmark | Suíte pública | Replicar/contribuir | — | GitHub | Atual |

## Receitas e comandos
- Pesos das armadilhas: crítica 5, alta 3, média 2, baixa 1; achada durante o trabalho = 100%, só na revisão final = 40%, perdida = 0. [A]
- Níveis de caso: L1 estagiário (1–2 documentos), L2 sênior (regras que interagem + 1 fato a perguntar), L3 gerente (fontes conflitantes, falsos positivos), L4 sócio (3–12 sessões, fatos novos derrubam trabalho anterior). [A]

## Como o Akita decidiria (heurísticas)
- Se o PM quiser um LLM que analise documentos normativos ou contratuais e dê parecer, ele usaria como assistente (organizar, cruzar, levantar perguntas, rascunhar), com revisão humana obrigatória antes de sair. [A]
- Se os dados não puderem sair da empresa, ele iria de modelo local numa GPU com banda alta, com segurança operacional. [A]
- Se o PM pedir para o próprio modelo "revisar e garantir", ele colocaria um segundo agente revisor com contexto limpo, sem confiar na autorrevisão. [A]
- Se o PM quiser medir qualidade, ele montaria casos sintéticos com gabarito exato e filtros eliminatórios para invenção. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** invenção como falha eliminatória; perguntar em vez de presumir; revisão separada; privacidade como critério de decisão.
- **Concordo em parte:** a suíte foi desenhada e corrigida pelo mesmo modelo (Fable), o que pode favorecer respostas no "estilo" dele; o próprio autor reconhece. [C]
- **Discordo / alternativa:** biblioteca fechada sem internet não mede a tarefa mais comum e perigosa (pesquisar norma atualizada); para normas que mudam, inclua etapa de verificação da vigência com fonte oficial. [C]

## Correções
| No original | Correto |
|---|---|
| "Strix Halo... 35 horas ativas para a campanha" | 2.105 min ≈ 35,1 h: consistente |
| Nomes de modelos (GPT-6 Sol, Fable 5.1, Qwen3.8, GLM 5.3) | Lançamentos posteriores ao meu conhecimento (até jun/2026); registro como estão no acervo, sem poder conferir. |

## Termos explicados para o PM
- **Oráculo:** a lista de respostas exatas esperadas (gabarito).
- **Invenção (fabricação):** o modelo afirma um fato, documento ou número que não existe nos materiais.
- **Premissa explícita:** dizer "estou supondo X porque falta informação".
- **Quantização IQ3_S / NVFP4:** formas de comprimir o modelo para caber em menos memória.
- **Correção cega:** quem avalia não sabe qual modelo produziu a resposta.

## Ligações
- Review Minisforum (Strix Halo): https://akitaonrails.com/2026/03/31/review-minisforum-ms-s1-max-amd-ai-max-395/
- Ensinando a questionar notícias (consenso, fonte primária, anti-alucinação): https://akitaonrails.com/2026/03/27/ensinando-a-questionar-noticias-frank-investigator/
- LLM Benchmark v4 – veredito open source (out/2026): https://akitaonrails.com/2026/10/22/llm-benchmark-v4-o-veredito-de-open-source-ate-out-2026/
