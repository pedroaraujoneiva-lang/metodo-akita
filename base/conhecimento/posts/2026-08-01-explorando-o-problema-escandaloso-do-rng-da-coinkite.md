# Explorando o problema escandaloso do RNG da Coinkite

- **Fonte:** https://akitaonrails.com/2026/08/01/explorando-o-problema-escandaloso-do-rng-da-coinkite/
- **Data:** 01/08/2026 · **Tipo:** post (análise técnica didática)
- **Situação em 2026:** Atual · continuação do alerta de 31/07/2026; números do roubo e investigação estavam em andamento na data.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Do lado do atacante, o roubo das ColdCards é só força bruta num espaço pequeno: reproduzir o PRNG (Yasmarang) a partir de UID + timers, derivar mnemonic → seed → endereços, usar a blockchain pública como oráculo para achar quais têm saldo, e assinar; os commits que introduziram o bug foram empurrados sem pull request ou mergeados com zero revisões.

## Quando a LLM deve consultar este cartão
- Explicar por que "parecer aleatório" não é ser aleatório.
- Revisar código que gera segredos a partir de dados de hardware, tempo ou IDs.
- Definir política de revisão obrigatória para mudanças críticas.
- Dimensionar quantos bits de segurança um segredo precisa.
- Usar LLMs para código de segurança (e lidar com recusas).

## Regras práticas
1. Segredo derivado de identificadores fixos (número de série, UID) e relógios não tem entropia: o atacante enumera. [A]
2. XOR de dois geradores previsíveis continua previsível; hash de entrada previsível continua enumerável. [A]
3. Ordem de grandeza: a 1 bilhão de tentativas/s, 40 bits caem em ~18 min, 72 bits levam ~150 mil anos, 128 bits são inviáveis. Use pelo menos 128 bits para segredos de longo prazo. [A]
4. Qualquer dado publicamente verificável (blockchain, hash público, endpoint que responde "existe/não existe") vira oráculo para confirmar palpites; considere isso no modelo de ameaça. [A/D]
5. Mudanças no caminho crítico (geração de chaves) exigem pull request com revisão real; commit direto de 120 arquivos ou PR com zero reviews é falha de processo. [A]
6. Teste que prova de onde vem a entropia teria pego o bug; o TRNG correto existia no binário, mas o símbolo errado foi ligado. [A]
7. Ao publicar código de exploração didático, avise que usá-lo contra terceiros é crime e restrinja o exemplo. [A]
8. Rastrear um ladrão de cripto ≠ recuperar os fundos; a janela de recuperação existe enquanto o dinheiro não passa por mixers/trocas. [A]
9. Defesa do usuário: mover para semente nova com entropia independente e testar restauração. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Não é ataque ao Bitcoin, à curva ou ao SHA-256; é ataque à entropia | O protocolo aceitou assinaturas válidas | 2026 | Sim |
| Claude e GPT recusaram gerar o exemplo; Kimi K3 gerou | Recusas por risco de uso malicioso, mesmo com fim didático | 2026 | Fato relatado; mostra que modelos diferem em recusas [D] |
| Operação competente no ataque, amadora na fuga | Fundos parados, sem mixer | ago/2026 | Situação da data |
| "Não confie em ninguém, nem neste artigo. Verifique." | — | 2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| embit (Python) | BIP39/BIP32/endereços | Estudo, ferramentas próprias | — | Python | Atual |
| bitcoinlib | Montar e assinar transações | Estudo | — | Python | Atual |
| mempool.space (API) | Consultar UTXOs/histórico | Verificar endereços | Como oráculo de força bruta (lento; atacante real usa conjunto UTXO local) [C] | Web | Atual |
| Yasmarang (MicroPython) | PRNG não criptográfico | Nunca para segredos | Sempre em cripto | Embarcado | — |
| Kimi K3, Claude, GPT | LLMs | Geração de exemplos | — | — | Atual |
| CoinJoin (Wasabi), Whirlpool (Samourai), mixers | Anonimização | — | — | — | Samourai foi fechado em 2024 e o coordenador do Wasabi também encerrou; conferir [C] |

## Receitas e comandos
- Fluxo do ataque (conceitual): reproduzir RNG → enumerar estados (UID, SysTick, RTC, reseed) → mnemonic → seed → endereços `m/84'/0'/0'/{0,1}/i` → checar saldo → derivar WIF → assinar e transmitir. [A]
- Lição de teste (complemento): gerar várias carteiras em aparelhos de teste e verificar que as entropias não se repetem nem dependem só de UID/tempo; checar no binário qual função de RNG é chamada. [C]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir código que gera senhas/convites/tokens, ele recusaria qualquer derivação de ID, hora ou contador e usaria CSPRNG da plataforma. [D]
- Se uma mudança mexer na geração de segredos, ele exigiria PR revisado e teste específico. [A]
- Se uma LLM recusar código de segurança legítimo, ele tentaria outro modelo e manteria avisos de uso responsável. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** explicação clara, números de bits corretos, foco no processo (revisão e testes).
- **Concordo em parte:** os dados de alguns sites citados foram compilados por agentes de IA sem revisão humana, como o próprio autor avisa; trate como indícios verificáveis na blockchain, não como conclusões.
- **Discordo / alternativa:** a estimativa "1 milhão de candidatos/s incluindo consulta ao explorer" mistura coisas: consultar uma API por candidato é ordens de grandeza mais lento; um atacante real compara contra o conjunto de UTXOs/endereços baixado localmente.

## Correções
| No original | Correto |
|---|---|
| Samourai "chegou a oferecer" Whirlpool, citado entre ferramentas de CoinJoin | Correto que foi passado: o Samourai foi derrubado em abr/2024; o coordenador zkSNACKs do Wasabi também encerrou em 2024 (há coordenadores de terceiros). Conferir estado atual |

## Termos explicados para o PM
- **PRNG:** gerador de números que parece aleatório mas é uma fórmula; se o começo é conhecido, tudo é conhecido.
- **UID / SysTick / RTC:** número de série do chip / contador interno / relógio, usados erroneamente como "aleatoriedade".
- **Oráculo:** fonte que confirma se um palpite está certo.
- **WIF:** formato de texto de uma chave privada Bitcoin.
- **UTXO:** "moeda" não gasta registrada na blockchain.
- **Mixer / CoinJoin:** serviços que embaralham transações para esconder a origem.

## Ligações
- URGENTE - Se você guarda Bitcoins em ColdCard: MOVA TUDO: https://akitaonrails.com/2026/07/31/urgente-se-voce-guarda-bitcoins-em-coldcard-mova-tudo/
- [Akitando] #147 - Criptografia na Prática: https://akitaonrails.com/2023/11/10/akitando-147-criptografia-na-pratica-certificados-bittorrent-git-bitcoin/
