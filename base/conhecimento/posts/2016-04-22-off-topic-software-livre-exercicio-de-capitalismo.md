# [Off-Topic] Software Livre: Exercício de CAPITALISMO

- **Fonte:** https://akitaonrails.com/2016/04/22/off-topic-software-livre-exercicio-de-capitalismo/
- **Data:** 22/04/2016 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal (como visão do Akita) · a tese sobre licenças, fork e seleção natural de projetos é a base de como ele avalia open source; a camada política é opinião, não critério técnico.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Open source é um mercado livre de trocas voluntárias: todo código tem dono e licença, quem discorda faz fork, projetos ruins morrem, e o programador "paga" com tempo para ganhar reputação; impor causas políticas sobre o projeto destrói esse mercado.

## Quando a LLM deve consultar este cartão
- Escolher biblioteca open source e avaliar sua saúde.
- Publicar código: escolher licença.
- Lidar com risco de dependência que pode sumir (left-pad).
- Discutir fork de projeto ou contribuição.

## Regras práticas
1. Nunca use código sem licença explícita: sem licença, o autor mantém todos os direitos e pode exigir que você pare. Ao publicar, escolha uma licença. [A, citando Jeff Atwood]
2. Dependências podem sumir (caso left-pad, npm 2016): o dono tem o direito de retirar. Trave versões, use lockfile e, para itens críticos, tenha cópia/espelho. [A caso · C mitigação]
3. Avalie bibliotecas pelo mérito e pela vitalidade: projetos morrem e a liderança muda (Apache → NGINX, MySQL → PostgreSQL, Perl → Python/Go). Ninguém tem trono garantido. [A]
4. Fork é o mecanismo legítimo de discordância, mas é caro: só prospera com motivação real (io.js, LibreOffice, MariaDB, X.Org). [A]
5. Abrir o código tarde não salva produto em declínio (Symbian). [A]
6. Se ninguém adere à sua ideia, revise a ideia ou a apresentação antes de culpar a plateia. [A]
7. Julgue o argumento, não o autor (ad hominem). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Open source é a maior experiência capitalista do software | Propriedade (copyright + licença), troca voluntária, sem regulador | 2016 | Visão dele, consistente até hoje; há outras leituras (bens comuns) [C] |
| O programador paga (tempo) para participar | Recebe reputação, aprendizado, portfólio | 2016 | Sim, como descrição |
| Política sobre projetos afasta quem escreve código | Exposição sem retorno | 2016 | Opinião polêmica |
| O monopólio da Microsoft caiu pelo mercado (Linux, internet), não pelo governo | — | 2016 | Interpretação dele |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| npm (left-pad) | Registro de pacotes JS | Sempre com lockfile | Depender de pacotes triviais sem necessidade [C] | Node | npm restringiu unpublish desde 2016 [C] |
| PostgreSQL | Banco relacional | Escolha padrão (exemplo de sobrevivente) | — | Qualquer | Atual, muito forte [C] |
| NGINX | Servidor web | Ganhou do Apache | — | Linux | Atual (Caddy também) [C] |
| MariaDB, LibreOffice, X.Org, io.js | Forks bem-sucedidos | — | — | — | io.js fundido ao Node |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser usar um código achado no GitHub sem licença, ele diria não. [A]
- Se o PM perguntar qual biblioteca usar, ele olharia mérito, adoção e manutenção, não ideologia. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** licença obrigatória, fork como saída, seleção natural de projetos, left-pad como lição de dependência.
- **Concordo em parte:** "mercado livre puro": fundações (Linux Foundation, CNCF) e grandes empresas financiam boa parte do open source; mudanças de licença (HashiCorp BSL 2023, Redis 2024) mostram o dono exercendo propriedade, e a comunidade respondendo com forks (OpenTofu, Valkey), o que reforça a tese dele. [C]
- **Discordo / alternativa:** a parte política é opinião pessoal; a LLM não deve usá-la para decidir tecnologia.

## Termos explicados para o PM
- **Licença:** documento que diz o que outros podem fazer com o código (MIT: quase tudo; GPL: derivados também precisam ser abertos).
- **Fork:** cópia de um projeto que passa a evoluir separada.
- **Lockfile:** arquivo que trava as versões exatas das dependências.

## Ligações
- Situação Brasil: No Macs for the Rest of Us (open source = commodity) · https://akitaonrails.com/2015/11/10/situacao-brasil-no-macs-for-the-rest-of-us/
- [Akitando] #73 - RANT: A Realidade do "Software Livre" · https://akitaonrails.com/2020/03/04/akitando-73-rant-a-realidade-do-software-livre/
- [Off-Topic] Alguém importante deixou a comunidade! E agora?? · https://akitaonrails.com/2014/07/06/off-topic-alguem-importante-deixou-a-comunidade-e-agora/
