# Off-Topic: Não tenha esperança com Política - Como se tornar imune

- **Fonte:** https://akitaonrails.com/2026/07/01/rant-nao-tenha-esperanca-com-politica-como-se-tornar-imune/
- **Data:** 01/07/2026 · **Tipo:** ensaio (opinião pessoal, com aviso explícito de que não é conselho financeiro, jurídico ou tributário)
- **Situação em 2026:** Atual · é o texto mais recente do lote; mostra que os valores de 2007-2018 (responsabilidade individual, evidência, inglês, independência) seguem os mesmos, agora aplicados a risco e planejamento de vida.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Trate política como risco ambiental a administrar, não como torcida: planeje para que seu plano funcione com qualquer governo, elimine pontos únicos de falha ("faça backup da própria vida") e busque conhecimento e profissionais competentes em vez de esperança.

## Quando a LLM deve consultar este cartão
- Planejamento de produto ou empresa sujeito a mudanças regulatórias, tributárias ou de mercado.
- Avaliar dependência de um único fornecedor, plataforma, moeda ou cliente.
- Comparar valores ao longo do tempo (nominal x real, inflação).
- Entender o Akita de 2026 e a coerência com textos antigos.

## Regras práticas
1. Planeje para o cenário de que nada vai melhorar; se melhorar, é bônus. Não baseie o plano em promessa externa. [A]
2. Elimine pontos únicos de falha: uma moeda, um banco, um empregador, uma plataforma que pode banir, uma fonte de renda. "Todo programador entende backup. Faça backup da própria vida." [A]
3. Opcionalidade dá poder de negociação: "quem só tem uma opção obedece; quem tem várias, negocia". [A]
4. Separe sintoma de causa: preço subindo é sintoma; a causa persistente envolve moeda, crédito, expectativa e situação fiscal. [A]
5. Compare valores em termos reais: ganho nominal pode ser perda depois da inflação (ex.: casa de R$ 500 mil em 2006 vendida por R$ 1,2 milhão em 2026 perdeu poder de compra com IPCA ~197%). [A]
6. Em temas de imposto, patrimônio e contratos, "depende do caso": consulte contador e advogado de verdade, não influenciador; não copie estrutura vista em vídeo. [A]
7. Chame as coisas pelo nome certo (evasão x elisão, offshore declarada x sonegação); precisão evita decisões erradas. [A]
8. Não seja "o nerd que só entrega tarefa e vai embora": conheça financeiro, jurídico, vendas, operações. [A]
9. Aprenda inglês e construa uma profissão vendável fora; programação é uma das poucas profissões brasileiras exportáveis, mas é trabalho de décadas. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Política virou futebol; pare de torcer | Defender escudo em vez de política pública | 2026 | Coerente com 2007 ("não torço para time de tecnologia") [D] |
| Ele vota, lê notícias, mas não entrega a sanidade a isso | Não é alienação | 2026 | Postura declarada |
| Dólar segue centro do sistema financeiro | BIS: ~90% das transações de câmbio | 2026 | Dado citado; conferir fonte [C] |
| Mercado remoto ficou mais difícil (layoffs, IA), mas ainda há caminho | Concorrência global | 2026 | Atual |
| Separação total de bens é a forma "mais respeitosa" de casar; ter filhos quando puder pagar saúde e escola privadas | Opinião pessoal | 2026 | Opinião de vida; não aplicável ao projeto [C] |
| Hiperinflação dos anos 80 e Plano Collor ensinam: "o sistema protege o sistema, você protege você" | Memória pessoal | 2026 | Valor pessoal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Séries do SGS/Banco Central (IPCA 433, PTAX 1) | Dados oficiais de inflação e câmbio via API | Cálculos de valor real | — | Web/API | Atual |

## Receitas e comandos
Correção de valor pela inflação acumulada [A exemplo · C fórmula]: `valor_real_equivalente = valor_inicial × (1 + inflação_acumulada)`. Ex.: 500.000 × 2,97 ≈ 1.485.000. A API do Banco Central serve as séries em JSON: `https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados?formato=json` (IPCA mensal; acumule multiplicando `(1 + taxa/100)`). [C]

## Como o Akita decidiria (heurísticas)
- Se o produto do PM depender de uma única plataforma (loja de apps, rede social, um provedor de nuvem), ele planejaria alternativa ou saída. [D]
- Se o PM fizer projeções financeiras de vários anos, ele exigiria valores corrigidos pela inflação. [D]
- Se surgir dúvida tributária ou jurídica, ele mandaria consultar profissional e não decidiria por thread de internet. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** gestão de risco, redundância e preferência por profissionais qualificados valem para vida e para software.
- **Concordo em parte:** a leitura econômica (inflação por causa fiscal/monetária) é a visão ortodoxa majoritária, mas o texto tem viés de opinião; trate números como "conferir na fonte". [C]
- **Discordo / alternativa:** opiniões sobre casamento, filhos e serviço público são pessoais e políticas; a LLM não deve levá-las ao PM. [C]

## Termos explicados para o PM
- **Ponto único de falha:** parte que, se quebrar, derruba tudo.
- **Valor nominal x real:** o número na nota x o que ele compra depois da inflação.
- **Float:** dinheiro que fica parado entre receber e pagar e pode render nesse intervalo.
- **Elisão x evasão fiscal:** reduzir imposto dentro da lei x sonegar.
- **Opcionalidade:** ter alternativas para poder escolher.

## Ligações
- Off Topic: Inimigos da Razão (2007): https://akitaonrails.com/2007/08/23/off-topic-inimigos-da-razo/
- Iniciativa THE CONF (2016, inglês como língua franca): https://akitaonrails.com/2016/10/20/iniciativa-the-conf/
- [Off-Topic] Se Você Precisa de "Validação", Provavelmente está Errado (2016): https://akitaonrails.com/2016/04/20/off-topic-se-voce-precisa-de-validacao-provavelmente-esta-errado/
