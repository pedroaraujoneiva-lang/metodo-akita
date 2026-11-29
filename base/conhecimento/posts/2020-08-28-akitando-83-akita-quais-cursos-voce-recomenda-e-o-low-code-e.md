# [Akitando #83] "Akita, quais Cursos você recomenda? E o Low-Code? E o GPT-3?"

- **Fonte:** https://akitaonrails.com/2020/08/28/akitando-83-akita-quais-cursos-voce-recomenda-e-o-low-code-e-o-gpt-3/ · vídeo https://www.youtube.com/watch?v=1RARFXh_aa0
- **Data:** 28/08/2020 · **Tipo:** transcrição Akitando #83 (rant)
- **Situação em 2026:** Histórico · a visão sobre IA ("não substitui programador por décadas", "só gera trechos") foi revista pelo próprio Akita em 2025-2026; a parte de carreira, cursos e low-code continua atemporal.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Ferramentas (cursos, low-code, GPT-3) são temporárias; o que protege a carreira é base teórica e a capacidade de aprender sozinho, não atalhos.

## Quando a LLM deve consultar este cartão
- O PM pergunta se deve usar uma plataforma low-code/no-code em vez de código próprio.
- Explicar ao PM por que "operar uma API de IA" não é o mesmo que entender IA.
- Comparar a visão do Akita sobre IA em 2020 com a de 2026 (evolução de opinião).
- Avaliar código de candidatos ou de fornecedores (o que o código revela).

## Regras práticas
1. Quando o projeto é um cadastro simples, um fluxo simples ou relatórios simples de uma empresa pequena, low-code/no-code é legítimo e pode substituir planilhas, porque custa pouco. [A] Não vale quando o sistema é o núcleo do negócio ou precisa evoluir: aí a dependência do fornecedor pesa. [D]
2. Antes de adotar uma ferramenta proprietária (low-code ou API fechada), pergunte "e se o fornecedor descontinuar?"; conhecimento preso a ela não migra. [A]
3. Ao fazer uma tarefa com partes fáceis e difíceis, comece pelas difíceis/importantes; quem enfeita o fácil primeiro estoura o prazo com o difícil por fazer. [A]
4. Ao avaliar código de terceiros, leia o código antes do currículo para não enviesar; o código mostra nível, cuidado e ética (cópia, `console.log` esquecido). [A]
5. Para entender IA, ML, data science ou computação gráfica, a base é matemática (cálculo, álgebra linear, estatística, probabilidade); sem ela você é "operador de ferramenta". [A]
6. Use cursos como "rodinhas da bicicleta": cobrem no máximo ~20% de um tema; o resto se aprende sozinho, lendo direto a fonte (papers, documentação). [A]
7. Desconfie de hype de quem vende algo (Elon Musk, empresas de cursos, influenciadores); leia o artigo original. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Low-code "não é programação" | Como miojo não é gastronomia; não há caminho de evolução dele para programação | 2020, OutSystems, Honeycode | Em parte: plataformas cresceram, mas o lock-in continua [C] |
| Low-code é útil para micro e pequenas empresas | Não têm dinheiro para sistema sob medida | 2020 | Sim [D] |
| IA não substitui programadores pelas próximas décadas | GPT-3 só imita padrões, custa caríssimo e é fechado | GPT-3, 2020 | Não como escrito: em 2026 ele próprio constrói apps inteiros com agentes (ver cartões de vibe code) [D] |
| Telas/CRUD repetitivo tende a ser automatizado | Valor decrescente, já acontecia com VB, RN, Flutter | 2020 | Sim, e acelerou com LLMs [C] |
| O que torna obsoleto é a falta de esforço de aprender | Ferramentas mudam a cada 5-10 anos | Atemporal | Sim |
| Sucesso de software não é só código | Ex.: Gates e o acordo DOS-IBM | Atemporal | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| OutSystems, Amazon Honeycode, Monday.com | Low-code/no-code | Cadastros e fluxos simples de empresa pequena | Núcleo do negócio, sistema que vai crescer | Web/SaaS | Honeycode foi descontinuado pela AWS em 2024, o que confirma o risco apontado [C] |
| GPT-3 (OpenAI) | Geração de texto/código | Na época, só demos | — | API fechada | Superado por gerações muito mais capazes [C] |
| DeepMind (AlphaGo, Atari) | Exemplo de aprendizado por reforço | — | — | — | Histórico |
| 3Blue1Brown (série de redes neurais) | Entender deep learning visualmente | Para aprender conceitos | — | YouTube | Atual [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "vamos fazer isso no no-code para ir mais rápido", ele aceitaria para coisa pequena e descartável, mas alertaria sobre ficar refém do fornecedor. [D]
- Se o PM perguntar "qual curso eu faço?", ele responderia "tanto faz; estude a base e aprenda a aprender". [A]
- Se alguém apresentar uma notícia bombástica de IA, ele leria o paper e procuraria custo, limites e quem lucra com o hype. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** lock-in de ferramentas proprietárias, valor da base matemática, ceticismo com hype, ordem "difícil primeiro".
- **Concordo em parte:** "IA não vai além de trechos de código por décadas". Errou o prazo: em 2025-2026 agentes de código entregam apps completos (o próprio Akita mostra isso). Mas a tese de fundo dele em 2026 continua parecida: a IA amplifica quem sabe programar e não substitui o julgamento.
- **Discordo / alternativa:** "não existe caminho de low-code para programação". Para um PM não-dev, montar um protótipo em no-code ou com agente de IA pode ser um bom primeiro passo para entender o problema, desde que o protótipo seja tratado como descartável.

## Correções
| No original | Correto |
|---|---|
| "OpenAI do Elon Musk" | Musk foi cofundador e saiu do conselho em 2018; em 2020 ele não controlava a OpenAI |
| "Lei de Ahmdal" | Lei de Amdahl |
| GPT-3 "processou 175 bilhões de parâmetros" | O modelo *tem* 175 bilhões de parâmetros (pesos); não é quantidade processada |

## Termos explicados para o PM
- **Low-code / no-code:** plataformas em que se monta um app arrastando blocos, com pouco ou nenhum código.
- **Lock-in (dependência do fornecedor):** quando sair de uma ferramenta custa tão caro que você fica preso a ela.
- **Transformer:** a arquitetura de rede neural por trás dos GPTs; processa o texto em paralelo, ao contrário das redes antigas que iam palavra por palavra.
- **Lei de Amdahl:** o ganho de paralelizar tem limite, porque sempre sobra uma parte que precisa rodar em sequência.

## Ligações
- [Akitando #135] ChatGPT Consegue te Substituir? (2023) · https://akitaonrails.com/2023/01/05/akitando-135-chatgpt-consegue-te-substituir-entendendo-jobs-assincronos/
- RANT: IA acabou com os programadores? (2026) · https://akitaonrails.com/2026/02/08/rant-ia-acabou-com-programadores/
