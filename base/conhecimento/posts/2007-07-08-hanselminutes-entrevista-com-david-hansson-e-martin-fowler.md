# Hanselminutes: Entrevista com David Hansson e Martin Fowler

- **Fonte:** https://akitaonrails.com/2007/07/08/hanselminutes-entrevista-com-david-hansson-e-martin-fowler/
- **Data:** 08/07/2007 · **Tipo:** entrevista (resumo comentado do podcast Hanselminutes #65, RailsConf 2007)
- **Situação em 2026:** Atemporal no método (designer no HTML real, testes desde o início, convenção em vez de "tela branca"); Datado nas tecnologias (Flash, Silverlight, Apollo, Beryl) e na leitura de mercado.
- **Marcação:** [A] o Akita (ou o entrevistado, resumido por ele) diz · [D] deduzido · [C] complemento seu

## Em uma frase
HTML, CSS e JavaScript bastam para a imensa maioria das aplicações web; o design deve ser feito direto no material final (HTML, dentro da aplicação), protegido por testes, e frameworks com convenções (Rails) produzem mais que "telas em branco".

## Quando a LLM deve consultar este cartão
- O PM quer uma interface "diferente", com tecnologia proprietária ou plugin, em vez de web padrão.
- Definir o processo designer ↔ programador (mockup em Photoshop/Figma vs. HTML real).
- Decidir entre escrever especificação longa ou entregar algo rodando cedo.
- Escolher framework com convenções vs. montar tudo do zero.

## Regras práticas
1. Para aplicações de formulário (a maioria), use HTML/CSS/JS padrão; tecnologias que "substituem" a web (Flash, Silverlight, applets) só trazem enfeite. Reserve tecnologia especial para o caso extremo (ex.: editor visual de planta). [A]
2. Não prototipe web em ferramenta de imagem e depois "recorte": o designer deve trabalhar no HTML/CSS real o quanto antes, com dados reais e não "Lorem Ipsum". [A] Em 2026, Figma é aceitável para explorar, mas valide rápido no navegador. [C]
3. Não deixe o programador codificar telas sem referência de design: ele faz o mais simples, não o melhor. [A]
4. Crie a suíte de testes desde o começo para que outras pessoas (designers) possam mexer no código sem quebrá-lo. [A]
5. A especificação funcional é a aplicação rodando: itere em ciclos de horas ou dias, em vez de manter documentos longos. [A]
6. Prefira ferramentas que tornam o certo fácil e o errado trabalhoso (estrutura de pastas e geradores de teste do Rails). Restrições bem escolhidas aumentam a produtividade. [A]
7. Dê bons nomes: estética de código importa. [A]
8. Pesquisa de "próxima grande coisa" não é desenvolvimento do dia a dia; não segure o projeto esperando promessas. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Futuro das interfaces é HTML5, não plugin | Evolução do HTML com mais eventos | 2007 | Sim, acertou: Flash e Silverlight morreram [C] |
| Photoshop para prototipar web é erro | Mídias diferentes (argila vs. metal) | 2007 | Em parte: Figma reduz o problema, mas o princípio vale |
| Ruby cresceu por mérito, sem corporação | Alpha geeks migrando | 2007 | Histórico; Ruby hoje é nicho estável [C] |
| Microsoft perdeu reputação por agir mal | "Julgamos pelos atos" | 2007 | O próprio Akita revê a Microsoft em 2016 |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| HTML/CSS/JavaScript | Interfaces web | Sempre como padrão | — | Navegador | Atual |
| Flash, Silverlight, Apollo (AIR), applets Java | RIAs (aplicações ricas) | Só widgets/caso extremo (2007) | Aplicações web comuns | Plugins | Obsoletos |
| Rails | Framework web com convenções | Apps web CRUD | — | Linux/macOS | Atual |
| Photoshop + Dreamweaver | Mockup e recorte em tabelas | — | Prototipar web | Windows/macOS | Fluxo obsoleto |
| JRuby | Rails na JVM | Integrar com Java | — | JVM | Ainda existe, nicho [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um app "com visual de aplicativo nativo" para cadastro, ele ficaria com web padrão. [D]
- Se o PM entregar dezenas de telas desenhadas antes de existir código, ele sugeriria fazer poucas páginas em HTML e evoluir dentro da aplicação. [A]
- Se o PM pedir uma especificação completa antes de começar, ele proporia uma versão rodando em poucos dias. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** web padrão, testes cedo, iteração curta, convenção sobre configuração.
- **Concordo em parte:** "designer no código": em equipes com design system e Figma, o handoff funciona; o princípio de validar no meio real continua.
- **Discordo / alternativa:** a visão de "filtro cultural" pela pluralização do Rails soa elitista; em 2026 a escolha de framework deve priorizar time e ecossistema.

## Termos explicados para o PM
- **Integração contínua:** juntar e testar o código de todos várias vezes ao dia.
- **Convenção sobre configuração:** o framework já decide nomes e lugares; você só escreve o que é diferente.
- **Alpha geeks:** programadores formadores de opinião.

## Ligações
- Conversando com Scott Hanselman · https://akitaonrails.com/2008/02/18/conversando-com-scott-hanselman/
- [Off-Topic] Restrições são libertadoras: menos é mais · https://akitaonrails.com/2013/04/01/off-topic-restricoes-sao-libertadoras-menos-e-mais/
