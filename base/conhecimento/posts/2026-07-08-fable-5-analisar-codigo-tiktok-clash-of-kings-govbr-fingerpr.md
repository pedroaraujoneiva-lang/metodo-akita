# Fiz o Fable 5 analisar código do TikTok, Clash of Kings e Gov.br - Entendendo Fingerprint

- **Fonte:** https://akitaonrails.com/2026/07/08/fable-5-analisar-codigo-tiktok-clash-of-kings-govbr-fingerprint/
- **Data:** 08/07/2026 · **Tipo:** post (análise com LLM)
- **Situação em 2026:** Atual · método (análise estática de APK com LLM) e conclusões sobre fingerprint valem; o próprio autor avisa que é panorama, não laudo.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Com uma LLM e ferramentas de descompilação, qualquer dev consegue ler o que um app Android é capaz de coletar; os três casos mostram o espectro do fingerprint (identificador persistente montado de dezenas de sinais): TikTok coleta muito e de forma opaca em código nativo, Clash of Kings guarda um UUID resistente a reset e tem monetização predatória, e o gov.br é bem feito, salvo o Firebase ligado por padrão.

## Quando a LLM deve consultar este cartão
- O PM for incluir SDKs de analytics, anúncios ou crash no app dele.
- Decidir quais permissões e dados pessoais um app deve pedir (LGPD).
- Auditar um app ou biblioteca de terceiros.
- Usar LLM para analisar código grande sem conseguir revisar tudo.
- Explicar ao PM o que é fingerprint e por que importa.

## Regras práticas
1. Trate análises feitas por LLM em código enorme como panorama, não verdade: diga explicitamente o que não foi verificado (fonte do APK, bibliotecas nativas não abertas, profundidade real da análise). [A]
2. Análise estática mostra o que o app é capaz de fazer; só captura de tráfego ao vivo (aparelho rooteado + proxy MITM) mostra o que de fato sai. Não confunda os dois. [A]
3. Para APK: descompacte, use jadx nos `.dex`; Flutter → Blutter; Cocos2d-x → scripts Lua muitas vezes em texto puro; código nativo `.so` → pelo menos `strings`. [A]
4. Busca por palavras-chave gera falsos alarmes ("keylog" era log de TLS, "screenshot" era player); confirme o contexto antes de concluir. [A]
5. Ao construir apps, imite o gov.br: tráfego só para domínios próprios, certificate pinning, credenciais no KeyStore, sem trackers comerciais de anúncio. [A] E desligue a coleta padrão do Firebase/Analytics se não precisar; não declare permissão de ad-id à toa. [D]
6. Evite identificadores que sobrevivem a reinstalação/reset (UUID gravado em vários lugares); isso é o "produto" do rastreamento. [A/D]
7. Cada SDK de atribuição/anúncio extra é mais um terceiro recebendo dados; empilhar vários (como o TikTok faz) multiplica a exposição. [A]
8. Como usuário: negue GPS e contatos quando não necessários, resete ou exclua o ID de publicidade, desconfie de "encontrar amigos", prefira a versão web com bloqueador. [A]
9. Publique a análise com passo a passo para outros reproduzirem. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| TikTok não é malware disfarçado, mas coleta grau industrial e opaca | Hosts conhecidos; fingerprint em `libmetasec_ov.so` | 2026 | Sim, como leitura cautelosa |
| Clash of Kings: privacidade decente, monetização predatória (loot boxes, FOMO, VIP) | Scripts Lua lidos | 2026 | Sim |
| Gov.br é exemplo de como fazer direito | Pinning, KeyStore, ICP-Brasil, sem trackers | 2026 | Sim, com ressalva do Firebase |
| "Se é de graça, você é o produto", e o produto é montado por vários parceiros | Cinco a sete SDKs por app | 2026 | Sim |
| Decisão consciente é aceitável: usar TikTok sabendo o preço | Trade-off informado | 2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Claude Fable 5 (LLM) | Ler e resumir código descompilado | Panorama de código grande | Como laudo definitivo | — | Atual |
| jadx, Blutter, `strings` | Descompilar Android/Flutter, inspecionar binários | Análise estática | — | Todos | Atual |
| APKPure | Baixar APKs | Estudo | Quando precisa garantir autenticidade (use Play Store/fonte oficial) | — | Atual |
| Firebase, Adjust, AppsFlyer, Branch, Facebook SDK, AdMob, Tencent Bugly, ThreatMetrix | SDKs comuns de analytics/anúncio/antifraude | Só o necessário | Empilhar vários | Android | Atuais |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser "pôr analytics", ele escolheria o mínimo necessário, sem trackers de anúncio, e desligaria coleta padrão. [D]
- Se o PM pedir uma auditoria de app, ele faria análise estática com LLM e deixaria claras as limitações, propondo captura de tráfego se precisar de certeza. [A]
- Se a LLM encontrar algo "assustador" por palavra-chave, ele exigiria confirmação no contexto. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** honestidade sobre limitações, distinção estático × dinâmico, gov.br como referência.
- **Concordo em parte:** usar APK de loja alternativa contamina a conclusão; para análises publicadas, o ideal é extrair o APK da Play Store do próprio aparelho.
- **Discordo / alternativa:** nada de fundo. Para apps do PM, fingerprint também tem implicações na LGPD (dado pessoal se identifica a pessoa); consulte o cartão do TikTok/LGPD de nov/2026.

## Termos explicados para o PM
- **Fingerprint do dispositivo:** combinação de características do aparelho que vira um "número de série" implícito.
- **Análise estática:** ler o código sem executar.
- **Código nativo (.so):** parte compilada em C/C++, difícil de ler.
- **Certificate pinning:** o app só aceita o certificado do próprio servidor, dificultando interceptação.
- **SDK de atribuição:** biblioteca que liga "clicou no anúncio" a "instalou o app".
- **ID de publicidade:** identificador de anúncios que o usuário pode resetar.

## Ligações
- TikTok tecnicamente não se enquadra nas leis Brasileiras (LGPD/Felca): https://akitaonrails.com/2026/11/04/tiktok-tecnicamente-nao-se-enquadra-nas-leis-brasileiras-lgpd-felca/
- Davi e Golias digital: Entendendo MegaLag vs Honey/Paypal: https://akitaonrails.com/2026/08/12/davi-e-golias-digital-entendendo-megalag-vs-honey-paypal/
