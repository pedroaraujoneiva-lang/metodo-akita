# 3 Meses de GitLab. A Era do SaaS Híbrido

- **Fonte:** https://akitaonrails.com/2016/11/16/3-meses-de-gitlab-a-era-do-saas-hibrido/
- **Data:** 16/11/2016 · **Tipo:** ensaio
- **Situação em 2026:** Datado · os números e ferramentas são de 2016 e o modelo "open core" sofreu revezes (várias empresas trocaram licenças abertas por restritivas entre 2018 e 2024); o critério "comece no serviço, mas tenha porta de saída para seus dados" segue útil.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Use serviços prontos para começar rápido, mas prefira os que têm versão open source equivalente ("SaaS híbrido"), para poder retomar o controle dos seus dados quando crescer, sem reinventar o sistema.

## Quando a LLM deve consultar este cartão
- Escolher fornecedor de serviço (chat, repositório, gestão, análise de código, banco).
- Avaliar risco de ficar preso a um fornecedor (lock-in).
- Decidir quando migrar de serviço pago para auto-hospedado.

## Regras práticas
1. Comece pequeno usando serviços de terceiros; eles dão qualidade e velocidade que um time pequeno não teria. [A]
2. Ao escolher, prefira serviços com versão open source auto-hospedável (GitLab, Mattermost): a porta de saída fica aberta sem custo de reescrever. [A]
3. A decisão de auto-hospedar é estratégica (posse e uso intencional dos dados), não só economia. Ele pagaria o dobro ou triplo pela conveniência se o objetivo fosse só custo. [A]
4. Não confunda "tem API pública" com controle: integração opaca não basta. [A]
5. Mantenha backups redundantes e evite apagar dados históricos. [A]
6. Essas impressões valem para o caso dele (empresa de 60+ devs); não generalize sem refazer a conta. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| O melhor SaaS da próxima década será híbrido (hospedado + OSS) | Ganha-ganha: comunidade contribui, empresa vende hospedagem | 2016 | Em parte: GitLab e Mattermost seguem; outros fecharam licença (Elastic, HashiCorp, Redis) [C] |
| Custo da infraestrutura própria: ~USD 140/mês para 200 repos e 80 usuários | Conta real de 3 meses | Digital Ocean 2016 | Número datado |
| Code Climate "Community Edition" seria a peça que faltava | Anúncio de 2016 | 2016 | A edição comunitária não vingou como esperado — conferir [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| GitLab CE | Código, MR, CI | Controle dos dados | Time pequeno sem ops [C] | Linux | Atual |
| Mattermost | Chat estilo Slack auto-hospedável | Controle das conversas | — | Linux/Docker | Atual |
| Central | Gestão ágil (fork do Fulcrum) | — | — | Rails | Provavelmente parado [C] |
| Code Climate | Análise estática | Revisão de qualidade | — | SaaS | Existe (produto de qualidade virou Qlty — conferir) [C] |
| Cloudinary, Heroku Postgres, AWS RDS, Slack, Trello | Exemplos de serviços prontos | Começar rápido | — | SaaS | Atuais |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "qual serviço usamos para X?", ele escolheria um pronto e bom, preferindo um com alternativa open source para não ficar preso. [A/D]
- Se a empresa cresceu e os dados viraram ativo estratégico, ele migraria para auto-hospedado. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** pensar na saída antes de entrar; dados são ativo.
- **Concordo em parte:** "híbrido vence". O open core se mostrou frágil: licença pode fechar depois. Prefira projetos com governança aberta (fundação) ou que você consiga forkar. [C]
- **Para o PM:** com projeto pequeno, o tempo de administrar servidor custa mais que a mensalidade. Auto-hospede só o que é estratégico. [C]

## Termos explicados para o PM
- **SaaS:** software alugado e usado pela internet.
- **Jardim murado (walled garden):** serviço fechado de onde é difícil tirar seus dados.
- **Lock-in:** ficar preso a um fornecedor porque sair é caro.
- **OSS / open source:** código aberto que qualquer um pode instalar e modificar.
- **Análise estática:** ferramenta que lê o código e aponta problemas sem executá-lo.

## Ligações
- Migrando para o GitLab: https://akitaonrails.com/2016/08/03/migrando-para-o-gitlab-sim-vale-a-pena/
- Saindo do Pivotal Tracker para o Fulcrum: https://akitaonrails.com/2016/08/10/saindo-do-pivotal-tracker-para-o-fulcrum-bom-o-suficiente/
