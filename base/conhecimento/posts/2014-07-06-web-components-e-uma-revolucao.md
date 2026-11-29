# Web Components é uma Revolução?

- **Fonte:** https://akitaonrails.com/2014/07/06/web-components-e-uma-revolucao/
- **Data:** 06/07/2014 · **Tipo:** ensaio (análise técnica e histórica)
- **Situação em 2026:** Datado · Custom Elements, Shadow DOM e `<template>` viraram padrão em todos os navegadores, mas HTML Imports foi abandonado e o Polymer foi descontinuado (sucessor: Lit); o ceticismo do Akita ("evolutivo, não disruptivo; precisa de killer app") se mostrou acertado: React dominou.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Web Components (Custom Elements, Shadow DOM, Templates e HTML Imports) são uma melhoria real mas evolutiva, que oficializa gambiarras antigas (plugins jQuery, iframes, templates em `<script>`); sem um "killer app" não ganham tração, e a história mostra que componentização da web já foi tentada várias vezes.

## Quando a LLM deve consultar este cartão
- Avaliar tecnologia nova "revolucionária" para o projeto.
- Escolher como componentizar front-end (Web Components × framework).
- Explicar ao PM a história do front-end (MVC, MVP, MVVM).

## Regras práticas
1. Diante de tecnologia nova, pergunte "o que eu ganho com isso?"; sem problema claro, é solução procurando problema. [A]
2. Separe "melhor" de "disruptivo": se o usuário final não vê diferença, a adoção depende só da motivação dos desenvolvedores, que é fraca. [A]
3. Ecossistemas pegam com um killer app (Ruby → Rails; Go → Docker; Node → V8/Chrome). [A]
4. Antes de adotar, compare com o que já existe e é maduro (ex.: carrosséis jQuery maduros × componente novo fraco). [A]
5. Muitos arquivos pequenos custam requisições de rede (no HTTP/1.1); concatene e minifique. [A] (HTTP/2/3 reduziu isso [C])
6. Organize CSS com uma metodologia (ele prefere BEM) e use pré-processador (Sass). [A]
7. Conheça a história: GWT, HTML Components da Microsoft (1998), RAD/CASE dos anos 90; ideias voltam com nova roupagem. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Web Components são evolutivos, não revolucionários | Usuário final não vê diferença | 2014 | Sim, se confirmou [C] |
| HTML Imports preocupa (explosão de requisições) | HTTP/1.1 | 2014 | HTML Imports foi abandonado; ES Modules venceram [C] |
| Templates HTML deram "2 passos para trás" em relação a Mustache/Handlebars | Sem interpolação/lógica | 2014 | Em parte; frameworks resolveram com JSX/lit-html [C] |
| Escolha outro framework CSS em vez de Bootstrap (classes "macarrônicas") | Exemplo das tabs | 2014 | Opinião; Bootstrap segue popular, Tailwind também usa muitas classes [C] |
| Sass (de Hampton Catlin, rubista) inaugurou o pré-processamento de CSS | História | 2014 | Sim |
| O navegador é o novo sistema operacional | Estratégia do Google | 2014 | Sim [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Custom Elements, Shadow DOM, `<template>` | Componentes nativos | Design systems compartilhados entre frameworks [C] | App comum já feito em React/Vue [D] | Todos os navegadores modernos | Padrão [C] |
| HTML Imports | Empacotar componentes | — | Sempre | — | Removido [C] |
| Polymer/Paper, X-Tag, Vulcanize, Emcee | Libs/polyfills de WC | — | Sempre | — | Obsoletos; use Lit [C] |
| Mustache, Handlebars, HTMLBars | Templates no cliente | — | Novos projetos | Navegador | Legado [C] |
| Angular.js, Ember, Knockout, GWT | MVVM/SPA | — | Novos projetos (exceto Ember em nicho) | Navegador | AngularJS e GWT mortos [C] |
| Sass, LESS, Compass, Bourbon, Foundation | CSS | Sass ainda útil | — | — | Sass ativo; outros em declínio [C] |
| Sprockets (Asset Pipeline) | Concatenar/minificar | — | — | Rails | Substituído por Propshaft [C] |
| BEM, SMACSS, OOCSS | Organizar CSS | Projetos grandes | — | — | Ainda usados [C] |

## Como o Akita decidiria (heurísticas)
- PM quer adotar algo porque "o Google está por trás": peça o ganho concreto e compare com o maduro. [A]
- Tecnologia sem ecossistema maduro: espere ou use só em parte isolada. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a análise de "evolutivo vs. disruptivo" e a exigência de killer app; acertou o destino de HTML Imports e Polymer.
- **Concordo em parte:** Web Components hoje têm nicho real (design systems, widgets embutíveis, apps sem framework).
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "nav e nav-tags" | nav-tabs [C] |
| "Firefox a partir da versão 31 (hoje no 30)" | Firefox liberou Shadow DOM por padrão só na versão 63 (2018) [C] |
| `<string>disruptiva</string>` | erro de marcação (`<strong>`) [C] |
| "connect-assets" com link para half-pipe | links trocados no original [C] |

## Termos explicados para o PM
- **DOM:** a árvore de elementos da página que o navegador monta a partir do HTML.
- **Shadow DOM:** pedaço da página isolado, cujo estilo não vaza para fora nem de fora para dentro.
- **Polyfill:** código que imita um recurso novo em navegadores antigos.
- **Killer app:** aplicação tão boa que faz as pessoas adotarem a plataforma por causa dela.

## Ligações
- "[Akitando] #39 - A História do Front-End para Iniciantes" (2019, mesmo lote); "Asset Pipeline para Iniciantes" (2012).
