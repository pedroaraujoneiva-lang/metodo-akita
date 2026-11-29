# Rails Venceu: O Elefante na Sala

- **Fonte:** https://akitaonrails.com/2016/05/23/rails-venceu-o-elefante-na-sala/
- **Data:** 23/05/2016 · **Tipo:** ensaio
- **Situação em 2026:** Atual · a análise se confirmou dez anos depois: Rails segue a escolha de melhor custo-benefício para a maioria dos apps web (Rails 8, Shopify, GitHub), Ruby continua atrelado ao Rails, e "reescrever do zero" continua raramente valendo a pena.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Rails foi feito sob medida para apps estilo Basecamp, que são ~80% das aplicações web; tem defeitos reais (Active Record, monopólio sobre Ruby), mas ainda dá o melhor custo-benefício para projetos pequenos e médios, e as ferramentas mais confiáveis são as feitas por quem depende delas para o próprio negócio.

## Quando a LLM deve consultar este cartão
- **Escolher stack/linguagem** para um app web novo.
- PM pensa em reescrever um sistema "na linguagem da moda".
- Avaliar risco de uma tecnologia pelo patrocinador (Google, Facebook, comunidade).

## Regras práticas
1. Para a maioria dos apps web (CRUD, colaboração, painéis, estilo Basecamp), Rails dá o melhor custo-benefício; não precisa de linguagem com primitivas sofisticadas de concorrência. [A]
2. Use a ferramenta para o que ela foi feita: WordPress para blog, Magento para e-commerce pronto; não force uma ferramenta além do seu propósito. [A]
3. Prefira ferramentas feitas por quem depende delas para o próprio negócio (Rails ↔ Basecamp) a ferramentas que o patrocinador pode abandonar (Google largou GWT e quebrou Angular 1 → 2). [A]
4. "Tecnicamente superior" não basta: tecnologia sem empresas usando não tem futuro. [A]
5. Evite correr atrás de cada ferramenta da moda (Grunt → Gulp → Webpack): custo de migração sem valor. [A]
6. Grandes reescritas do zero raramente compensam; melhore aos poucos: testes, refatoração, remover duplicação, atualizar gems, componentizar (Rails Engines, APIs, camadas como Trailblazer). [A]
7. APIs de altíssima escala podem ir para Go, Elixir ou Scala se a empresa pode pagar o custo; os outros 90% ficam bem com Rails. [A]
8. Simplicidade para iniciantes importa: muitas escolhas arquiteturais de início atrapalham. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Ruby tem pouco futuro sem Rails | Monopólio de fato | 2016 | Sim [C] |
| Active Record machuca talvez 10% dos casos e não podia ser melhor em 2004 | Contexto histórico | 2016 | Sim; segue padrão no Rails 8 [C] |
| Rails e .NET são as duas únicas comunidades "coesas" | Um dono claro | 2016 | Opinião |
| Nunca confie em comitês | Política de grandes empresas | 2016 | Opinião |
| Se reescrevesse, usaria Rails + Trailblazer ou Hanami | Abstrações melhores | 2016 | Trailblazer e Hanami seguem nicho [C] |
| As 3 leis: análise posterior é fácil; solução real é imperfeita; prefira ferramentas de quem as usa | — | 2016 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby on Rails | Web | 80–90% dos apps web pequenos/médios | Casos extremos de concorrência | Linux/macOS | Ativo (Rails 8) [C] |
| Hanami, ROM.rb, Trailblazer, Sequel, DataMapper | Alternativas/abstrações | Times avançados | Iniciantes | Ruby | Hanami/ROM/Sequel ativos, nicho [C] |
| WordPress, Magento, Drupal, Joomla | CMS/e-commerce prontos | Para o que foram feitos | Customização extrema | PHP | WordPress dominante [C] |
| Go, Elixir, Scala | APIs de alta escala | Empresas com recursos | — | — | Go e Elixir ativos [C] |
| Angular, React, Polymer, Grunt, Gulp, Webpack | Front-end | — | Seguir moda sem motivo | — | Polymer/Grunt/Gulp em desuso; Vite domina build [C] |

## Como o Akita decidiria (heurísticas)
- App web típico de negócio: Rails. [A]
- PM quer reescrever: refatorar por partes medindo antes. [A]
- Dependência de tecnologia de big tech sem uso interno pela própria big tech: risco de abandono. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** análise de mercado e custo-benefício; lei 3 é ótima heurística.
- **Concordo em parte:** "Ruby não tem futuro sem Rails" é verdade, mas Ruby também vive em ferramentas (Homebrew, Fastlane, scripts).
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| Lista de "Idade do Bronze" põe Haskell e Scala como novas em 2011–2016 | Ambas são anteriores (1990 e 2004); ficaram mais usáveis no período [C] |

## Termos explicados para o PM
- **Monolito:** sistema único com tudo junto.
- **NIH (Not Invented Here):** mania de refazer em vez de usar o que já existe.
- **Active Record:** padrão em que o objeto conhece e salva a própria linha do banco.

## Ligações
- "Phoenix '15 Minute Blog'" (2015), "Sua aplicação Rails está pronta para Produção?" (2016), "Web Components é uma Revolução?" (2014), "Conversando com Peter Cooper" (WordPress), mesmo lote.
