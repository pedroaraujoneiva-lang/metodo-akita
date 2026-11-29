# Entrevista com Yukihiro Matsumoto: parte II (Produtividade Dinâmica com Ruby)

- **Fonte:** https://akitaonrails.com/2006/10/14/entrevista-com-yukihiro-matsumoto-parte-ii/ (tradução de Artima, 2003)
- **Data:** 14/10/2006 · **Tipo:** entrevista (tradução)
- **Situação em 2026:** Atemporal · explica metaprogramação, mixins e a troca produtividade × desempenho que ainda definem Ruby; só a frase "não me importo com performance" envelheceu (Ruby hoje investe em JIT).
- **Marcação:** [A] texto traduzido (falas do Matz) · [D] deduzido · [C] complemento seu

## Em uma frase
Recursos dinâmicos (adicionar métodos em tempo de execução) servem para bibliotecas e metaprogramação, não para uso casual; mixins dão o benefício da herança múltipla sem a bagunça; e a robustez vem de testes, não de tipos.

## Quando a LLM deve consultar este cartão
- Decidir se usa metaprogramação (monkey patching, `define_method`, `method_missing`) no código de aplicação.
- Compartilhar comportamento entre classes em Ruby (módulo/mixin × herança).
- Discutir tipagem estática × testes com o PM.

## Regras práticas
1. Não use recursos dinâmicos (adicionar ou trocar métodos em tempo de execução) no código do dia a dia; reserve para bibliotecas que precisam se adaptar (proxies, DSLs). [A]
2. Para compartilhar comportamento entre classes sem relação de herança, use `module` + `include` (mixin), mantendo a herança simples como árvore. [A]
3. Antes de escrever um algoritmo, procure o método pronto na biblioteca padrão (ex.: `sort_by` em vez de montar a transformada schwartziana). [A]
4. Garanta robustez com testes unitários; em linguagem dinâmica, testes substituem boa parte do que o compilador checaria. [A]
5. Desempenho é problema do implementador da linguagem; no design do seu código, foque no humano e só otimize medindo. [A base · D regra para aplicações]

## Decisões e opiniões (do Matz)
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Herança simples é uma qualidade | Árvore simples é fácil de entender | 2003 | Sim |
| Eficiência = produtividade do programador | Máquinas ficam mais rápidas todo ano | 2003 | Em parte: a Lei de Moore desacelerou; Ruby 3 tem YJIT [C] |
| Robustez vem de testes, não de declaração de tipos | Precisa testar de qualquer jeito | 2003 | Em parte: Ruby ganhou RBS/Sorbet opcionais [C] |
| Ruby evita erros graves de memória | Checa limites de array, sem ponteiros | 2003 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby modules/mixins | Compartilhar implementação | Comportamento comum fora da hierarquia | Para esconder acoplamento demais [C] | Qualquer | Atual |
| Java (interfaces, inner classes) | Contraste | — | — | JVM | Ativa |
| Lisp | Origem de mixins e closures | — | — | — | Histórica/nicho |
| Perl (transformada schwartziana) | Exemplo de padrão que Ruby simplifica | — | — | Unix | Nicho [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "deixa mais flexível com mágica", o padrão é código explícito; metaprogramação só em biblioteca bem testada. [D]
- Se o PM perguntar "como garantimos que não quebra?", a resposta é testes automatizados. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** metaprogramação com parcimônia; mixins; testes como rede de segurança.
- **Concordo em parte:** "não me importar com performance" — em 2026 o próprio Ruby investe em JIT (YJIT) e o custo de servidor importa; ainda assim, para a maioria dos apps web o gargalo é banco e rede.
- **Discordo / alternativa:** tipos opcionais (RBS, Sorbet) ajudam projetos grandes e LLMs a acertar; não substituem testes, complementam.

## Termos explicados para o PM
- **Metaprogramação:** código que escreve ou altera código enquanto roda.
- **Mixin:** pacote de métodos que se "mistura" em várias classes.
- **Proxy:** objeto intermediário que repassa chamadas para outro.

## Ligações
- Partes I, III e IV desta entrevista; "Metaprogramação em Ruby: é tudo sobre Self" (2009, mesmo lote).
