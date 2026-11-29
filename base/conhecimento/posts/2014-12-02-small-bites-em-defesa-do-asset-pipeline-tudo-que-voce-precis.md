# [Small-Bites] Em defesa do Asset Pipeline: tudo que você precisa

- **Fonte:** https://akitaonrails.com/2014/12/02/small-bites-em-defesa-do-asset-pipeline-tudo-que-voce-precisa/
- **Data:** 02/12/2014 · **Tipo:** tutorial / opinião
- **Situação em 2026:** Obsoleto · ModuleJS e Rails Assets morreram; ES Modules nativos + importmap (Rails 7+) resolvem exatamente o problema de modularizar JS sem build pesado, o que de certo modo confirma a tese do Akita de "não complicar com ferramentas JS".
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Diante do caos de ferramentas JS (AMD, CommonJS, Grunt, Gulp, Bower), não substitua o Asset Pipeline: modularize o JavaScript com uma biblioteca simples de módulos (ModuleJS) e gerencie dependências só pelo Bundler (Rails Assets).

## Quando a LLM deve consultar este cartão
- Decidir entre ferramenta de build JS e a solução padrão do Rails.
- Organizar JavaScript em módulos dentro de um app Rails.

## Regras práticas
1. Prefira a solução mais simples que funciona e na qual se pode confiar; não troque a ferramenta padrão do framework por modismo (FUD). [A]
2. Quebre o JS em módulos com dependências declaradas, em vez de objetos globais num único arquivo. [A] (hoje: ES Modules com `import`/`export` + importmap [C])
3. Evite "vendorizar" bibliotecas JS (copiar arquivos para o projeto); use gerenciador de pacotes. [A]
4. Um único sistema de dependências é melhor que dois. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Gerenciamento de assets está "resolvido" no Rails desde 2009 | Sprockets | 2014 | Rails 7/8 trocou por Propshaft+importmap, mantendo o espírito [C] |
| Não use RequireJS nem desligue o Sprockets | Complexidade | 2014 | Datado; mas "não use build JS sem precisar" ecoa no Rails 7+ [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ModuleJS, Rails Assets, Bower, RequireJS | Módulos/pacotes JS | — | Sempre | — | Obsoletos [C] |
| Grunt, Gulp, Broccoli | Build JS | — | Projetos novos | Node | Substituídos por Vite/esbuild/Bun [C] |
| ES Modules + importmap | Módulos nativos | Rails 7+ sem build | Apps com JSX/TS pesados [C] | Navegador | Atual [C] |

## Receitas e comandos
```bash
bin/importmap pin lodash            # Rails 7+ [C]
```
```js
// app/javascript/bar.js  [C]
import { hello, world } from "foo"
export const helloWorld = () => `${hello()} ${world()}`
```

## Como o Akita decidiria (heurísticas)
- PM pede "vamos usar o build tool X do momento": comece pelo padrão do framework; só adote se resolver problema real. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** simplicidade e um único gerenciador de dependências.
- **Concordo em parte:** a solução específica morreu; apostar em ferramenta de terceiros pequena tem esse risco.
- **Discordo / alternativa:** —

## Termos explicados para o PM
- **Módulo:** arquivo de código que declara o que usa e o que oferece.
- **FUD:** medo, incerteza e dúvida usados para empurrar uma mudança.
- **Vendorizar:** copiar uma biblioteca para dentro do projeto.

## Ligações
- "Rails Assets" (2013), "Asset Pipeline para Iniciantes" (2012), mesmo lote.
