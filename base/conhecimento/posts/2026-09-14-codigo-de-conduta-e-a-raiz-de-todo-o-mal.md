# Códigos de Conduta são a Raiz de Todo Mal: Recuperando sua Liberdade

- **Fonte:** https://akitaonrails.com/2026/09/14/codigo-de-conduta-e-a-raiz-de-todo-o-mal/
- **Data:** 14/09/2026 · **Tipo:** ensaio (opinião política e cultural)
- **Situação em 2026:** Atual · como registro da opinião dele; é um texto militante sobre cultura de comunidades open source, DEI e "cancelamentos", não um guia técnico. Use para saber o que o Akita pensa, não como verdade estabelecida.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para o Akita, códigos de conduta em open source viraram instrumento político para banir pessoas por opinião (Eich, Stallman, Torvalds, Tim Peters, DHH), sem evidência de que aumentaram diversidade, financiados pela bolha de dinheiro fácil de 2012–2022; o critério deveria ser só o código ("o único passaporte é o diff") e bom senso do maintainer, com a lei para crimes.

## Quando a LLM deve consultar este cartão
- O PM pergunta se deve colocar um `CODE_OF_CONDUCT.md` num projeto ou como moderar uma comunidade.
- Entender a posição do Akita sobre DEI, cancelamento, conferências e a disputa em torno do Omarchy/DHH.
- Contexto histórico de casos famosos em comunidades de software (2014–2026).

## Regras práticas
1. Em comunidades de software, julgue contribuições pelo código e pelo comportamento no projeto, não por opiniões ou vida privada fora dele. [A]
2. Regra substituta sugerida (citando ESR): "se você é mais chato de trabalhar do que suas contribuições justificam, você é ejetado". [A]
3. Assédio real e crimes: banir é senso comum e a lei resolve; não é preciso um documento. [A]
4. Uma regra que proíbe um assunto para todos (ex.: política nos canais internos da empresa) é diferente de um processo que pune pessoas seletivamente. [A]
5. Seleção cega por mérito (ele fazia no CFP da RubyConf Brasil) em vez de cotas, que, segundo ele, lançam suspeita sobre todos os palestrantes. [A]
6. Antes de adotar uma política "por boa intenção", procure evidência de que ela funciona (ele cita estudos: sem efeito em diversidade; ICSE 2026 mostra mais novatos, mas também saída de antigos). [A]
7. Pressão organizada de consumidor é "jogo limpo" de qualquer lado; doxxing e ameaça de emprego não. [A]
8. Recomendação final dele (assumidamente em parte "birra"): deletar o `CODE_OF_CONDUCT.md` e voltar o branch para `master`. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| CoC virou arma política | Casos Eich (2014), Garfield (2017), Node/Vagg (2017), Torvalds (2018), Stallman (2019), Basecamp (2021), Tim Peters (2024) | 2014–2026 | Opinião; leitura contestada por outros [C] |
| CoC não aumentou diversidade | Robson 2018, Enache 2017, Rossi & Zacchiroli 2022, Sun et al. ICSE 2026 | 2017–2026 | Os estudos citados existem; interpretação é dele [C] |
| A "máquina" perdeu poder porque acabou o dinheiro fácil | Layoffs 2022–2023, fim de programas de DEI | 2022–2026 | Opinião/análise |
| Renomear `master`→`main` foi inútil | "master copy", não escravidão | 2020 | Opinião; etimologia citada por Petr Baudis |
| Saiu da RubyConf Brasil (2016) por pressão por diversidade forçada | Relato pessoal ("dinamitei o meu Cortlandt") | 2016 | Pessoal |
| Doou para a Omacom Foundation | Apoio ao DHH/Omarchy | 2026 | Pessoal |
| Dinheiro ganho produzindo mede mérito | Ayn Rand | 2011–2026 | Filosofia pessoal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Contributor Covenant / CODE_OF_CONDUCT.md | Código de conduta padrão (template do GitHub) | Decisão do mantenedor | Ele recomenda não usar | GitHub | Amplamente usado |
| Git branch `master`/`main` | Nome do branch padrão | Qualquer | — | Git/GitHub | `main` é padrão no GitHub desde 2020 |
| Omarchy / Hyprland / Omacom Foundation | Distro e fundação | — | — | Arch | Atual |

## Receitas e comandos
```bash
git branch -m main master && git push -u origin master   # o que ele sugere (renomear de volta) [C: atualizar o branch padrão no GitHub e CI]
```

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar se deve adotar código de conduta, ele diria que não; moderaria por bom senso e lei. [A]
- Se surgir pressão por cota num processo seletivo, ele manteria seleção cega por mérito. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** avaliar políticas por evidência; separar crime (lei) de opinião; regras claras e iguais para todos são melhores que processos arbitrários.
- **Concordo em parte:** muitos projetos e empresas mantêm CoC por exigência de fundações, patrocinadores ou eventos, e um documento curto com contatos de moderação ajuda a lidar com conflitos sem depender de uma pessoa só. A decisão é de cada projeto; o próprio estudo citado (ICSE 2026) mostra efeito positivo em novatos. [C]
- **Discordo / alternativa:** o texto é unilateral e usa fontes partidárias (ele mesmo avisa). Para o PM, a LLM deve apresentar a posição dele como opinião, mostrar o contraponto e deixar a decisão ao PM, sem adotar o tom. [C]

## Correções
| No original | Correto |
|---|---|
| "1º de outubro de 2020 todo repositório novo nasce `main`" | Correto para o GitHub; o Git em si passou a sugerir configuração (`init.defaultBranch`), mantendo `master` como padrão local por anos [C] |

## Termos explicados para o PM
- **Código de conduta (CoC):** documento com regras de comportamento numa comunidade.
- **DEI:** diversidade, equidade e inclusão (programas corporativos).
- **Maintainer:** pessoa que mantém e decide sobre um projeto open source.
- **Branch padrão:** a linha principal do repositório Git.

## Ligações
- Omakub pra Manjaro e ArchWSL (2024) · Instalando Omarchy 2.0 do Zero (2025)
- [Akitando #31] Manifesto Anti-Parasita (2018) e [Akitando #72] Programação não é Fácil (2020) (outros lotes)
