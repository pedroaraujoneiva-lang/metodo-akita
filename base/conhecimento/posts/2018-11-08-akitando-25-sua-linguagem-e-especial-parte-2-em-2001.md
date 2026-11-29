# [Akitando] #25 - Sua Linguagem É Especial? Parte 2 em 2001

- **Fonte:** https://akitaonrails.com/2018/11/08/akitando-25-sua-linguagem-e-especial-parte-2-em-2001/
- **Data:** 08/11/2018 · **Tipo:** transcrição Akitando #25
- **Situação em 2026:** Atemporal · a lição (combinar peças como Lego e testar por conta própria leva às mesmas ideias que depois viram moda) vale; a tecnologia (XML/XSLT, MSXML, VBScript) é histórica.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Em 2001 ele separou dados de HTML com XML+XSLT, gerou sites estáticos, guardou árvores inteiras como documento num campo do banco e editou no navegador via XMLHTTP — Ajax e "NoSQL" antes dos nomes — mostrando que pensar nas peças, não na propaganda, leva às mesmas conclusões.

## Quando a LLM deve consultar este cartão
- Guardar dados em forma de árvore (chaveamento de torneio, organograma, comentários aninhados, categorias).
- Decidir entre tabelas relacionais e um campo de documento (JSON) no banco.
- Gerar site a partir de dados e templates.
- Discutir "ideia nova" que na verdade é antiga.

## Regras práticas
1. Separe dados da apresentação (dados estruturados + template), em vez de misturar HTML, dados e código. [A]
2. Árvore em SQL é difícil com o modelo pai-filho simples se você precisa da árvore toda numa consulta; alternativas: nested set, ou guardar a árvore como documento num campo (hoje JSONB). [A]
3. Se a estrutura varia muito entre casos (cada campeonato com chave diferente), um campo de documento sem esquema fixo pode ser mais simples que muitas tabelas. [A]
4. Testes automatizados são para você mesmo no futuro: sem eles, nem o autor entende o código 17 anos depois. [A]
5. Não siga só o que os outros dizem que "só dá para fazer em X"; teste. A maioria das tentativas falha, e tudo bem. [A]
6. Reconheça o over engineering: ele sabia que era excessivo e fez por diversão; num produto, pese custo-benefício. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Pai-filho é "design terrível" para árvores | Não traz tudo num select | 2001/2018 | Em parte: `WITH RECURSIVE` (SQL:1999, Postgres desde 2009) resolve bem [C] |
| Nested set é "o jeito correto" | Leitura da árvore toda | 2018 | Uma opção; ruim para árvores que mudam muito; há também closure table e `ltree` no Postgres [C] |
| XML em BLOB = NoSQL rudimentar = JSONB hoje | Documento sem esquema numa tabela | Atemporal | Sim |
| Se está seguindo os outros, já está atrasado | Pensar nas peças | Atemporal | Sim, como postura |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| XML / XSLT / XPath | Dados e transformação em HTML | Integrações legadas | Novos projetos web (prefira JSON + templates) [C] | Qualquer | Nicho/legado |
| Postgres JSONB | Documento num campo relacional | Estruturas variáveis | Dados que você precisa relacionar e validar muito [C] | Postgres | Atual |
| Nested set | Árvore em SQL | Árvores lidas muito, alteradas pouco | Árvores que mudam muito | SQL | Atual |
| XMLHTTP / XMLHttpRequest | Requisições do navegador sem recarregar | — | — | Navegador | Hoje usa-se `fetch` [C] |
| Jekyll | Gerador de site estático | Sites de conteúdo | — | Ruby | Atual (também Hugo) |
| JUnit | Testes em Java | — | — | Java | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir uma funcionalidade com estrutura em árvore e formato variável, ele consideraria guardar a árvore como documento (JSONB) e ler numa consulta só. [A/D]
- Se alguém disser "isso é novidade", ele procuraria o precedente histórico. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** separar dados e apresentação; testar ideias; documento em campo quando faz sentido.
- **Alternativa:** para árvores comuns, comece com pai-filho + consulta recursiva (simples e flexível); passe para JSONB se a árvore é sempre lida e salva inteira. [C]
- **Concordo em parte:** "fiz Ajax antes do nome" — ele mesmo reconhece que a Microsoft já fazia no Outlook Web Access. [A]

## Correções
| No original | Correto |
|---|---|
| "XSL é o Extensible Style Language" | Extensible **Stylesheet** Language |
| XMLHTTP "nasceu em 1997 ou 98 com o Internet Explorer 4" | Chegou com o **Internet Explorer 5** (1999), criado pela equipe do Outlook Web Access |
| "Outlook Web App em 2000" | Na época chamava-se Outlook Web **Access** |
| "Apache Coccoon" | Apache Cocoon |

## Termos explicados para o PM
- **XML / JSON:** formatos de texto para guardar dados estruturados; JSON é o padrão atual.
- **XSLT:** linguagem para transformar um XML em outro (ex.: em HTML).
- **Ajax:** a página buscar dados no servidor sem recarregar inteira.
- **NoSQL / schemaless:** guardar dados sem uma estrutura fixa de colunas.
- **DOM:** a árvore de elementos de uma página que o JavaScript manipula.

## Ligações
- Akitando #24 - Parte 1: https://akitaonrails.com/2018/11/06/akitando-24-sua-linguagem-e-especial-parte-1-em-2001/
- Akitando #49 - Devo usar NOSQL? (2019): https://akitaonrails.com/2019/04/24/akitando-49-devo-usar-nosql-endgame-para-iniciantes-em-programacao-serie-comecando-aos-40/
