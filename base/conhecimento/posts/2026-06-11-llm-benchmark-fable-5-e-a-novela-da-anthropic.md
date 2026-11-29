# LLM Benchmark: Fable 5 e a novela da Anthropic

- **Fonte:** https://akitaonrails.com/2026/06/11/llm-benchmark-fable-5-e-a-novela-da-anthropic/
- **Data:** 11/06/2026 · **Tipo:** benchmark + ensaio sobre o mercado
- **Situação em 2026:** Superado · ranking refeito no benchmark v4 (set/2026); a análise do mercado (inferência > treino, hype pré-IPO) segue útil.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O Claude Fable 5 ("Mythos-class" público) empata com o Opus 4.8 no benchmark (94 vs 95) custando 10× mais; fique no Opus, e desconfie de modelo cuja capacidade ninguém de fora pode auditar.

## Quando a LLM deve consultar este cartão
- PM pergunta se vale pagar pelo modelo mais caro/novo da Anthropic.
- Entender por que versões novas de modelo às vezes pioram (otimização de custo de inferência).
- Avaliar alegações de marketing de laboratórios de IA.
- Escolher onde guardar estado num app Rails (persistência em memória vs cache/banco).

## Regras práticas
1. Não pague 10× por um ponto a menos: com Fable 5 a ~$11 e Opus 4.8 a ~$1,10 por run com nota igual, fique no Opus. [A]
2. Antes de escrever integração com uma biblioteca, verifique a API real no código-fonte instalado (o Fable grepou o gem `ruby_llm` sozinho e zerou alucinação de API). Peça isso ao agente. [A fato · D regra]
3. Não guarde estado de usuário num objeto em memória do processo (singleton): morre no restart e quebra com vários workers (Puma multi-worker). Use `Rails.cache`, banco ou cookie de sessão. [A]
4. Ponha teto em histórico/coleções que crescem (ex.: `MAX_MESSAGES_PER_CONVERSATION = 200` com descarte do mais antigo) e verifique a chave de API na inicialização com erro amigável. [A]
5. Quando um modelo audita o trabalho dele mesmo, use juiz independente e cego (projetos anonimizados) para evitar auto-favorecimento. [A]
6. Trate capacidade não verificável (modelo fechado, sem paper, acesso só por consórcio) como marketing até poder testar. [A]
7. Se o agente recusar auditar segurança do seu próprio código por trava de segurança, troque de modelo para essa tarefa. [D]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Laboratórios otimizam o que têm em vez de treinar saltos | inferência virou ~2/3 do compute; falta data center (transformador com fila de 160 semanas); retorno decrescente do treino | jun/2026 | Provavelmente; checar |
| Versões novas têm resultado misto | objetivo virou servir mais gente com mesmo hardware (menos reasoning, mais cache) | Opus 4.6→4.7→4.8, GPT 5.1→5.5 | Sim como padrão |
| Hype do Mythos é marketing pré-IPO | modelo não auditável, consórcio Glasswing com NDA; vazou por fornecedor | especulação declarada dele | Opinião |
| Travas do Fable estão estritas demais | recusou auditoria do próprio código dele | jun/2026 | Datado (Anthropic prometeu corrigir) |
| Pode ter medido o Opus com "crachá de Fable" | queries de risco caem no fallback para Opus 4.8 | especulação dele | Não verificável |
| Para programar: Opus e/ou GPT | — | recorrente | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Fable 5 | Modelo "Mythos-class" público | Talvez outras tarefas | Código pelo custo; segurança por recusas | API Anthropic, $10/$50 por M tokens | Datado |
| Claude Mythos / Mythos 5 | Modelo restrito ao consórcio Glasswing | — | Indisponível ao público | — | Precisa conferir |
| Claude Opus 4.8 | Padrão para código | Sim | — | Claude Code | Superado por Opus 5/5.5 |
| `Rails.cache` | Guardar estado entre processos | Em vez de hash em memória | — | Rails | Atual |
| Puma multi-worker | Servidor Rails com vários processos | Produção | — | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se sair um modelo "revolucionário" novo, ele mede no mesmo benchmark e recomenda pelo custo-benefício medido, não pelo anúncio. [A]
- Se o PM perguntar "por que o modelo piorou essa semana?", ele explicaria a otimização de custo de inferência das empresas. [A]
- Ao revisar arquitetura gerada, ele olharia primeiro onde fica o estado (sobrevive a restart? a vários processos?). [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** custo-benefício medido; estado fora do processo; juiz cego.
- **Concordo em parte:** os números de mercado (Deloitte, IPOs, avaliação ~US$ 965 bi) vêm de notícias que ele cita; não pude verificar, são posteriores ao meu conhecimento.
- **Discordo / alternativa:** a hipótese de "fallback demais" é especulação; ele mesmo diz que não dá para auditar. Não usar como fato.

## Termos explicados para o PM
- **Inferência:** usar o modelo já treinado para responder (o "atendimento"), diferente de treinar.
- **IPO / S-1:** abertura de capital na bolsa / documento enviado à SEC para isso.
- **Fallback:** cair para outra opção quando a principal recusa ou falha.
- **Singleton process-local:** um único objeto guardado na memória de um processo; outros processos não o enxergam.
- **Destilação:** treinar um modelo menor imitando um maior.

## Ligações
- Cartão anterior: 2026-06-01 Grok 4.3 / MiniMax M3 / Opus 4.8.
- Mesma linha sobre propaganda das empresas: cartão 2026-09-09 "propagandas enganosas da OpenAI, Anthropic, NVIDIA".
