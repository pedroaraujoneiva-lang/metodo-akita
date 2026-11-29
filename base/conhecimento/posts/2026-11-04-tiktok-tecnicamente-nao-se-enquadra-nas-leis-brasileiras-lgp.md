# TikTok tecnicamente não se enquadra nas leis Brasileiras (LGPD/Felca). Entenda

- **Fonte:** https://akitaonrails.com/2026/11/04/tiktok-tecnicamente-nao-se-enquadra-nas-leis-brasileiras-lgpd-felca/
- **Data:** 04/11/2026 · **Tipo:** post (análise técnica com agente de IA + análise legal)
- **Situação em 2026:** Atual · análise estática da versão 47.7.1 (nov/2026); multa da ANPD de ago/2026 citada pelo autor. É a continuação da análise de jul/2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Com agente de IA + jadx + Ghidra (via REA), a versão 47 do TikTok mostra que o app não espiona o resto do celular, mas monta um fingerprint persistente e criptografado (ANDROID_ID, atestação de hardware, toques, sensores, ~6 mil tipos de evento), resiste a bloqueio por DNS e a modificação, e trata o Brasil como "resto do mundo" (sem modo de compliance nem infraestrutura dedicada), em choque com princípios da LGPD e da ECA Digital; a única proteção prática é isolar o app.

## Quando a LLM deve consultar este cartão
- Projetar coleta de dados de um app sob a LGPD (necessidade, transparência, eliminação).
- Decidir sobre identificadores de dispositivo, telemetria e fingerprint antifraude.
- Tratar usuários de diferentes regiões com níveis de proteção (GDPR × LGPD).
- Planejar engenharia reversa/auditoria com agentes de IA.
- Orientar o PM sobre como usar apps invasivos com menor exposição.

## Regras práticas
1. Ao auditar apps, separe o que o código prova (capacidade e destinos) do que só captura de tráfego provaria (bytes exatos). [A]
2. Fluxo com agente: jadx para Java, Ghidra para nativo (via ferramenta como REA), subagentes em paralelo por assunto (identificadores, fingerprint, servidores), sempre devolvendo arquivo e linha da evidência; publique prompts e passos para reprodução. [A]
3. Ao projetar coleta (LGPD art. 6º): colete só o necessário para a finalidade; reenviar identificadores a cada hora e sondas de ~90 campos vão além de "assistir vídeo". [A/D]
4. Transparência: dado montado e cifrado em código nativo opaco impede o titular de saber o que é coletado. Documente a coleta. [A/D]
5. Direito de eliminação (art. 18): identificador que sobrevive a limpar dados/reinstalar e pode ser reemitido pelo servidor esvazia esse direito. Evite IDs persistentes não reiniciáveis para fins de perfil. [A/D]
6. Não dê ao usuário brasileiro proteção inferior à do europeu se a lei local tem o mesmo espírito (LGPD ~ GDPR). [A]
7. Proteção de menores que depende só de o app saber a idade é frágil; ECA Digital exige verificação confiável, vínculo com responsável para menores de 16 e proibição de anúncio direcionado a crianças. [A]
8. Para bloquear telemetria de um app que tem resolvedor DNS próprio e IPs fixos, DNS (NextDNS, Pi-hole) não basta; precisa regra de firewall no roteador, e ainda assim só reduz. [A]
9. Modificar/reempacotar não funciona quando o fingerprint é também o assinador das requisições e a assinatura do APK entra na verificação; falsificar dados joga você no balde de "aparelho adulterado". [A]
10. Proteção prática do usuário: isolar o app num celular secundário (sem chip, sem login pessoal, sem permissões, ID de anúncio apagado) ou num perfil separado (Espaço Privado no Android 15+, Shelter, Island), sabendo que o hardware continua o mesmo. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| TikTok não é spyware do resto do celular | Sem acessibilidade, SMS, lista de apps, IMEI/MAC | nov/2026 | Sim, para a versão analisada |
| Fingerprint persistente e opaco é o ponto central | Não dá para auditar, apagar nem recomeçar | 2026 | Sim |
| Brasil é o usuário menos protegido | Modo 603 (padrão) × 503 (compliance EUA/UE); zero "LGPD" no código | 2026 | Sim, com ressalva de análise estática |
| TikTok deve se adequar ou não poder operar no Brasil | Fez para EUA e UE quando obrigado | 2026 | Opinião dele |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| REA (ferramenta de engenharia reversa com IA do autor) + Ghidra | Decompilar nativo com agente | Auditoria de binários | — | — | Atual |
| jadx | Descompilar Android | Análise estática | — | Todos | Atual |
| Agentes e subagentes de IA | Varredura paralela com evidências | Bases de código enormes | Sem exigir arquivo/linha | — | Atual |
| NextDNS, Pi-hole, AdGuard | Bloqueio por DNS | Rastreadores comuns | Apps com DNS próprio | Rede | Atual |
| Android Private Space, Shelter, Island | Perfil isolado | Apps invasivos | — | Android 15+ / Android | Atual |
| Play Integrity / atestação de hardware | Provar autenticidade do aparelho | Antifraude | — | Android | Atual |

