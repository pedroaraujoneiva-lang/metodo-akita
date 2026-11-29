# Por que Testar?

- **Fonte:** https://akitaonrails.com/2007/08/25/por-que-testar/
- **Data:** 25/08/2007 · **Tipo:** ensaio + dica de ferramenta
- **Situação em 2026:** Atemporal (a tese) · Obsoleto (as ferramentas) · o Problema da Parada não muda; ZenTest/autotest, rcov e plugins Rails 1.x foram substituídos.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Nenhum programa consegue provar que qualquer outro programa funciona (Problema da Parada, Turing 1936); por isso a única defesa prática é cobrir o código com testes em várias camadas (unitário, funcional, integração), sabendo que eles reduzem risco, não dão certeza.

## Quando a LLM deve consultar este cartão
- O PM pergunta "por que gastar tempo com testes?" ou "dá para o computador verificar sozinho se o código está certo?".
- Planejar a estratégia de testes de um projeto novo.
- Explicar por que testar peças isoladas não basta.
- Explicar limites de antivírus, analisadores estáticos ou "verificadores automáticos".

## Regras práticas
1. Cubra o sistema com o máximo de testes de qualidade possível, porque é matematicamente impossível um verificador garantir 100% de correção em 100% dos casos. [A]
2. Não presuma que um algoritmo funciona para todos os casos só porque passou em uma ou duas dúzias de exemplos. [A]
3. Teste em camadas: unitário para cada peça; funcional quando as peças se juntam; integração para o conjunto maior. Peças corretas isoladas não garantem o todo correto. [A]
4. Rode os testes automaticamente a cada mudança (o "autotest" da época), para ver na hora o que quebrou. [A] Hoje: `guard`, modo watch do test runner, ou CI a cada push. [C]
5. Meça a cobertura de testes para saber o que falta cobrir. [A] Cobertura alta não é prova de testes bons; use como mapa de lacunas, não como meta cega. [C]
6. Leia sobre TDD (escrever o teste antes) e BDD (descrever comportamento); o Rails incentiva. [A]
7. Para descobrir se um problema novo é impossível de resolver em geral, tente reduzi-lo ao Problema da Parada (ex.: antivírus perfeito). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Testar é obrigação, não dogma | Limite matemático (indecidibilidade da parada) | 2007, Rails 1.x | Sim |
| Antivírus perfeito é impossível | Redução ao Problema da Parada | Teórico | Sim |
| Quanto maior o programa, mais difícil prever o resultado | Combinação de partes aumenta os estados possíveis | Geral | Sim |
| Conhecer ciência da computação gera soluções criativas | "Subir no ombro de gigantes" | Geral | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ZenTest / autotest | Rodar testes a cada alteração | — | Hoje | Ruby | Obsoleto; use `guard` ou watch mode [C] |
| redgreen / win32console | Cores no terminal | — | Hoje | Ruby (Windows para win32console) | Obsoleto |
| rcov + rails_rcov | Cobertura de código | — | Hoje | Ruby 1.8 | Obsoleto; use SimpleCov [C] |
| RSpec | Testes no estilo BDD | Projetos Ruby | — | Ruby | Atual |
| Test::Unit / Minitest (rake test) | Testes padrão do Rails | Projetos Rails | — | Ruby | Atual (Minitest) [C] |

## Receitas e comandos
Comandos da época (Rails 1.x, Ruby 1.8), só como registro; não use hoje:
```bash
sudo gem install ZenTest -y
autotest rails
gem install rcov
./script/plugin install http://svn.codahale.com/rails_rcov
```
Equivalente moderno [C]: `bundle add simplecov guard-minitest --group test`, ou `bin/rails test` no CI.

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para "pular os testes para entregar mais rápido", ele diria que nenhuma ferramenta substitui testes e que sem eles você só *presume* que funciona. [D]
- Se o PM perguntar se uma ferramenta promete detectar "todos os bugs" ou "todas as ameaças", ele diria que isso é impossível em geral. [A]
- Se o projeto juntar muitos módulos, ele pediria testes de integração além dos unitários. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a fundamentação teórica e a necessidade de testes em camadas.
- **Concordo em parte:** o Problema da Parada é uma justificativa elegante, mas o motivo prático dos testes é mais simples: humanos erram e código muda. Verificação formal e tipos estáticos resolvem parte do problema para propriedades restritas (o teorema não proíbe isso). [C]
- **Discordo / alternativa:** chamar programas grandes de "Turing Machine não-determinística" é uso impreciso do termo: complexidade não é não-determinismo. [C]

## Correções
| No original | Correto |
|---|---|
| Números perfeitos: 6, 28, 496, 8218 | O quarto é 8128 |
| Halting Problem é "inconclusivo" | O termo técnico é "indecidível" |
| Comandos `gem install ZenTest y`, `plugin install x <url>` | Flags corretas: `-y`; o `x` é `-x` (svn:externals) |
| Exemplo Ruby: `break` encontra ímpar perfeito | Começa em n=1; como a soma dos divisores próprios de 1 é 0, não para em 1, o código está correto mas é lento (O(n) por número) [C] |

## Termos explicados para o PM
- **Problema da Parada:** provou-se em 1936 que não existe programa capaz de dizer, para qualquer programa, se ele termina ou roda para sempre.
- **Teste unitário / funcional / integração:** testar uma peça; testar peças juntas cumprindo uma função; testar o sistema inteiro conectado.
- **Cobertura de código:** porcentagem do código que foi executada pelos testes.
- **TDD:** escrever o teste antes do código.
- **Redução:** mostrar que, se você resolvesse o problema B, resolveria o A (sabidamente impossível), logo B também é impossível.

## Ligações
- Akitando #15/#16 - Sua Linguagem NÃO É Especial (Turing, lambda calculus): https://akitaonrails.com/2018/10/02/akitando-15-sua-linguagem-nao-e-especial-parte-1/
- Akitando #67 - Criptografia (funções de mão única): https://akitaonrails.com/2019/11/21/akitando-67-entendendo-conceitos-basicos-de-criptografia-parte-1-2/
