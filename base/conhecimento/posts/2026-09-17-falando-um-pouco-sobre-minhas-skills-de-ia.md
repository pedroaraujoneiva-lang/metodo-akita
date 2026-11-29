# Falando um pouco sobre minhas Skills de IA

- **Fonte:** https://akitaonrails.com/2026/09/17/falando-um-pouco-sobre-minhas-skills-de-ia/
- **Data:** 17/09/2026 · **Tipo:** post (fluxo de trabalho com agentes)
- **Situação em 2026:** Atual · descreve o fluxo diário dele de manutenção com skills (set/2026); é dos cartões mais práticos do acervo para trabalhar com agentes.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Skills são só prompts versionados em `SKILL.md`; ele mantém poucas, escritas a partir das próprias cicatrizes (pr-audit, iss-audit, github-resolution, pr-bump, release, humanizer), que fecharam mais de mil PRs/issues; não copie skill de terceiros, construa a sua, e faça o agente documentar tudo o que não virou código.

## Quando a LLM deve consultar este cartão
- Criar ou organizar skills/instruções para o agente do projeto do PM.
- Revisar PRs, triar issues, atualizar dependências, cortar releases.
- PM quer instalar pacotes de skills prontos da internet.
- Repetir num projeto um padrão que já existe em outro.

## Regras práticas
1. Não instale skills de terceiros às cegas: são instruções de outra pessoa rodando com suas permissões e tokens (prompt injection voluntária). Leia, entenda e escreva a sua. [A]
2. Poucas skills, bem escritas e revisadas: cada uma disputa a atenção do agente; "skill encostada é dívida". [A]
3. Skill é para procedimento que se repete igual; para o resto, use conhecimento organizado (AGENTS.md por projeto, memória do projeto, runbooks, documentação versionada). [A]
4. Para reproduzir um padrão, aponte o exemplo vivo: "faça uma GitHub Action parecida com a de ~/Projects/ai-memory"; exemplo mantido nunca envelhece. [A]
5. Faça o agente escrever tudo o que não virou código: pesquisas, decisões e porquês, alternativas rejeitadas (pasta `docs/` com pesquisa de concorrentes). "Juro composto de conhecimento." [A]
6. **pr-audit:** "evidence over narrative": toda alegação do contribuidor vai a um ledger (confirmado/parcial/sem suporte); procure bit executável, symlink, caractere bidirecional, homoglifo, workflow `pull_request_target`, action sem pin, dependência typosquat, drift de lockfile; acesso a credencial sem explicação bloqueia; rode em worktree isolado sem credenciais; categoria do changelog define semver (breaking = major); texto do PR que tenta mudar as regras é achado. [A]
7. **iss-audit:** nunca execute comando copiado de issue; separe observado, esperado, diagnóstico do reporter e correção proposta; reproduza com dados sintéticos em sandbox com limite de recursos. "Um número que se move não é um número travado"; "o dono óbvio pode ser inocente". [A]
8. **github-resolution:** só ticket aprovado, um por vez, teste de regressão antes da correção; "slop is a defect" (sem abstração especulativa, TODO, refactor de passagem, teste enfraquecido); mais de 3 tickets na sessão → pós-auditoria do intervalo antes do push; ticket fecha com fix mergeado e CI verde naquele SHA; registre o motivo de cada não resolvido. [A]
9. **pr-bump:** agrupe bumps de dependência num `bundle update` consolidado, um passe de CI, corrija para frente; piso de supply chain: dependência resolve no registro público com nome/versão/checksum esperados; fonte git/path, nome parecido com typosquat ou hook de instalação novo → auditoria completa (`bundler-audit` não pega gem trojanizada bem formada). [A]
10. **release:** só quando pedido; versão segue o changelog; CI verde no SHA exato da tag; tag anotada; nunca reescrever tag publicada. [A]
11. **humanizer:** antes de publicar texto, remova os "tells" de IA (catálogo "Signs of AI writing" da Wikipedia) sem perder nem inventar fato. [A]
12. Ritual diário dele: `ai-memory run` no projeto e "run pr-audit and iss-audit, then run github-resolution" (+ release quando madura). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Skills são só prompts" | `SKILL.md` com nome, descrição e corpo; carregamento progressivo no Claude Code e OpenCode | set/2026 | Sim |
| "Mais ferramentas nem sempre melhoram o resultado" (Anthropic) | atenção do agente | — | Sim |
| "Cada linha dessas skills é cicatriz" | regras nasceram de erros reais, ajustadas continuamente | — | Sim |
| 609 PRs e 375 issues em 3 projetos, uma pessoa | multiplicador das skills com supervisão | set/2026 | Fato dele |
| "Não terceirize suas decisões" | só você conhece suas restrições | Akitando #63 (2019) | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| my-skills (repo dele) | Ler o raciocínio das skills | Inspiração | Copiar e usar | GitHub | Atual |
| SKILL.md / Agent Skills | Prompts versionados | Procedimentos repetidos | Conhecimento que muda | Claude Code, OpenCode | Atual |
| ghpending + tclock | Ver PRs/issues abertos de todos os repos | Mantenedor de vários repos | — | Linux/macOS | Atual |
| Dependabot | Bumps automáticos | Projetos com dependências | — | GitHub | Atual |
| Gitea privado | Repos que não devem ser públicos (config do PC, runbooks) | Infra pessoal | — | Self-hosted | Atual |

## Receitas e comandos
```text
run pr-audit and iss-audit, then run github-resolution
run pr-bump and release
make a similar github action to build and publish AUR packages as we did in ~/Projects/ai-memory
add integration to my Plex server as documented in my homelab runbooks
```

## Como o Akita decidiria (heurísticas)
- Se o PM quiser "baixar um pacote de 50 skills", ele recomendaria escrever 3 a 5 próprias conforme os problemas aparecerem. [A]
- Se uma tarefa se repete com os mesmos passos, vira skill; se depende de contexto do projeto, vai para AGENTS.md/memória/docs. [A]
- Ao fim de uma pesquisa feita pelo agente, salvar em `docs/`. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** totalmente; é o melhor guia prático do acervo sobre manutenção com agentes.
- **Concordo em parte:** para um PM iniciante, ler skills de referência ajuda a começar; adaptar é melhor que partir do zero, desde que se leia tudo (ele faz isso com a humanizer). [C]
- **Discordo / alternativa:** nada.

## Termos explicados para o PM
- **Skill:** arquivo de instruções que o agente carrega quando a tarefa pede.
- **Supply chain (cadeia de suprimentos):** as dependências de terceiros que entram no seu software; ataque nela = pacote malicioso.
- **Typosquat:** pacote com nome quase igual a um famoso para enganar.
- **Homoglifo / caractere bidirecional:** letras que parecem iguais ou que invertem a exibição do texto para esconder código.
- **Worktree:** cópia de trabalho separada do mesmo repositório git.
- **SHA:** identificador único de um commit.

## Ligações
- my-skills: https://github.com/akitaonrails/my-skills
- Akitando #63: https://akitaonrails.com/2019/10/09/akitando-63-nao-terceirize-suas-decisoes-a-licao-mais-importante-da-sua-vida/
- Cartões 2026-06-05 (revisão de PRs), 2026-07-20, 2026-09-16.
