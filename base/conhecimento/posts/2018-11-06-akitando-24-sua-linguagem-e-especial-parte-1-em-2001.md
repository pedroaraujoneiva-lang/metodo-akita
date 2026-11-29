# [Akitando] #24 - Sua Linguagem É Especial? Parte 1 em 2001

- **Fonte:** https://akitaonrails.com/2018/11/06/akitando-24-sua-linguagem-e-especial-parte-1-em-2001/
- **Data:** 06/11/2018 · **Tipo:** transcrição Akitando #24
- **Situação em 2026:** Atemporal · lição de carreira (não se prender a uma tecnologia, curva de adoção); o exemplo técnico (ASP clássico, VBScript, COM+) é histórico.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Sua linguagem é especial porque herda décadas de ideias, mas vai virar o próximo COBOL; não vire torcedor dela, explore seus limites, e saiba abandonar o barco quando ela entra na fase final da curva de adoção — os conceitos aprendidos ficam.

## Quando a LLM deve consultar este cartão
- Alguém em início de carreira pergunta o que estudar ou se vale apostar numa tecnologia.
- Alguém quer escrever o próprio framework.
- Avaliar se uma tecnologia está em alta ou em declínio.

## Regras práticas
1. Não tenha lealdade a marca ou linguagem; se sentir ofendido quando falam mal da sua ferramenta é sinal de vulnerabilidade. [A]
2. "Se você não está pagando, o produto é você": desconfie do grátis (freemium). [A]
3. Use a curva de difusão de inovação: evangelizar só compensa entre os primeiros adotantes e a maioria inicial; o valor do conhecimento cai conforme a adoção se espalha. [A]
4. Explore os limites de cada tecnologia, além dos tutoriais; é assim que se aprende a avaliar as próximas. [A]
5. Escrever o próprio framework como exercício é válido; os conceitos (sessão, validação, upload, serialização, criptografia básica) sobrevivem à tecnologia que morreu. [A]
6. Quando a tecnologia já deu o que tinha que dar e o fornecedor sinaliza abandono, migre aos poucos. [A]
7. Recomeçar como júnior em outra plataforma não é perda; a zona de conforto de "sênior numa tecnologia" é sedutora e perigosa. [A]
8. Guarde sessão de usuário fora da memória do servidor (banco ou cache compartilhado) para poder escalar horizontalmente sem "session affinity". [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "A melhor coisa para a carreira é não tomar lado" | Tecnologia fica obsoleta (BlackBerry, Perl, Solaris, Delphi) | 2018 | Sim, como postura; mas para entregar é preciso escolher [C] |
| Valor do conhecimento é inversamente proporcional à adoção | Escassez | 2018 | Em parte: tecnologias maduras e populares também pagam bem pela demanda [C] |
| Page Controller (Web Forms) era padrão ultrapassado frente ao MVC (Struts) | Histórico | 2001 | Histórico |
| Foi "júnior" a maior parte da carreira até 2006–2008 | Reinícios de plataforma | Pessoal | — |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ASP clássico / VBScript / WSC / COM+ | Web em Windows (anos 90–2000) | — | Sempre | Windows Server | Obsoletos |
| ASP.NET Web Forms | Framework .NET com estado escondido na página | — | — | Windows | Legado; substituído por ASP.NET Core [C] |
| Sessão em banco (StateServer) | Escalar horizontalmente | Sempre que houver mais de um servidor | — | — | Princípio atual (Redis, banco, cookie assinado) [C] |
| MD5 | Hash | — | Senhas e segurança | — | Inseguro; use bcrypt/argon2 para senhas [C] |
| Express, Django, Laravel, Rails | Frameworks web citados | — | — | — | Atuais |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "devo me especializar em X?", ele olharia onde X está na curva de adoção e recomendaria aprender conceitos transferíveis. [A/D]
- Se o PM quiser escrever um framework próprio para o produto, ele diria que é ótimo para aprender, mas o produto deve usar um pronto (ele mesmo não usou o seu em nada útil). [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** desapego, curva de adoção, conceitos que ficam, sessão fora da memória.
- **Discordo / alternativa:** o desafio-resposta com MD5 que ele descreve exigiria guardar a senha em texto puro no servidor para recalcular o hash; o certo é HTTPS + hash lento no servidor (bcrypt/argon2). Ele mesmo reconhece que "não era muito seguro". [C]
- **Concordo em parte:** "nunca ter uma posição" — vale para identidade; para decisões de projeto, tome posição e assuma a responsabilidade (como ele diz no post da Guilda). [C]

## Correções
| No original | Correto |
|---|---|
| "Colo Colo da Colombia" | O Colo-Colo é do **Chile** |
| "Alan Prost" | Alain Prost |
| "Chivas-Rajadas" | Chivas (Rayadas) |
| "Nugget" | NuGet (gerenciador de pacotes .NET, que nem existia em 2001) |
| "na época ainda não sabíamos que md5 tinha defeitos" | Fraquezas do MD5 eram apontadas desde 1996; colisões práticas vieram em 2004 |

## Termos explicados para o PM
- **Curva de difusão de inovação:** inovadores → primeiros adotantes → maioria inicial → maioria tardia → retardatários.
- **Escalar horizontalmente:** colocar mais servidores lado a lado em vez de um maior.
- **Session affinity:** amarrar um usuário a um servidor específico; atrapalha escalar.
- **Freemium:** grátis no básico, pago no resto; muitas vezes pago com seus dados.

## Ligações
- Akitando #25 - Sua Linguagem É Especial? Parte 2 em 2001: https://akitaonrails.com/2018/11/08/akitando-25-sua-linguagem-e-especial-parte-2-em-2001/
- Guilda de Programadores - Religião e Esportes (2017): https://akitaonrails.com/2017/05/14/guilda-de-programadores-religiao-e-esportes/
- Akitando #34 - Conhecendo a SAP (2018): https://akitaonrails.com/2018/12/26/akitando-34-voce-nao-sabe-nada-de-enterprise-conhecendo-a-sap/
