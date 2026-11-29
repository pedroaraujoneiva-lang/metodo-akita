# Entrevista com Yukihiro Matsumoto: parte I (A Filosofia de Ruby)

- **Fonte:** https://akitaonrails.com/2006/10/09/entrevista-com-yukihiro-matsumoto-parte-i/ (tradução da entrevista de Bill Venners, Artima, 2003)
- **Data:** 09/10/2006 · **Tipo:** entrevista (tradução)
- **Situação em 2026:** Atemporal · a filosofia de design do Ruby (felicidade do programador, harmonia acima de ortogonalidade) continua a mesma e explica escolhas da linguagem até hoje.
- **Marcação:** [A] o Akita diz (aqui: o texto traduzido, falas do Matz) · [D] deduzido · [C] complemento seu

## Em uma frase
Ruby foi projetado para o programador se sentir bem programando: código curto, perto de pseudocódigo, com várias maneiras de fazer a mesma coisa, mas com a melhor maneira tornada mais confortável.

## Quando a LLM deve consultar este cartão
- Explicar ao PM por que o Akita escolhe Ruby (produtividade e prazer, não desempenho bruto).
- Decidir entre "uma só maneira de fazer" (Python) e "várias maneiras" (Ruby) num guia de estilo do projeto.
- Desenhar uma API ou DSL interna: evitar combinações de recursos que confundem quem lê.

## Regras práticas
1. Ao desenhar uma API, não junte dois recursos bons que juntos ficam ambíguos para quem lê; escolha um. Combinações "ortogonais" explodem em complexidade. [A]
2. Otimize para o humano que lê e escreve, não para a máquina, até haver um motivo medido. [A]
3. Se a linguagem permite várias formas, o time deve combinar a forma preferida (guia de estilo, linter) para não cobrar do leitor conhecer todas. [D] (ferramentas como RuboCop [C])
4. Para tarefas de texto e automação do sistema (scripts, regex, chamadas ao SO), Ruby é ferramenta natural. [A]
5. "Menor surpresa" é a surpresa de quem já conhece bem a linguagem, não de quem vem de outra. Não julgue uma linguagem pelo estranhamento inicial. [A]

## Decisões e opiniões (do Matz, traduzidas pelo Akita)
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Não existe linguagem perfeita | Todas Turing-completas fazem o mesmo; diferem no "como se sente" | 2003 | Sim |
| Harmonia > ortogonalidade | Recursos combináveis confundem o leitor | 2003 | Sim |
| Mais de uma forma de fazer (herança do Perl) | Liberdade, mas incentivando a melhor forma | 2003 | Sim, é a cultura Ruby |
| Python e Ruby dão poder parecido | Diferença é de sensação, não de capacidade | 2003 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby | Scripts, processamento de texto, apps grandes | Produtividade e legibilidade importam | Quando desempenho bruto de CPU é o requisito [C] | Unix nativo; Windows parcial na época [A] | Ativa (Ruby 3.x, YJIT) [C] |
| Python | Mesma faixa de poder que Ruby | Time quer estilo único | — | Qualquer | Ativa |
| C++ | Exemplo de linguagem que surpreende mesmo após anos | — | Quando a clareza importa mais que controle | Qualquer | Ativa |
| Perl | Origem da filosofia "mais de um jeito" | — | Projetos novos [C] | Unix | Nicho [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "por que Ruby e não X?", a resposta começa por produtividade e clareza do código, não por velocidade. [D]
- Se o PM pedir uma funcionalidade que pode ser feita de dois jeitos parecidos, escolha um e documente. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** foco no humano; em 2026, com LLMs escrevendo código, legibilidade importa ainda mais para revisão.
- **Concordo em parte:** "várias maneiras" ajuda o escritor e custa ao leitor; em times grandes e com IA gerando código, um guia de estilo forte compensa isso.
- **Discordo / alternativa:** nada relevante.

## Termos explicados para o PM
- **Ortogonalidade:** recursos independentes que podem ser combinados livremente. Parece bom, mas a combinação pode ficar difícil de prever.
- **Turing-completa:** linguagem capaz, em teoria, de calcular qualquer coisa que outra calcula.
- **Pseudocódigo:** rascunho do algoritmo em linguagem quase humana.

## Ligações
- Partes II, III e IV desta entrevista (mesmo lote).
