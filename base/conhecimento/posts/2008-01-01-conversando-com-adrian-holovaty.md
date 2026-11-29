# Conversando com Adrian Holovaty

- **Fonte:** https://akitaonrails.com/2008/01/01/conversando-com-adrian-holovaty/
- **Data:** 01/01/2008 · **Tipo:** entrevista (Akita entrevista o criador do Django)
- **Situação em 2026:** Histórico · retrato do Django pré-1.0; as lições de como um framework nasce (extraído de apps reais) e de abstrações de alto nível continuam válidas.
- **Marcação:** [A] o Akita diz · [H] Holovaty diz (resumido) · [D] deduzido · [C] complemento seu

## Em uma frase
Bons frameworks nascem extraídos de aplicações reais, e a produtividade vem de abstrações de alto nível sobre tarefas comuns da web (admin automático, feeds); tecnologia é integração, não guerra de torcida.

## Quando a LLM deve consultar este cartão
- Escolher entre Django (Python) e Rails (Ruby) ou similares para um app web.
- Decidir se vale criar um framework/biblioteca própria.
- O PM precisa de um painel administrativo (CRUD) rápido sobre o banco.
- Discutir versionamento e "esperar a 1.0".

## Regras práticas
1. Não comece criando um framework: construa uma aplicação, depois outra, e extraia o código comum em biblioteca. [H] (mesma origem do Rails, extraído do Basecamp [C])
2. Para administrar dados sem escrever telas, use o admin automático do framework (Django Admin; no Rails, gems equivalentes). [H uso · C Rails]
3. Julgue programadores pelo que eles entregam, não pela ferramenta que usam; evite guerras de linguagem. [H, endossado pelo Akita [A]]
4. Dê autonomia técnica a equipes pequenas: decisões rápidas e mais comprometimento. [H, endossado [A]]
5. Não espere número de versão "1.0" para usar um projeto open source estável e em uso amplo. [H e A]
6. Strings Unicode por padrão (Python 3) obrigam a tratar codificação: bom. [H]
7. Editor de texto bom (vim, emacs) basta para Rails/Django; IDE pesada não é necessária. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Tecnologia é integração, não divórcio | Bons programadores reconhecem boa tecnologia alheia | 2008, rivalidade Rails × Django | Sim |
| Comunidade Rails tende a Mac, Linux é tão bom quanto | Preferência pessoal | 2008 | Ele migra para Linux em 2016-2017 |
| "Culto do ponto-zero" não faz sentido | Projeto open source evolui sempre | 2008 | Em parte: em 2026 usa-se SemVer, e a versão maior sinaliza quebra de compatibilidade [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Django | Framework web Python com admin pronto | Apps de conteúdo, painéis, times Python | — | Linux/macOS/Windows | Atual (5.x) [C] |
| Python | Linguagem limpa, bom sistema de import | Web, dados, scripts | — | Qualquer | Atual |
| Zope/Plone | CMS/app server Python | — | Projetos novos | Servidor | Legado [C] |
| Databrowse | Navegar dados do banco via web | Exploração interna | Site público | — | Removido do Django (1.4) [C] |
| Seaside (Smalltalk) | Apps com muito estado | Nicho | — | — | Nicho histórico |
| Perl CGI, PHP | Web inicial | — | — | — | PHP vivo; CGI obsoleto |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "Rails ou Django?", ele trataria como questão de time e gosto, não de superioridade; ambos são bons. [D]
- Se o PM quiser "criar nosso próprio framework", ele mandaria fazer as aplicações primeiro e extrair depois. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** extrair frameworks de uso real; abstrações de alto nível; sem guerras de torcida.
- **Concordo em parte:** desprezo por número de versão: para quem depende da biblioteca, SemVer comunica riscos de atualização.

## Termos explicados para o PM
- **Mashup:** site que combina dados de fontes diferentes (ex.: crimes + Google Maps).
- **Admin (CRUD automático):** painel gerado pelo framework para ver e editar registros do banco sem programar telas.

## Ligações
- Hanselminutes: Entrevista com David Hansson e Martin Fowler · https://akitaonrails.com/2007/07/08/hanselminutes-entrevista-com-david-hansson-e-martin-fowler/
