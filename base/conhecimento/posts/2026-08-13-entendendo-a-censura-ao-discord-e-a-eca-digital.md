# Entendendo a censura ao Discord e a ECA digital

- **Fonte:** https://akitaonrails.com/2026/08/13/entendendo-a-censura-ao-discord-e-a-eca-digital/
- **Data:** 13/08/2026 · **Tipo:** post (análise regulatória e opinião política)
- **Situação em 2026:** Atual · descreve o cenário regulatório brasileiro de agosto de 2026 (ECA Digital, ANPD, LGPD, lei com agravante para VPN); fatos posteriores a junho de 2026 vêm do autor e das fontes que ele cita e devem ser conferidos antes de decisões jurídicas.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Após um crime contra uma adolescente transmitido ao vivo, a ANPD usou a nova ECA Digital (Lei 15.211/2025) para suspender o recurso de transmissão do Discord no Brasil sob o argumento de que a criptografia de ponta a ponta impede moderação; para o Akita, isso torna criptografia real um risco regulatório, colide com a LGPD (verificação de idade sem autodeclaração = identificação em massa), soma-se a uma agravante penal pelo uso de VPN e cria um ambiente em que nenhuma configuração de produto está em dia com todas as leis.

## Quando a LLM deve consultar este cartão
- Lançar no Brasil app com chat, vídeo ao vivo ou conteúdo gerado por usuários que possa ter menores.
- Decidir entre criptografia de ponta a ponta e moderação de conteúdo.
- Implementar verificação de idade e avaliar impacto na LGPD.
- Avaliar riscos de oferecer ou exigir VPN/proxy.
- Explicar ao PM o papel da ANPD e da ECA Digital.

## Regras práticas
1. Produto com possibilidade de usuários menores no Brasil precisa de "dever de cuidado desde a concepção" (ECA Digital, art. 6º): pense em denúncia, moderação, controles parentais e remoção rápida desde o início. [A/D]
2. Verificação de idade não pode ser autodeclaração (art. 9º); isso exige documento ou biometria, que são dados sensíveis e alvo de vazamento. Colete o mínimo, use só para essa finalidade (art. 13) e evite guardar imagens de documentos. [A/D]
3. Terceirizar verificação de idade não elimina o risco: o próprio Discord teve vazamento de documentos de ~70 mil usuários por fornecedor terceirizado. [A]
4. Remoção de conteúdo que viole direitos de crianças deve ocorrer quando notificada, sem esperar ordem judicial (art. 29). [A]
5. Criptografia de ponta a ponta em recursos usados por menores é risco regulatório no Brasil a partir deste precedente; a decisão de produto precisa pesar privacidade, moderação e exposição legal, com apoio jurídico. [A/D]
6. VPN/proxy seguem legais, mas usá-los ao cometer crimes do ECA agrava a pena (art. 226-A, conforme o autor); não trate isso como proibição de VPN corporativa. [A]
7. Multas da ECA Digital: até 10% do faturamento no Brasil, limitadas a R$ 50 milhões por infração; suspensão de atividades, na lei, cabe ao Judiciário. [A]
8. Antes de afirmar algo sobre um caso, confira fontes (ele desmentiu a versão de que o caso começou no Instagram). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Pode criptografar, desde que a gente possa ler" é um oximoro | E2E significa servidor sem acesso | 2026 | Sim, tecnicamente |
| A ANPD não proibiu criptografia, mas o efeito é o mesmo | Recurso derrubado por impossibilidade de vigiar | 2026 | Leitura dele, apoiada por especialistas citados |
| Sancionar só a plataforma que coopera (Discord) e não a opaca (Telegram) premia a opacidade | Duas investigadas, uma punida | 2026 | Opinião fundamentada |
| ECA Digital e LGPD colidem dentro da mesma agência | Minimização × verificação de idade | 2026 | Sim, como tensão real |
| Agravante por VPN é precedente perigoso | Ferramenta neutra vira agravante | 2026 | Opinião, com apoio de entidades técnicas |
| O Brasil vive "censura por acumulado" | Série de decisões (X, art. 19, ECA Digital, sigilo de fonte) | 2026 | Opinião política dele |
| Debate sobre maioridade penal | Contraste entre punição à plataforma e aos autores | 2026 | Opinião política; ele apresenta o contraponto (UNICEF, reincidência) |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Criptografia de ponta a ponta | Privacidade de comunicação | Mensagens privadas entre adultos | Em recursos para menores sem análise jurídica (Brasil, 2026) | — | Atual, com risco regulatório |
| Verificação de idade (documento, biometria, credencial verificável) | Cumprir ECA Digital | Serviços com risco a menores | Guardar dados além do necessário | — | Atual |
| VPN / proxy | Segurança corporativa, privacidade | Trabalho remoto, privacidade | — | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser lançar chat ou vídeo ao vivo aberto a adolescentes no Brasil, ele alertaria para ECA Digital, moderação e o precedente do Discord antes de qualquer código. [D]
- Se o PM quiser verificação de idade, ele escolheria o método que minimiza dados e evitaria armazenar documentos. [D]
- Se o PM perguntar "posso usar VPN?", ele diria que sim, uso lícito continua legal. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a análise técnica sobre criptografia e o conflito com minimização de dados é correta.
- **Concordo em parte:** as conclusões políticas (censura, maioridade penal, STF) são opinião dele; a LLM deve apresentá-las como tal e não como fato.
- **Discordo / alternativa:** para o PM, a ação prática é jurídica: consultar advogado de proteção de dados antes de lançar recursos com menores; tecnicamente, há abordagens intermediárias (moderação no dispositivo, denúncia com envio de trecho pelo próprio usuário) que não quebram E2E, mas a aceitação regulatória é incerta. [C]

## Termos explicados para o PM
- **ECA Digital (Lei 15.211/2025):** lei de proteção de crianças e adolescentes em ambientes digitais, em vigor desde março de 2026.
- **ANPD:** agência que fiscaliza a LGPD e agora também a ECA Digital.
- **Dever de cuidado:** obrigação de prevenir danos, não só reagir.
- **Criptografia de ponta a ponta:** só quem envia e quem recebe conseguem ler; o servidor não.
- **Minimização de dados:** coletar só o estritamente necessário (princípio da LGPD).
- **Agravante (majorante):** circunstância que aumenta a pena de um crime.

## Ligações
- TikTok tecnicamente não se enquadra nas leis Brasileiras (LGPD/Felca): https://akitaonrails.com/2026/11/04/tiktok-tecnicamente-nao-se-enquadra-nas-leis-brasileiras-lgpd-felca/
- [Akitando] #147 - Criptografia na Prática: https://akitaonrails.com/2023/11/10/akitando-147-criptografia-na-pratica-certificados-bittorrent-git-bitcoin/