## Receitas e comandos
- Plano de isolamento: aparelho ou perfil dedicado → sem chip (ou só Wi-Fi) → sem login pessoal (e-mail exclusivo, nada de Google/Facebook/telefone) → negar todas as permissões → apagar ID de publicidade → bloqueio em camadas no DNS + regras de firewall do roteador (relatório 14 do repositório tiktok_analysis). [A]

## Como o Akita decidiria (heurísticas)
- Se o PM quiser identificar dispositivos para antifraude, ele exigiria finalidade clara, minimização, transparência e possibilidade de eliminação, e trataria todos os usuários com o padrão mais protetivo. [D]
- Se o PM pedir "bloqueia o rastreamento do app X", ele explicaria os limites do DNS e proporia isolamento. [A]
- Se o PM pedir auditoria de um app, ele usaria agente com subagentes e exigiria evidência por arquivo e linha. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** método reprodutível, honestidade sobre limites, mapeamento técnico-legal útil.
- **Concordo em parte:** "infração" só a ANPD e a Justiça decidem; o post mostra conflitos com princípios, como ele próprio ressalva.
- **Tensão com o post de 13/08/2026:** lá ele critica a ANPD por usar a ECA Digital contra o Discord (risco à criptografia e à privacidade); aqui defende que a mesma lei e a mesma agência imponham adequação ao TikTok. Coerência possível: ele apoia minimização e proteção de dados e é contra obrigações que forcem vigilância de conteúdo. [D]
- **Discordo / alternativa:** nada de fundo.

## Termos explicados para o PM
- **ANDROID_ID:** identificador do Android por app e perfil, que só muda com reset de fábrica ou outro perfil.
- **Atestação de hardware:** prova assinada pelo chip de segurança de que o aparelho é genuíno.
- **Fingerprint:** combinação de sinais que identifica o aparelho sem você autorizar.
- **Resolvedor DNS próprio:** o app descobre endereços sozinho, ignorando o DNS da sua rede.
- **Transferência internacional (LGPD art. 33):** envio de dados pessoais para fora do Brasil, com regras próprias.
- **Perfil isolado:** "segundo celular" dentro do mesmo aparelho, com apps e IDs separados.

## Ligações
- Fiz o Fable 5 analisar código do TikTok, Clash of Kings e Gov.br: https://akitaonrails.com/2026/07/08/fable-5-analisar-codigo-tiktok-clash-of-kings-govbr-fingerprint/
- Entendendo a censura ao Discord e a ECA digital: https://akitaonrails.com/2026/08/13/entendendo-a-censura-ao-discord-e-a-eca-digital/
