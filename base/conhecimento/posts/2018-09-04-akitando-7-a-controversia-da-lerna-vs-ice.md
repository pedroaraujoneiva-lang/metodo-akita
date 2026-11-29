# [Akitando] #7 - A Controvérsia da Lerna vs ICE

- **Fonte:** https://akitaonrails.com/2018/09/04/akitando-7-a-controversia-da-lerna-vs-ice/ · vídeo https://www.youtube.com/watch?v=WObC_2e0kZk
- **Data:** 04/09/2018 · **Tipo:** transcrição Akitando #7
- **Situação em 2026:** Atemporal · os conceitos de copyright, licenças permissivas × copyleft, mudança de licença e não discriminação no open source continuam válidos (o episódio Lerna é só o gancho).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Código publicado continua sob copyright do autor; sem licença ninguém pode usá-lo; licenças permissivas (MIT, BSD) deixam até fechar o código, copyleft (GPL, AGPL) obriga a abrir modificações; mudar a licença de um projeto exige autorização de 100% dos contribuidores e nunca é retroativo; e open source não deve discriminar pessoas ou grupos.

## Quando a LLM deve consultar este cartão
- **Escolher uma licença** para o código do PM ou avaliar a licença de uma dependência.
- Usar biblioteca GPL/AGPL num produto comercial ou SaaS.
- Projeto sem licença encontrado no GitHub.

## Regras práticas
1. Não use código sem licença: legalmente você não tem permissão; é risco desnecessário. [A]
2. Ao publicar, inclua licença; para liberdade máxima de uso (inclusive comercial e fechado), MIT/BSD. [A]
3. Cuidado com GPL e AGPL em produto proprietário: obrigam a liberar o código modificado ao distribuir; AGPL vale até para uso via rede (SaaS). [A]
4. GPLv2 em SaaS não obriga a abrir o código (não há distribuição); GPLv3 fecha a "tivoização". [A]
5. Mudar a licença de um projeto exige autorização de todos os contribuidores (100%, não maioria) e não retroage: quem recebeu a licença antiga continua com ela. [A]
6. Definição Open Source (OSI), cláusula 5: não discriminar pessoas ou grupos. [A]
7. Separe ativismo político do trabalho colaborativo em projetos abertos. [A]
8. Use recursos como choosealicense.com para escolher. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Open source é exemplo de livre mercado para software commodity | Troca voluntária com retorno | 2018 | Opinião |
| Compartilha a filosofia da FSF, mas a da OSI é mais prática | Empresas | 2018 | Opinião |
| Códigos de conduta não deveriam ligar a vida pessoal à colaboração | Liberdade individual | 2018 | Opinião controversa; a LLM não deve impor [C] |
| FreeBSD e Apple migraram para Clang/LLVM por causa do GCC em GPLv3 | Licença | 2018 | Sim, em grande parte [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| MIT, BSD | Licenças permissivas | Máxima adoção | — | — | Atuais |
| GPLv2/v3, AGPL | Copyleft | Garantir que derivados fiquem abertos | Dependência em produto fechado sem análise | — | Atuais |
| Unlicense | Domínio público | — | — | — | Atual |
| Lerna | Monorepos JS | — | — | Node | Mantida pela Nx desde 2022 [C] |
| GCC × Clang/LLVM | Compiladores | — | — | — | Ambos ativos |

## Como o Akita decidiria (heurísticas)
- PM quer usar biblioteca AGPL num SaaS fechado: alertar e procurar alternativa ou avaliar juridicamente. [A/D]
- Código do PM para ser usado livremente por outros: MIT. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** fundamentos de licenciamento (não é aconselhamento jurídico; casos sérios pedem advogado [C]).
- **Concordo em parte:** "GPL não pode ser distribuída comercialmente" é impreciso: a GPL permite vender, desde que entregue o código. [C]
- **Discordo / alternativa:** a parte de valores (códigos de conduta, ativismo) é posição pessoal; a LLM deve informar, não tomar partido. Desde 2018 surgiram licenças "source available" (SSPL, BSL) que mudaram o debate. [C]

## Correções
| No original | Correto |
|---|---|
| "Ernst & Yount" | Ernst & Young [C] |
| "Free Software Foundation (FS)" | (FSF) [C] |
| "Evely Beatrice Hall" | Evelyn Beatrice Hall [C] |
| "GPL ... não pode distribuí-lo comercialmente sem soltar esse código" | Pode distribuir comercialmente, desde que forneça o código-fonte [C] |

## Termos explicados para o PM
- **Copyright:** direito do autor sobre a obra, automático ao criá-la.
- **Licença permissiva:** deixa usar, modificar e até fechar o código.
- **Copyleft:** obriga quem distribui versões modificadas a manter o código aberto.
- **Fork:** cópia de um projeto que segue caminho próprio.
- **Tivoização:** liberar o código mas travar o hardware para não rodar versões modificadas.

## Ligações
- "[Akitando] #42 - Entendendo Apple, GPL e Compiladores" (2019, mesmo lote).
