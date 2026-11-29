# Ex Manga Downloadr - Parte 3: Suporte ao Mangafox!

- **Fonte:** https://akitaonrails.com/2015/12/02/ex-manga-downloadr-parte-3-suporte-ao-mangafox/
- **Data:** 02/12/2015 · **Tipo:** tutorial (projeto de aprendizado)
- **Situação em 2026:** Datado · os sites e bibliotecas (HTTPotion, Poolboy no lugar de `Task.async_stream`) envelheceram; as técnicas (suportar várias fontes com mesma interface, descompactar gzip, retomar processo de onde parou, ajustar concorrência à fonte) continuam úteis.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Para suportar um segundo site, o Akita replica os módulos de parser com a mesma interface, escolhe o módulo em tempo de execução pelo nome, trata respostas gzip, pula arquivos já baixados, serializa a lista de imagens para retomar o trabalho e reduz a concorrência (50 → 5) para um site instável.

## Quando a LLM deve consultar este cartão
- Integrar várias fontes/fornecedores com o mesmo fluxo.
- Tornar processos longos retomáveis e resistentes a sites instáveis.

## Regras práticas
1. Para várias fontes, mantenha a mesma interface (mesmas funções) em módulos diferentes e escolha qual usar por parâmetro. [A]
2. Valide parâmetros de entrada (ex.: fonte desconhecida) antes de converter texto em nome de módulo. [A, pendência admitida]
3. Trate respostas comprimidas (gzip) mesmo quando não pediu. [A]
4. Torne processos longos retomáveis: pule o que já foi feito (arquivo existe) e salve resultados intermediários (lista de URLs serializada). [A]
5. Ajuste a concorrência à capacidade do serviço externo; site instável pede pool menor (mais lento, porém confiável). [A]
6. Copiar e colar só para provar a ideia; depois extraia o comum. [D, coerente com o método]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Mangafox é instável ou derruba scrapers | Timeouts frequentes | 2015 | Histórico |
| Ainda não sabe fazer retry direito com HTTPotion | Dúvida aberta | 2015 | Hoje Req tem retry embutido [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Poolboy + GenServer | Pool de workers | Limitar concorrência | Casos simples (use `Task.async_stream`) [C] | BEAM | Poolboy pouco mantido [C] |
| `:zlib`, `:erlang.term_to_binary` | Gzip, serialização nativa | — | Dados de fontes não confiáveis (desserializar) [C] | BEAM | Atuais |
| `mix escript.build` | Gerar executável CLI | Ferramentas CLI | — | Precisa de Erlang instalado | Atual |
| HTTPotion, Floki | HTTP, parse HTML | — | HTTPotion (obsoleto) [C] | — | — |

## Como o Akita decidiria (heurísticas)
- Integração com fornecedor instável: concorrência baixa, retomada e retry. [A/C]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** retomar e limitar concorrência.
- **Concordo em parte:** `String.to_atom` com entrada do usuário pode esgotar a tabela de átomos se não validar; use um mapa fixo. [C]
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| Comentário diz que serializa com `binary_to_term` e desserializa com `term_to_binary` | É o contrário (o código está certo) [C] |
| `File.read(dump_file)` passado direto a `binary_to_term` | `File.read!` (o `read` devolve `{:ok, bin}`) [C] |

## Termos explicados para o PM
- **Pool de workers:** número fixo de trabalhadores que atendem tarefas, evitando sobrecarga.
- **Serializar:** salvar dados da memória num arquivo para recuperar depois.
- **gzip:** formato de compressão.

## Ligações
- "Ex Manga Downloadr, um exercício com Elixir" (mesmo lote).
