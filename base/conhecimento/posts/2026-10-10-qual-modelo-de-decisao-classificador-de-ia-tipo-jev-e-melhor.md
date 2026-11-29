# Qual modelo de decisão/classificador de IA tipo Jev é melhor?

- **Fonte:** https://akitaonrails.com/2026/10/10/qual-modelo-de-decisao-classificador-de-ia-tipo-jev-e-melhor/
- **Data:** 10/10/2026 · **Tipo:** benchmark (modelos de decisão/classificação)
- **Situação em 2026:** Atual · benchmark mais recente do acervo sobre classificadores (23 configurações, EN e PT-BR); preços e versões são de out/2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Nos casos dele (metade em português), Perplexity Decider 27B e Decision 3.0 (abertos) lideram com 99,4%; na nuvem, Microsoft Decision-1 empata com o Jev (97,6%) custando um terço; localmente, 4B como Jebadiah dão ~90% a 39 ms numa RTX 5090; modelos minúsculos de fábrica acertam como moeda; e regra numérica/política estruturada fica no `if`, não no modelo.

## Quando a LLM deve consultar este cartão
- Escolher classificador/modelo de decisão para um sistema (triagem, roteamento, moderação, políticas).
- Decidir entre serviço hospedado e modelo local; escolher hardware (RTX 5090 vs memória unificada).
- Classificar texto em português.
- Usar limiar de confiança para automatizar decisões.

## Regras práticas
1. Ordem de avaliação na nuvem (out/2026): Microsoft Decision-1 (mais barato, 100% em PT compacto) → Jev (mais rápido, erra diferente) → OpenAI Decisions (integração trivial se já usa OpenAI) → Clef-flash (mais barato por token, fraco em PT). [A]
2. Melhor aberto em casa: Perplexity Decider 27B ou Decision 3.0 (~49 GB de pesos, ~1,5 s/decisão no Strix Halo; não cabem em 32 GB). Local com qualidade e velocidade: Jebadiah 4B v2 / Mapika / Kev 4B (87-90%); rode os três num piloto. [A]
3. Mande exemplos no prompt ou contexto longo? Kev 9B ganha do 4B; só regra+texto, o 4B basta. [A]
4. Limiar numérico, política de severidade com fatos estruturados e permissão de ferramenta ficam em código; o modelo só extrai fatos do texto livre. [A]
5. Confiança alta não é segurança: valide o limiar na sua distribuição (Julia-1 errou 48 de 71 palpites acima de 0,9; Decision 3.0 Edge, 14 de 68). [A]
6. Em português: orce ~14-15% mais tokens; teste PT separadamente (vários modelos caem 1-14 pontos). [A]
7. Exemplo no prompt não salva modelo fraco; valide em tráfego real. [A]
8. Monte o benchmark antes de rodar (congelado em git, hash do dataset), mesmo texto/instruções/opções para todos, sem ajuste após ver resultado; inclua variantes (ordem invertida, rótulos opacos, comentário malicioso para ignorar) e intervalos por bootstrap sobre famílias de cenário. [A]
9. Inclua uma linha de base (LLM comum lendo probabilidade de tokens) para medir quanto o treino especializado compra (+13-16 pontos nos 4B). [A]
10. Custo local não é zero: máquina, horas configurando (ROCm deu um dia de trabalho), manutenção; não compre hardware só para economizar ~R$100 por milhão de decisões. [A]
11. Hospedado sob alias muda por baixo (Clef-flash local e hospedado divergiram em 19 de 504); fixe hash local se reprodutibilidade importa; guarde respostas. [A]
12. Hardware: "velocidade ou capacidade" — RTX 5090 voa até 9B; os 27B campeões só cabem em memória unificada (Strix Halo). [A]
13. Verifique truncamento de contexto (Laya truncou todo o português longo com limite de 512 tokens). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Diferença de preço entre hospedados é irrelevante perto do custo de errar | Jev +9 centavos por 10 mil e ~1.000 erros a menos que Clef-flash | out/2026 | Sim |
| 10 mil decisões no Jev custam ~R$1; 1 milhão < R$100 | casos curtos (~450 tokens) | — | Atual |
| Tamanho ajuda até 4B; depois a receita de treino manda mais | Kev 0,8B 63% → 4B 87% → 9B 88% | — | Sim |
| Laya/Julia/d3-edge são outra categoria (borda, offline, com ajuste fino) | não testou ajuste fino | — | Sim |
| Benchmark sintético e pequeno, casos escritos com IA | 130 + 84 famílias de cenário | ressalva dele | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Microsoft Decision-1 | Classificador hospedado barato | 1º candidato na nuvem, PT | Latência crítica (422 ms); contexto longo em PT | OpenRouter (modalidade decisions) | Atual |
| Jev 1.13 | Classificador hospedado | Precisão sem operar nada | Dependência de fornecedor | API | Atual |
| OpenAI Decisions (gpt-6-luna) | Decisão tipada | Quem já usa OpenAI | Limiar numérico | API | Beta |
| Clef / Clef-flash | Hospedado/aberto | Franquia grátis diária | PT (flash) | Cloudflare Workers AI | Atual |
| Perplexity Decider 1.1 27B, Decision 3.0 | Topo aberto | Máquina com ~64 GB unificada | GPU 32 GB | ROCm/CUDA | Atual |
| Jebadiah 4B, Mapika 4B, Kev 4B/9B | Local 4B | RTX 16 GB+ | — | CUDA (ROCm dá trabalho) | Atual |
| Laya, Julia-1, Decision 3.0 Edge, GLiNER | Encoders minúsculos | Borda/offline com ajuste fino | De fábrica | CPU/GPU | Atual |
| Protocolo SystemOne (`POST /v1/systemone`) | Interface comum | Trocar modelo trocando a porta | — | HTTP | Atual |
| ROCm (Strix Halo gfx1151) | GPU AMD | Se já tem | Esperar "um comando" | `HSA_OVERRIDE_GFX_VERSION=11.5.1` | Atual |

