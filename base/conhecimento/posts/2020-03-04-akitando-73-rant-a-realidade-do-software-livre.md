# [Akitando] #73 - RANT: A Realidade do "Software Livre"

- **Fonte:** https://akitaonrails.com/2020/03/04/akitando-73-rant-a-realidade-do-software-livre/ · vídeo https://www.youtube.com/watch?v=FVy1fZhNSDA
- **Data:** 04/03/2020 · **Tipo:** transcrição Akitando #73
- **Situação em 2026:** Atual · a análise de licenças (GPL, AGPL, MIT/BSD), "brecha do SaaS", lock-in de nuvem e motivos corporativos para abrir código continua válida e foi reforçada pelas trocas de licença de 2023-2024 (HashiCorp, Redis) e pelos forks resultantes (OpenTofu, Valkey).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Software livre (movimento social, quatro liberdades) e open source (metodologia pragmática) são coisas diferentes; as big techs abrem o que é commodity ou atrai talentos, fecham o núcleo e prendem você com SaaS e nuvem; seja pragmático, mas entenda licenças e lock-in.

## Quando a LLM deve consultar este cartão
- Escolher licença para publicar código.
- Revisar dependências do projeto (risco de AGPL em produto SaaS).
- Decidir entre serviço gerenciado proprietário da nuvem e software aberto portável.
- Discutir se vale abrir o código de um produto ou contribuir em open source.

## Regras práticas
1. Nunca use código sem licença ou copyright explícito. [A]
2. Em produto web/SaaS, audite as dependências: AGPL obriga abrir o código mesmo sem distribuir binário (grandes empresas a banem). GPL não alcança SaaS (a "brecha do SaaS"). [A]
3. Na dúvida, licencie com MIT ou BSD (permissivas); GPL/AGPL (restritivas) promovem software livre ao obrigar derivados a serem abertos. [A]
4. Serviços proprietários de nuvem (Lambda, App Engine, APIs exclusivas) criam lock-in: avalie o custo de sair antes de adotar. Versões "compatíveis" gerenciadas (ex.: Cassandra/Redis/Mongo da AWS) podem não ser o software original. [A]
5. Abrir o código não atrai colaboradores automaticamente; teste e não espere nada em troca. [A]
6. Contribua para coçar a própria coceira e como treino: código aberto mostra como bons projetos são escritos e serve de portfólio; ninguém lhe deve nada por contribuir. [A]
7. Não confie que copiar seu código basta a um concorrente: o valor está em marca, operação e execução. [A]
8. Copyright é automático; para casos jurídicos, consulte advogado de propriedade intelectual (ele não dá conselho legal). [A]
9. Licença dupla (aberta + comercial) é estratégia possível depois de dominar a cultura open source (ex.: MySQL). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Não sou defensor do software livre; sou pragmático" | Usa open source por interesse técnico | 2020 | Coerente com 2015-2016 |
| A AWS de hoje é a Microsoft dos anos 90 | Forks fechados, compatibilidade "frankenstein", lock-in | 2020 | Opinião forte; debates de licença em 2023-2024 dão razão parcial [C] |
| Empresas abrem Go, React, V8, VS Code para recrutar e por marketing, com licenças permissivas | Núcleo do negócio fica fechado | 2020 | Sim |
| JavaScript de produtos web não cumpre as quatro liberdades | Código minificado, servidor fechado | 2020 | Sim (argumento da FSF) |
| Programadores trocaram liberdade por conveniência | SaaS, assinaturas | 2020 | Observação válida |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| GPL / AGPL | Licenças restritivas (copyleft) | Garantir que derivados fiquem abertos | AGPL dentro de SaaS fechado | — | Atuais |
| MIT / BSD | Licenças permissivas | Padrão na dúvida | — | — | Atuais |
| choosealicense.com | Escolher licença | Ao criar repositório | — | Web | Atual |
| AWS (RDS, ElastiCache, Keyspaces, DocumentDB), Google Cloud, Azure | Serviços gerenciados | Velocidade | Quando portabilidade importa | Nuvem | Atuais |
| Redis, Cassandra, MongoDB, MySQL | Bancos citados | — | — | — | Redis mudou de licença (2024) e Valkey surgiu [C] |
| Linux, Go, React, V8, VS Code, Windows Terminal | Exemplos de open source corporativo | — | — | — | Atuais |

## Como o Akita decidiria (heurísticas)
- Antes de publicar código, escolher licença (MIT/BSD na dúvida). [A]
- Antes de adotar serviço exclusivo de nuvem, pesar o lock-in; preferir padrões abertos quando sair for plausível. [D]
- Se a equipe quer abrir o código esperando ajuda grátis: alinhar expectativas. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** licenças, AGPL em SaaS, lock-in, motivos corporativos.
- **Concordo em parte:** demonizar a AWS: serviços gerenciados economizam muito trabalho (ele mesmo recomenda PaaS/SaaS no #48); o ponto é decidir conscientemente.
- **Coerência:** complementa "Software Livre: Exercício de CAPITALISMO" (2016): mesma visão de mercado, agora com foco em como empresas usam o modelo.

## Termos explicados para o PM
- **Copyleft:** licença que obriga quem modifica a manter o código aberto.
- **Brecha do SaaS:** como o software roda no servidor e não é "distribuído", a GPL não obriga abrir o código.
- **Lock-in:** dependência que torna caro trocar de fornecedor.

## Ligações
- [Off-Topic] Software Livre: Exercício de CAPITALISMO · https://akitaonrails.com/2016/04/22/off-topic-software-livre-exercicio-de-capitalismo/
- [Akitando] #48 - Entendendo "Devops" (Parte 2) · https://akitaonrails.com/2019/04/17/akitando-48-entendendo-devops-para-iniciantes-em-programacao-parte-2-serie-comecando-aos-40/
