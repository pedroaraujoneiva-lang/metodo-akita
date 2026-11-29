# Tradução: Por que você não deve codificar em Português

- **Fonte:** https://akitaonrails.com/2008/07/31/tradu-o-por-que-voc-n-o-deve-codificar-em-portugu-s/
- **Data:** 31/07/2008 · **Tipo:** tradução (CodeSpanish) + nota do Akita
- **Situação em 2026:** Atemporal · nomes em inglês continuam o padrão; com LLMs, inglês no código também melhora a qualidade das sugestões [C].
- **Marcação:** [A] o Akita diz ou endossa ao traduzir · [D] deduzido · [C] complemento seu

## Em uma frase
Escreva o código em inglês (variáveis, funções, classes, tabelas, comentários curtos); traduza só o que o usuário vê.

## Quando a LLM deve consultar este cartão
- Nomear variáveis, funções, tabelas e colunas num projeto brasileiro.
- O PM pede tudo em português no código.
- Definir idioma de comentários, commits e mensagens ao usuário.

## Regras práticas
1. Use inglês em nomes de variáveis, funções, classes, arquivos, tabelas e colunas. [A]
2. Não precisa de inglês perfeito; `showTemplate` em vez de `mostrarTemplate` basta. Use dicionário. [A]
3. Misturar idiomas causa duplicação (criar `obterVariavel` quando já existe `getVariable`) e confusão. [A]
4. Textos para o usuário final (telas, mensagens, manual) devem estar no idioma dele, de preferência com tradutor profissional. [A]
5. Exceção: se o usuário final acessa o banco diretamente para relatórios/exportações, nomes em inglês podem atrapalhar. [A]
6. Evite acrônimos obscuros nos nomes (o contraexemplo é o ABAP da SAP, cheio de siglas em alemão). [A]
7. Aprender e usar inglês diariamente é obrigação do profissional, não opção. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Inglês no código é pragmatismo, não nacionalismo | Manutenção, terceirização, venda da empresa | 2008 | Sim |
| Documentação em japonês atrapalhou a evolução do Ruby | Barreira de idioma | 2008 | Histórico |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ABAP (SAP) | Linguagem do SAP | Mexer em SAP | — | SAP | Atual em SAP |
| WordReference | Dicionário | Escolher nomes | — | Web | Atual |
| PHP `mysql_query` (exemplo) | Acesso a MySQL | Nunca | Sempre: removido no PHP 7 e o exemplo é vulnerável a SQL injection [C] | — | Obsoleto |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "deixa tudo em português", ele manteria o código em inglês e as telas em português, explicando o motivo. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** regra padrão.
- **Concordo em parte:** termos de domínio brasileiros sem tradução boa (CNPJ, NF-e, ICMS, PIX) podem ficar em português no código; traduzir à força confunde mais. [C]

## Correções
| No original | Correto |
|---|---|
| O exemplo PHP monta SQL concatenando `$_GET["id"]` | Isso é falha de SQL injection; use consultas parametrizadas [C] |

## Termos explicados para o PM
- **Variável/função/classe:** nomes que o programador dá às peças do código.
- **SQL injection:** ataque em que alguém digita comandos de banco num campo de formulário.

## Ligações
- A Língua Portuguesa-Brasileira Pode Nos Confundir: Standard vs Pattern — https://akitaonrails.com/2013/05/10/a-lingua-portuguesa-brasileira-e-pessima-standard-vs-pattern/
