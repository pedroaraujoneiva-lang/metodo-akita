# Atacando fraudes via email | Frank FBI

- **Fonte:** https://akitaonrails.com/2026/03/09/atacando-fraudes-via-email-frank-fbi/
- **Data:** 09/03/2026 · **Tipo:** post (projeto de segurança feito com IA)
- **Situação em 2026:** Atual · arquitetura em camadas, consenso de LLMs e mentalidade de segurança seguem válidas; modelos citados (GPT-4o, Grok 4) já foram substituídos.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Ele fez um analisador self-hosted de e-mails suspeitos (encaminha e recebe relatório) com 6 camadas ponderadas, 3 LLMs em consenso e proteções contra abuso; o ponto central é que as perguntas de segurança ("como alguém abusaria disso?") vieram dele, não do LLM.

## Quando a LLM deve consultar este cartão
- Projetar qualquer sistema que recebe entrada de estranhos (e-mail, upload, formulário público).
- Combinar regras determinísticas com LLM num score de risco.
- Usar LLM em saída que alguém vai tomar como verdade (relatórios, pareceres).
- Decidir se uma ferramenta deve ser SaaS ou self-hosted quando lida com dados sensíveis.

## Regras práticas
1. Em projeto de segurança, cada decisão passa pela pergunta "como alguém mal-intencionado abusaria disso?". O LLM implementa quando você pede, mas não aponta o buraco sozinho: o humano precisa pensar nisso. [A]
2. Controle de acesso por lista não basta se o remetente pode ser falsificado: verifique SPF/DKIM antes de aceitar e aplique rate limit por remetente. [A]
3. Combine camadas determinísticas (headers, WHOIS, listas negras, APIs de reputação) com LLM; dê peso explícito a cada uma (aqui LLM = 30%). [A]
4. Use vários LLMs em paralelo com consenso ponderado por confiança. Se todos falharem, devolva score neutro em vez de adivinhar. [A]
5. Camada que falhou não pode entrar com zero e diluir a média (bug de "zero-dilution"): descarte camadas de baixa qualidade. [A] (mesma família do nil vs zero)
6. Indicadores críticos (URL maliciosa confirmada, DKIM falhou) impõem um piso mínimo no score, mesmo que outras camadas não achem nada. [A]
7. Valide as afirmações do LLM contra os dados das camadas determinísticas; descarte ou sinalize o que contradiz os fatos. [A]
8. Padrões de linguagem natural (urgência, impersonação) ficam melhores com LLM do que com regex, que dá falso positivo demais. [A]
9. Ao rodar etapas em paralelo, espere race conditions e estouro de rate limit; trate isso explicitamente e use cache com TTL nas APIs gratuitas. [A]
10. Se o sistema reporta automaticamente a bases públicas, proteja contra envenenamento: lista de domínios que nunca são reportados, filtrar IPs de nuvem e e-mail gratuito, limiar alto (score ≥ 85) e opt-in. [A]
11. Ferramenta que vê dados sensíveis de terceiros deve ser self-hosted; não ofereça como SaaS para o público, porque vira alvo de alto valor. Use AGPL se quiser impedir que alguém feche e monetize. [A]
12. Variáveis opcionais: sem a chave da API, a camada correspondente simplesmente não roda (degradação graciosa). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Quem cai em phishing cai por vaidade, não por ignorância | Dopamina antes da razão | — | Sim |
| "Olhar erros de português" não filtra mais | LLMs escrevem e-mails perfeitos | 2026 | Sim |
| Treinar pessoas não funciona tanto quanto ferramenta automática | Vaidade vence treinamento | opinião | Em parte |
| Não ofereça isso como serviço | Honeypot de dados sensíveis | — | Sim |
| 860 linhas/hora com IA, mas hardening é humano | Commits de segurança vieram de perguntas dele | mar/2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Rails + Action Mailbox + IMAP poller | Receber e processar e-mails | Fluxo baseado em e-mail | — | Docker | Atual |
| Gmail dedicado com App Password | Caixa de entrada do serviço | Uso pessoal | Empresa (prefira servidor próprio) [C] | — | Atual |
| SPF, DKIM, DMARC | Autenticidade do remetente | Sempre | — | — | Atual |
| WHOIS/WhoisXML, DNSBL | Idade do domínio, listas negras | — | — | — | Atual |
| URLhaus, VirusTotal | Reputação de URLs | — | — | APIs grátis com limite | Atual |
| Brave Search API | OSINT | Verificar se entidade existe | — | — | Atual |
| Claude Sonnet, GPT-4o, Grok 4 via OpenRouter | Consenso de LLMs | — | — | API | Modelos datados; trocar pelos atuais |
| ThreatFox, AbuseIPDB, SpamCop | Reporte comunitário | Fraude confirmada | Sem proteção anti-envenenamento | — | Atual |
| Gitea | Git + registry de containers self-hosted | Home server | — | Linux | Atual |
| Active Record Encryption | Criptografia de colunas | Dados sensíveis | — | Rails 7+ | Atual |

## Receitas e comandos
- `SECRET_KEY_BASE`: `ruby -rsecurerandom -e 'puts SecureRandom.hex(64)'`; chaves de criptografia: `bin/rails db:encryption:init`. [A]
- Compose: `setup` (`rails db:prepare`, sai) → `app` e `worker` com `depends_on: condition: service_completed_successfully`; `mail_fetcher` depende do app saudável. [A]
- Administração por e-mail: assunto `add a@x.com, b@y.com`, `list`, `stats`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um sistema que aceita entrada pública, ele faria primeiro a lista de abusos possíveis e testaria cada um. [D]
- Se o PM quiser usar LLM para decidir algo com consequência, ele cercaria o LLM com dados determinísticos e validação cruzada. [A]
- Se o PM quiser vender como serviço algo que lida com dados sensíveis de outros, ele desaconselharia. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a mentalidade de segurança; LLM como uma camada entre várias, nunca a única.
- **Concordo em parte:** a recusa total a SaaS. Um serviço pode ser feito com segurança (criptografia, descarte após análise, auditoria), mas o custo e a responsabilidade são altos; para uma empresa pequena, self-hosted é a escolha certa. [C]
- **Discordo / alternativa:** analisar e-mails de terceiros (clientes, funcionários) envolve leis de proteção de dados (LGPD no Brasil); defina retenção e base legal antes. [C]

## Termos explicados para o PM
- **Phishing:** golpe que se passa por alguém confiável para roubar dados ou dinheiro.
- **SPF/DKIM/DMARC:** registros que provam que um e-mail veio mesmo do domínio que diz.
- **OSINT:** investigação com fontes públicas (buscas, registros, sites).
- **IOC:** "indicador de comprometimento": URL, domínio ou IP ligado a ataque.
- **Self-hosted:** você roda no seu servidor, não na nuvem de outro.
- **AGPL:** licença que obriga quem oferece o software como serviço a abrir o código.

## Ligações
- easy-ffmpeg e easy-subtitle (mesmo fim de semana): https://akitaonrails.com/2026/03/07/crystal-e-um-wrapper-inteligente-pro-ffmpeg-feito-em-3-horas-easy-ffmpeg/
