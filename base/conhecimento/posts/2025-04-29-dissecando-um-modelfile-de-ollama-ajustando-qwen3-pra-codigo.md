# Dissecando um Modelfile de Ollama - Ajustando Qwen3 pra código

- **Fonte:** https://akitaonrails.com/2025/04/29/dissecando-um-modelfile-de-ollama-ajustando-qwen3-pra-codigo/
- **Data:** 29/04/2025 · **Tipo:** tutorial
- **Situação em 2026:** Atual · parâmetros de sampling e Modelfile do Ollama funcionam igual; o modelo base (Qwen3 14B) foi superado.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Explica os parâmetros de sorteio do próximo token (temperature, top_p, top_k, min_p, repeat_penalty, num_predict) e cria um Modelfile "qwen3-dev" com temperatura baixa e um system prompt que manda fazer a menor mudança possível sem quebrar o código.

## Quando a LLM deve consultar este cartão
- Ajustar parâmetros de geração para código.
- Escrever um system prompt de agente de código.
- Criar variante de modelo no Ollama.

## Regras práticas
1. Para código, use temperatura baixa (0,1 a 0,2); 0,6 já gerou nomes de variável trocados e até caractere chinês no meio do código; 0 pode ficar repetitivo ou travar em laço. [A]
2. Use `repeat_penalty` moderado (~1,1) para não repetir o mesmo código errado; alto demais deixa a resposta artificial. [A]
3. `top_k` e `top_p` agem juntos: limitam o sorteio aos tokens mais prováveis. Valores sugeridos por terceiros (Temp 0,6, TopP 0,95, TopK 20, MinP 0) são ponto de partida, não verdade. [A]
4. `num_predict` (máximo de tokens de saída): pequeno demais trunca código; ~32k dá folga. [A]
5. No system prompt de código, inclua: mudanças mínimas que resolvam o problema; não mexer em código não relacionado; não renomear sem necessidade e, se renomear, atualizar quem chama; nunca deixar o código quebrado; priorizar correção, não a solução mais rápida e suja. [A]
6. Ao criar Modelfile, parta do original (`ollama show <modelo> --modelfile`), pois não há herança como no `FROM` do Dockerfile. [A]
7. Os números são empíricos: teste no seu caso. [A]
8. IA local puxa muita energia (≈1000 W da tomada por horas no caso dele); dimensione a instalação elétrica. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Qwen3 14B ajustado é bom o suficiente para usar | Refatoração limpa, rápido | Abr/2025 | Superado |
| Às vezes prefere o código do Qwen3 ao do Gemini na refatoração | Comparação de PRs | Abr/2025 | Histórico |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ollama Modelfile | Criar variante com parâmetros e system prompt | Ajustar modelo local | — | Ollama | Atual |
| qwen3-dev (repo dele) | Modelfile pronto | Referência | — | — | Histórico |

## Receitas e comandos
```bash
ollama show qwen3 --modelfile > Modelfile   # editar: PARAMETER temperature 0.1, repeat_penalty 1.1, SYSTEM """..."""
ollama create qwen3-dev -f qwen3-dev.modelfile
aider --watch-files --model ollama_chat/qwen3-dev:latest
```

## Como o Akita decidiria (heurísticas)
- Se o agente está "inventando" nomes ou mudando o que não devia, ele baixaria a temperatura e reforçaria "mudança mínima" no system prompt. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** temperatura baixa e "mudança mínima, nunca deixar quebrado" são regras excelentes para qualquer agente.
- **Concordo em parte:** modelos de raciocínio às vezes recomendam temperaturas maiores (os próprios fabricantes indicam ~0,6 para modo "thinking"); siga a recomendação do fabricante e meça [C].

## Correções
| No original | Correto |
|---|---|
| "Key sampling (sorteio de chaves)" | O termo usual é *token sampling* / parâmetros de amostragem |
| Temperatura "até 1.0" | A temperatura pode passar de 1,0 em muitas APIs (ex.: até 2,0) |

## Termos explicados para o PM
- **Sampling:** a forma de sortear a próxima palavra entre as mais prováveis.
- **Greedy:** sempre escolher a palavra mais provável.
- **Modelfile:** arquivo de receita do Ollama com modelo, parâmetros e prompt de sistema.

## Ligações
- Testando o Qwen3 · https://akitaonrails.com/2025/04/28/testando-o-recem-lancado-llm-open-source-qwen3-com-aider-e-ollama/
