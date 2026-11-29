# A Economia do Desenvolvimento de Software

- **Fonte:** https://akitaonrails.com/2017/06/22/a-economia-do-desenvolvimento-de-software/
- **Data:** 22/06/2017 · **Tipo:** ensaio
- **Situação em 2026:** Atemporal · a tese (comece pelo mínimo que funciona, considere o tempo, escolha bem suas dívidas) não envelheceu; a tabela "qual linguagem para quê" precisa de pequenas atualizações.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Faça a menor coisa que funciona, sem ser sujo nem super-engenheirado, porque o "dia 7.200 da Netflix não é o seu dia 1": testes e iterações são seguro barato, microsserviços e otimização prematura são dívida com juros.

## Quando a LLM deve consultar este cartão
- Início de qualquer projeto do PM: definir arquitetura, linguagem, escopo da versão 1.
- Alguém propõe microsserviços, Kubernetes, ou "o que a Netflix/Google usa".
- Decidir se escreve testes agora ou depois.
- Projeto atrasado e a tentação de "colocar mais gente" (ou mais agentes).
- Escolher linguagem por desempenho.
- Discutir uma reescrita completa do sistema.

## Regras práticas
1. Sempre comece pela menor coisa que funciona (MVP). Evite o "rápido e sujo", mas também não super-engenheire: os dois custam caro. [A]
2. Inclua a variável **tempo** em toda decisão: pergunte "como isso fica no dia 100?". [A]
3. Não copie a arquitetura de empresas gigantes; elas também tiveram um dia 1 simples. "Pare de invejar a Lamborghini do rico." [A]
4. Escreva uma suíte mínima de testes automatizados desde o início: não acelera no começo, mas é o seguro que evita regressões e dívida técnica depois. [A]
5. Não comece com microsserviços: com time pequeno, uma dúzia de serviços vira só pagamento de dívida (deploys que quebram, sem monitoramento, sem testes integrados). Comece com um monólito bem organizado. [A]
6. Se o monólito está ruim, a resposta é fazer orientação a objetos e ágil de verdade, não pular para microsserviços. [A]
7. Projeto atrasado não se resolve adicionando gente: atrasa mais (lei de Brooks). [A]
8. Desconfie da primeira grande reescrita ("segundo sistema"): é a mais perigosa, tende a virar uma pilha de enfeites. [A]
9. Trabalhe em ciclos curtos com prazo fixo (timebox): pare, meça, mude de direção, continue. Jogar fora o que não serviu é tão importante quanto adicionar. [A]
10. "Na dúvida, faça XP" (testes, integração contínua, iterações), não Kanban de post-it; o modelo "pull" só serve quando a direção é fixa como numa fábrica. [A]
11. Não escolha linguagem por desempenho em app web: servidores ficam ociosos e lentidão vem de programação ruim. Use cache e CDN. [A]
12. Antes de programar, pergunte se Shopify ou WordPress resolvem; para 90% das pequenas empresas resolvem. [A]
13. Escolha linguagem pelo tipo de problema (ver tabela). [A]
14. Toda escolha é uma dívida; escolha as dívidas inteligentes e pague um pouco de cada vez (kaizen). [A]
15. Código é ~20% do problema de uma startup; não traga dívida técnica desnecessária para o fundador. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Super-engenharia é tão cara quanto fazer sujo | Ambos geram dívida | Atemporal | Sim |
| Microsserviços são subproduto de empresas com programadores demais | Passou de ~5 devs, monólito mal feito dói e times se dividem (Conway) | 2017 | Sim; vários casos de volta ao monólito depois [C] |
| Para CRUD web, "vai de Rails e não olha pra trás" | Produtividade | 2017 | Sim para Rails; Django/Laravel são equivalentes [C] |
| Go para infraestrutura e CLI; Rust para bibliotecas de sistema e drivers | Perfil das linguagens | 2017 | Sim [C: Rust também cresceu em CLI] |
| Mobile: Swift, Kotlin, ou React Native para apps simples | Pouca escolha | 2017 | Sim; Flutter é alternativa [C] |
| Elixir para sistemas realmente distribuídos (próximo WhatsApp) | BEAM/OTP | 2017 | Sim |
| Monte Carlo e Gauss em estimativa não fazem sentido | Software é Pareto | 2017 | Ver crítica no cartão do Fulcrum |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ruby on Rails | Web CRUD | App web de cadastros | Sistema distribuído massivo | Qualquer | Atual (Rails 8) |
| Go | Infra, CLI, daemons | Ferramentas tipo Docker/K8s | App web CRUD com muitas telas [D] | Qualquer | Atual |
| Rust | Bibliotecas embarcadas, drivers | Segurança de memória + velocidade | Protótipo rápido [D] | Qualquer | Atual |
| Elixir | Conexões longas, mensagens, distribuído | Chat, tempo real | CRUD simples [D] | BEAM | Atual |
| Swift / Kotlin / React Native | Mobile | — | — | iOS / Android | Atuais; Flutter também [C] |
| Shopify / WordPress | Loja e site sem programar | Pequenas empresas | Produto de software próprio | SaaS / PHP | Atuais |
| CDN | Cache de conteúdo perto do usuário | Quase sempre em web | — | — | Atual (Cloudflare etc.) [C] |
| XP (Extreme Programming) | Práticas ágeis técnicas | Padrão | — | — | Atemporal |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "vamos fazer com microsserviços para escalar", ele diria: monólito bem organizado primeiro, testes, e só dividir quando o time e o problema exigirem. [A]
- Se o PM pedir "pula os testes para entregar mais rápido", ele aceitaria testes mínimos, nunca zero, citando o dia 100. [A]
- Se o projeto atrasar, ele cortaria escopo e reavaliaria na iteração, em vez de adicionar gente. [A]
- Se o PM perguntar "qual linguagem é mais rápida?", ele redirecionaria para o tipo de problema e lembraria que cache resolve a maior parte. [A]
- Se o PM quiser só uma loja ou site institucional, ele indicaria Shopify ou WordPress em vez de código sob medida. [A]
- Se surgir vontade de reescrever tudo do zero, ele alertaria para o efeito do segundo sistema. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** praticamente tudo; é a base do Método Akita ("primeiro o mais simples que funciona").
- **Concordo em parte:** "ninguém precisa de desempenho em web" — vale para CRUD; para custos em nuvem ou IA (inferência, processamento de dados), desempenho vira dinheiro. Meça. [C]
- **Complemento para PM + LLM:** "adicionar gente atrasa" vale também para "adicionar agentes de IA em paralelo" sem coordenação: o custo de integrar e revisar cresce. [C]