## Receitas e comandos
```sh
pip install "kev @ https://github.com/jaredpalmer/kev/archive/fc4a17e194bca35a48c57211392ec49ea54a94ac.tar.gz"
python -m kev.serve --run jaredpalmer/kev-4b --host 0.0.0.0 --port 8000 --device cuda
curl -s http://localhost:8000/v1/systemone -H 'content-type: application/json' -d '{
  "model": "kev-4b",
  "state": "Cliente diz que foi cobrado duas vezes e pede o estorno.",
  "questions": {"fila": {"type": "choice", "instructions": "Escolha a fila correta.",
    "criteria": {"financeiro": "Cobrança, estorno.", "tecnico": "Erro, bug.", "vendas": "Upgrade, plano."}}}
}'
```
- Aplique limiar sobre a distribuição devolvida, logue e mande para revisão humana abaixo do limiar. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM quiser classificar documentos em português, ele testaria Microsoft Decision-1 e Jev hospedados, e um 4B local se privacidade importar, com os documentos reais dele. [A/D]
- Se a decisão é numérica ou de política estruturada, um `if` resolve com 100% e zero latência. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** metodologia, regras de limiar e "regra no código".
- **Concordo em parte:** 12 cenários por célula é pouco; ele admite. Para o PM, o mais valioso é o método de piloto, não o ranking.
- **Discordo / alternativa:** nada. Modelos posteriores ao meu conhecimento.

## Termos explicados para o PM
- **Brier / ECE:** medidas de quão boa é a probabilidade dada pelo modelo (menor = melhor).
- **Bootstrap:** técnica estatística para estimar margem de erro reamostrando os dados.
- **BF16:** formato numérico de 16 bits usado para guardar pesos.
- **ROCm / CUDA:** plataformas de software para usar GPUs AMD / NVIDIA.
- **Memória unificada:** CPU e GPU compartilham a mesma RAM (permite modelos grandes, mas mais lentos).

## Ligações
- Repositório: https://github.com/akitaonrails/jev-docs-benchmarks
- Cartões 2026-10-03 (hype do Jev), 2026-09-16 (TypeSafe).
