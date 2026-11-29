# [Akitando] #88 - RANT: Selo de Segurança é Marketing | Entendendo o Fator Humano

- **Fonte:** https://akitaonrails.com/2020/12/08/akitando-88-rant-selo-de-seguranca-e-marketing-entendendo-o-fator-humano/
- **Data:** 08/12/2020 · **Tipo:** transcrição Akitando #88 (opinião)
- **Situação em 2026:** Atemporal · fator humano, engenharia social e gestão de risco não mudaram; phishing ficou ainda mais fácil com IA generativa.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Não existe 100% de segurança e a maior falha é a ilusão de segurança: o elo fraco são as pessoas (engenharia social), por isso empresas grandes têm processos e auditoria — que gerenciam risco e responsabilidade, não garantem sistema seguro — e todo desenvolvedor precisa do básico (nunca guardar senha em texto aberto).

## Quando a LLM deve consultar este cartão
- Qualquer sistema do PM com login, dados pessoais ou dados de clientes/órgãos públicos.
- Decidir quanto investir em segurança/processo conforme o tamanho da empresa.
- Treinar o PM e a equipe contra phishing.

## Regras práticas
1. Nunca guarde senhas em texto aberto nem as exporte em planilhas (caso do vazamento do Ministério da Saúde, 2020). [A] Guarde só hash lento (bcrypt/argon2). [C]
2. "Ninguém achou vulnerabilidade" não significa seguro. [A]
3. Segurança = assumir que vai dar errado e ter contingência: backups, plano de resposta a incidente, plano B/C. [A]
4. Higiene pessoal: senha diferente por serviço, autenticação em dois fatores, nada de apps piratas. [A]
5. Engenharia social é o ataque mais comum (Twitter, julho/2020: funcionários enganados por telefone; atacantes eram jovens amadores). Treine pessoas e limite o acesso das ferramentas internas. [A]
6. Dados pessoais expostos facilitam phishing direcionado; reduza o que você publica. [A]
7. Gestão de risco é escolher quais riscos valem o retorno e mitigá-los ("cinto de segurança"), não eliminar todos. [A]
8. Startup no início prioriza sobreviver; ao crescer (M&A, IPO, clientes grandes), precisa "profissionalizar": inventário de sistemas, governança, auditoria. [A]
9. Frameworks (PMBOK, ITIL, COBIT, TOGAF, CMMI) são corpos de conhecimento: escolha os itens que servem ao contexto; quem tem experiência sabe quais. [A]
10. Processo não substitui decisão: alguém responsável deve poder mudar ou contornar o processo quando o custo não compensa. [A]
11. Para o desenvolvedor, a meta mínima é não cometer os erros toscos; frameworks modernos ajudam. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| 90% dos desenvolvedores têm segurança "de nível tosco" | Experiência | 2020 | Exagero retórico, mas o alerta vale |
| Selos/processos servem mais para delimitar responsabilidade do que para tornar o sistema seguro | Caso Enron/Sarbanes-Oxley | 2020 | Visão cética válida |
| Programador quer mudar tudo; infra quer que nada mude | Perfis opostos | Atemporal | Sim |
| Ele odeia trabalhar com processos, mas reconhece que são necessários em empresas grandes | Perfil pessoal | — | — |
| Contou que contornava proxies e políticas de clientes nos anos 2000 | Produtividade | Histórico | Ver crítica |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| 2FA | Proteger contas | Sempre | — | — | Atual; chaves de passe (passkeys) e chaves físicas são ainda melhores [C] |
| KnowBe4 | Treino anti-phishing simulado | Empresas | — | SaaS | Atual |
| COBIT, TOGAF, ITIL, PMBOK, CMMI | Governança | Empresas grandes | Startup no início | — | Atuais |
| Kali/Parrot Linux | Ferramentas de teste de invasão | Profissionais de segurança | Como "atalho" para virar hacker | Linux | Atuais |

## Como o Akita decidiria (heurísticas)
- Se o PM fizer um sistema com login, ele exigiria senha com hash, 2FA quando possível e nenhum segredo em planilhas ou no Git. [A/C]
- Se a empresa crescer ou atender órgãos públicos, ele introduziria processos mínimos de inventário, backup e resposta a incidentes. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** fator humano, ilusão de segurança, contingência, risco como escolha.
- **Discordo:** as histórias de quebrar senha de máquinas do cliente e tunelar tráfego contra a política de segurança não devem ser imitadas — violam contrato e, hoje, a LGPD e normas internas; o certo é negociar exceções formalmente. [C]
- **Complemento Brasil:** a LGPD (vigente desde 2020) torna obrigatório proteger dados pessoais e comunicar incidentes; para quem atende órgãos públicos isso pesa ainda mais. [C]

## Termos explicados para o PM
- **Engenharia social / phishing / spear phishing:** enganar pessoas para obter acesso; phishing em massa / direcionado a alguém específico.
- **Hash de senha:** transformação irreversível; o sistema compara hashes sem guardar a senha.
- **2FA:** segundo fator além da senha (app, SMS, chave física).
- **Governança:** regras e responsabilidades para operar sistemas com segurança.
- **Liability:** responsabilidade legal por danos.

## Ligações
- Usando Git Direito (nunca comitar senhas, 2020): https://akitaonrails.com/2020/02/12/akitando-71-usando-git-direito-limpando-seus-commits/
- Akitando #131 - Sua segurança é uma droga (gerenciadores de senha, 2022): cartão `2022-11-08-akitando-131-sua-seguranca-e-uma-droga-gerenciadores-de-senh.md`
- Examinando o Vazamento do Twitch (2021): https://akitaonrails.com/2021/10/21/examinando-o-vazamento-do-twitch/