## Termos explicados para o PM
- **MVP (produto mínimo viável):** a versão mais simples que já entrega valor e permite aprender com usuários.
- **Dívida técnica:** atalhos que economizam tempo hoje e cobram "juros" (bugs, lentidão para mudar) depois.
- **Microsserviços x monólito:** muitos programas pequenos conversando pela rede x um programa só, organizado em partes.
- **Lei de Conway:** o sistema acaba com a mesma forma da comunicação entre as equipes que o fazem.
- **Timebox / iteração:** período fixo de trabalho ao fim do qual se avalia o resultado.
- **CDN:** rede de servidores espalhados que guardam cópias do seu site perto do usuário.
- **Kaizen:** melhoria contínua em passos pequenos.

## Ligações
- Akitando #23 - The MM-M: O Melhor Livro de Software? (2018): https://akitaonrails.com/2018/11/01/akitando-23-the-mm-m-o-melhor-livro-de-software/ (url provável; conferir)
- Estimativas São Promessas (2017): https://akitaonrails.com/2017/06/26/estimativas-sao-promessas-uma-metafora-melhor/
- Saindo do Pivotal Tracker para o Fulcrum (2016): https://akitaonrails.com/2016/08/10/saindo-do-pivotal-tracker-para-o-fulcrum-bom-o-suficiente/
- Adicionando um CDN ao seu site (2015): http://www.akitaonrails.com/2015/08/25/small-bites-adicionando-um-cdn-ao-seu-site-a-forma-facil
