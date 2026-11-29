# RailsConf 2008: A Controvérsia MagLev

- **Fonte:** https://akitaonrails.com/2008/06/04/railsconf-2008-a-controv-rsia-maglev/
- **Data:** 04/06/2008 · **Tipo:** post (cobertura de evento com análise)
- **Situação em 2026:** Superado · o MagLev nunca virou plataforma relevante e foi abandonado; a aposta otimista dele não se confirmou. As lições sobre benchmark e escalabilidade continuam valendo.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
A GemStone mostrou o MagLev (Ruby sobre a VM Smalltalk GemStone/S, com banco de objetos e memória compartilhada transacional) com micro-benchmarks 40 a 100 vezes mais rápidos que o Ruby oficial; Akita deu o benefício da dúvida, mas lembrou que afirmações extraordinárias exigem provas extraordinárias.

## Quando a LLM deve consultar este cartão
- Avaliar um anúncio de tecnologia "N vezes mais rápida" baseado em micro-benchmark.
- Distinguir desempenho de escalabilidade numa decisão de arquitetura.
- Escolher entre implementações de uma linguagem (compatibilidade x velocidade).
- Avaliar banco de objetos/NoSQL versus SQL num projeto novo.

## Regras práticas
1. Quando vir um micro-benchmark de laboratório, não tire conclusão geral dele; espere prova em produção. [A]
2. Não confunda desempenho (quão rápido uma operação roda) com escalabilidade (quanto o sistema cresce adicionando máquinas/processos). [A]
3. Ao avaliar uma implementação nova de linguagem, exija uma suíte de compatibilidade (no caso, RubySpec); "presentation-ware" serve para demo, não para produção. [A]
4. Compatível primeiro e otimizar depois (JRuby, Rubinius) e rápido primeiro e compatível depois (MagLev) são estratégias válidas; nenhuma está errada por si. [A]
5. Escolha a implementação pelo contexto: integração com Java legado → JRuby; compatibilidade total com extensões nativas → MRI; projeto do zero sem SQL → considerar a opção nova. [A]
6. Se adotar um banco de objetos, não force SQL por cima ("para que SQL se você usa GemStone?", Chad Fowler). Use a ferramenta pelo que ela é. [A, citando Fowler]
7. Experiência e histórico da equipe que anuncia contam como evidência parcial (empresa sólida há 20 anos), mas não substituem o código entregue. [A + D]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| MagLev merecia o benefício da dúvida | Equipe sênior, VM refinada por 20 anos, Rails rodando em 4 meses | 2008 | Não se confirmou: projeto ficou de nicho e morreu [C] |
| A JVM não foi feita para linguagens dinâmicas | Classes abertas e metaprogramação só chegariam com JDK 7 | 2008 | Superado: invokedynamic (Java 7) e GraalVM/TruffleRuby mudaram isso [C] |
| Ruby == Smalltalk na VM | Engenheiros disseram que bastaram 3 ou 4 bytecodes novos | 2008 | Histórico |
| Produto de qualidade pode ter preço | Versão gratuita limitada + versão enterprise paga | 2008 | Sim, modelo comum hoje [D] |
| Avi Bryant é modelo de programador | Em vez de reclamar de Ruby, fez Ruby rodar na melhor VM | 2008 | Valor permanente: agir em vez de reclamar |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| MagLev / GemStone/S | Ruby em VM Smalltalk com banco de objetos | — | Sempre | Linux/macOS | Abandonado [C] |
| JRuby | Ruby na JVM | Integrar com Java | Extensões nativas C | Qualquer com JVM | Ativo [C] |
| Rubinius | Ruby escrito majoritariamente em Ruby | — | Sempre | — | Praticamente morto [C] |
| IronRuby | Ruby no .NET | — | Sempre | Windows | Abandonado [C] |
| MRI | Ruby oficial | Padrão | — | Todos | Atual, com YJIT [C] |
| RubySpec | Especificação executável da linguagem | Testar compatibilidade | — | — | Arquivado em 2014-15 [C, conferir] |
| LLVM | Infraestrutura de compiladores | Construir compiladores/JIT | — | Todos | Muito atual [C] |
| OODB | Banco de dados de objetos | Casos de nicho | Projetos comuns (SQL é o padrão) [C] | — | Nicho |

## Como o Akita decidiria (heurísticas)
- Se o PM trouxer uma ferramenta nova "100x mais rápida", ele pediria benchmark real, suíte de compatibilidade e caso em produção antes de adotar. [D]
- Se o PM disser "precisamos escalar", ele perguntaria se o problema é desempenho de cada requisição ou capacidade de crescer horizontalmente. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** desempenho ≠ escalabilidade; micro-benchmark não prova nada sozinho.
- **Concordo em parte:** confiar na senioridade da equipe; a história mostra que excelência técnica não garante adoção (licença fechada, ecossistema, compatibilidade pesaram mais). [C]
- **Discordo / alternativa:** a previsão foi otimista demais. Para Ruby rápido em 2026, o caminho foi YJIT no próprio MRI e TruffleRuby, não MagLev. [C]

## Termos explicados para o PM
- **Máquina virtual (VM):** programa que executa outro programa, traduzindo para a máquina real.
- **Micro-benchmark:** teste de velocidade de um trecho minúsculo de código; mede pouco do mundo real.
- **ACID:** garantias de transação de banco (tudo ou nada, consistente, isolado, durável).
- **Green-field:** projeto começando do zero, sem legado.

## Ligações
- RailsConf 2008 - Rails Scales!: https://akitaonrails.com/2008/06/05/railsconf-2008-rails-scales/
