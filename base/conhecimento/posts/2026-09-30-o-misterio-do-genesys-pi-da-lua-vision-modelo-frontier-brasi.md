# O Mistério do Genesys PI da LUA Vision - Modelo Frontier Brasileiro??

- **Fonte:** https://akitaonrails.com/2026/09/30/o-misterio-do-genesys-pi-da-lua-vision-modelo-frontier-brasileiro/
- **Data:** 30/09/2026 · **Tipo:** benchmark + análise forense de caixa-preta
- **Situação em 2026:** Atual · leitura mais recente do acervo sobre o Genesys PI; o método forense (tokenizador como impressão digital, separar checado de alegado) é atemporal.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Com o cache de prompt corrigido, o Genesys PI House refez o v4 em 95,5 (custo −85%) e auditou bem o ai-jail; a forense mostra tokenizador `o200k_base` da OpenAI (exclui Qwen/DeepSeek/Llama/Mistral rebatizados) e não parece proxy, mas "treinado do zero, pós-transformer, em hardware AMD/ARM sem CUDA" segue só a palavra da empresa.

## Quando a LLM deve consultar este cartão
- Investigar a origem/linhagem de um modelo ou fornecedor de IA sem acesso aos pesos.
- Interpretar variação de nota entre rodadas de um benchmark.
- Usar dois modelos para auditoria de segurança e cruzar resultados.
- PM considerar modelo on-premise para dados sensíveis.

## Regras práticas
1. Separe sempre "checado por mim" de "eles dizem"; afirmação extraordinária exige evidência proporcional (pesos, tokenizador, receita de treino, curva de loss, benchmark held-out próprio). [A]
2. Tokenizador é impressão digital de linhagem: fine-tune/LoRA herdam o do modelo base. Compare contagens de tokens cobradas pela API em strings discriminantes (chinês, dígitos, emoji ZWJ) com tokenizadores de referência. [A]
3. Teste de proxy: veja quais parâmetros a API aceita/rejeita e os cabeçalhos HTTP; um proxy transparente repassaria parâmetros e deixaria rastro. Fraquezas próprias e estáveis indicam modelo próprio. [A]
4. Peça a um modelo para revisar seu método como avaliador hostil, para cortar conclusões mais fortes que os dados. [A]
5. Notas de rodada única têm ruído grande (GPT 5.5: 100 → 91 sem mudar nada); trate como faixa e não premie uma rodada só (manteve a original no ranking). [A]
6. Confirme correções do fornecedor por conta própria (probe: `cached_tokens: 4121/4124` provou o cache). [A]
7. Para auditoria de segurança séria: rode duas auditorias independentes com modelos diferentes, sem uma ver a outra, depois cruze e compare com advisories externos; nenhuma auditoria sozinha fecha a lista. [A]
8. "Não encontrei correlação" significa "entre os que testei"; destilação vs treino do zero não se separa em caixa-preta. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| House 95,5 (empataria com Fable 5.1 e GPT 6 Luna); Enterprise 82 (~$2,40) | reteste após correção de cache | 30/09/2026 | Atual (uma rodada) |
| Genesys PI produziu a auditoria de segurança mais forte de duas | 26 achados, pegou 4 de 5 do advisory mais grave | — | Um caso |
| Modelos de trilhão de parâmetros são mais marketing que necessidade; modelo menor com boa capacidade agêntica vence | opinião dele e do CTO; o benchmark mostra baratos empatando com caros | — | Opinião |
| "O pico de raciocínio ficou pra trás" (era GPT-4/primeiros "o") | opinião não medida, declarada | — | Opinião |
| Inconsistência: paper sobre "imposto do token" do português vs API que usa o200k (1,31 tokens/token inglês) | — | — | Em aberto |
| On-premise por licença, modelo nível Grok: divisor de águas se entregue | setor regulado | preço sai 07/10/2026 | Conferir |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Genesys PI House/Enterprise | LLM on-premise nacional | Avaliar em setor regulado | Sem verificar sua própria carga | Licença on-premise | Conferir |
| tiktoken o200k_base / cl100k, tokenizadores Qwen/DeepSeek/Llama/Mistral | Comparação forense | Investigar linhagem | — | Python | Atual |
| gpt-oss (o200k_harmony) | Modelo aberto da OpenAI | — | Agente de código (não completou o v4) | — | Atual |
| ai-jail 2.3.0 | Alvo da auditoria | — | — | Rust | Atual |

## Como o Akita decidiria (heurísticas)
- Se um fornecedor alegar algo improvável, ele testaria tudo o que dá em caixa-preta e declararia o que fica em aberto. [A]
- Para auditar segurança do produto do PM, rodaria dois modelos independentes e cruzaria. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** método forense e honestidade sobre limites.
- **Concordo em parte:** o entusiasmo ("não deveriam existir") é forte para algo ainda não certificado; ele mesmo marca como não verificado.
- **Discordo / alternativa:** nada.

## Termos explicados para o PM
- **Tokenizador:** regra que corta texto em pedaços (tokens) que o modelo entende; cada família tem o seu.
- **Destilação:** treinar um modelo imitando respostas de outro.
- **Proxy:** intermediário que só repassa pedidos a outro serviço.
- **On-premise:** rodando nos servidores do próprio cliente.
- **Held-out:** teste que o fornecedor nunca viu.

## Ligações
- Cartão 2026-09-23 (Genesys PI, 1ª rodada); 2026-06-15 (Rio 3.5, outro caso de linhagem).
