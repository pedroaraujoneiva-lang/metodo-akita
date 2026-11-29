# O que significa o Paper do Google sobre Vulnerabilidade Quântica

- **Fonte:** https://akitaonrails.com/2026/08/16/o-que-significa-o-paper-do-google-sobre-vulnerabilidade-quantica/
- **Data:** 16/08/2026 · **Tipo:** ensaio (análise de paper)
- **Situação em 2026:** Atual · análise de agosto de 2026; vários fatos citados (paper de março de 2026, falha da prova ZK, reprodução de junho) são posteriores ao que eu sei com segurança e valem como relato dele.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O paper do Google é sério e mostra que quebrar a curva do Bitcoin/Ethereum caiu para menos de 500 mil qubits físicos, mas isso mede o tamanho da máquina, não a data; o risco real é para chaves públicas expostas, e a resposta certa é higiene de chaves agora e migração pós-quântica em camadas, sem pânico nem desprezo.

## Quando a LLM deve consultar este cartão
- Avaliar riscos de longo prazo de criptografia num sistema (assinaturas, chaves, dados que precisam ficar secretos por anos).
- Planejar migração pós-quântica (o teorema de Mosca: data da máquina − tempo da migração).
- Orientar sobre carteiras de cripto (reuso de endereço, xpub, tipos de endereço).
- Ler um paper ou manchete técnica com calibragem (valor em risco vs perda esperada, cenário condicional vs data).
- Usar várias LLMs para criticar um documento e depois conferir em fontes externas (método que ele usa).

## Regras práticas
1. Leia o paper na fonte antes de opinar; manchete não é paper. [A]
2. Separe "o que a matemática permite" de "quando o hardware existe": estimativa de recurso não é cronograma. [A]
3. Separe "valor em risco" de "perda esperada": o primeiro mede dependência de criptografia frágil e é muito maior que o que um atacante consegue roubar. [A]
4. Desconfie de premissas empilhadas: cada uma razoável sozinha, a cadeia inteira junta ninguém demonstrou. [A]
5. Prova que depende de software (verificador, parser, compilador) só é tão confiável quanto esse software; reprodução aberta e independente vale mais. [A]
6. Considere conflitos de interesse dos autores sem descartar a competência deles. [A]
7. Use o teorema de Mosca: se migrar leva anos e a ameaça pode chegar em 5-10 anos, comece agora, com calma. [A]
8. Migração pós-quântica em camadas: primeiro o barato (acabar com reuso de chave, minimizar exposição de chave pública), depois assinaturas híbridas (clássica + pós-quântica), sem trocar tudo às cegas. [A]
9. Criptografia pós-quântica é nova e menos testada; trocar sem cuidado cria bugs novos. [A]
10. Para cripto pessoal: um endereço por recebimento, reservas em endereços que escondem a chave atrás de hash e dos quais nunca se gastou (`bc1q`), não espalhar o xpub, migrar quando surgirem carteiras pós-quânticas. Passphrase mais forte não protege contra quântico (protege contra ataque clássico à seed). [A]
11. Seed mal gerada (RNG fraco) é outro problema, clássico; não misture com o quântico. [A]
12. Quando várias LLMs diferentes apontam o mesmo problema num texto, ele provavelmente existe; mesmo assim, confirme em fonte externa. [A]
13. Separe ciência de política: decidir o destino de moedas perdidas é questão jurídica, não técnica. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| O paper é crível | Autores de ponta, trajetória histórica de queda de custo, reprodução aberta independente | Ago/2026 | Relato dele; não consigo confirmar o paper (posterior a jun/2026) [C] |
| Mineração (PoW) não corre risco | Grover tem ganho pequeno e não paraleliza | 2026 | Sim (consenso) |
| Ethereum é mais exposto que Bitcoin | Modelo de contas expõe chave; BLS e KZG no consenso | 2026 | Sim |
| Hardware do tamanho certo, pelos roteiros, por volta de 2033 (IBM Blue Jay) | 12 qubits lógicos hoje vs >1.200 necessários | 2026 | Roteiros escorregam, como ele diz |
| Sua aposta: prazo pelo menos uma ordem de grandeza maior que os roteiros | Sincronizar milhares de qubits lógicos é não linear | 2026 | Opinião declarada dele |
| A parte de política sobre moedas perdidas é a mais fraca do paper | Opinião política vestida de técnica | 2026 | Opinião |
| Nem "acabou" nem "é FUD": a resposta mora no meio | Gestão de risco assimétrico | 2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| secp256k1 / ECDSA / Schnorr | Assinaturas do Bitcoin e contas do Ethereum | — | Longo prazo sem plano de migração | — | Atual, vulnerável a Shor no futuro |
| Endereços P2PK, P2WPKH (`bc1q`), P2TR/Taproot (`bc1p`) | Tipos de endereço Bitcoin | `bc1q` sem reuso para reserva | P2PK e Taproot para reserva parada | — | Atual |
| BIP-360 (P2MR) | Remover exposição de chave do Taproot | — | — | Bitcoin | Proposta |
| Provas de conhecimento zero (zk-SNARKs, bulletproofs, zk-rollups) | Provar sem revelar | Privacidade, escalabilidade | Confiar sem auditar o verificador | — | Atual |
| NIST PQC: ML-DSA (Dilithium), Falcon, SPHINCS+ | Assinaturas pós-quânticas | Migração, híbridos | Troca às cegas | — | ML-DSA e SLH-DSA padronizados em 2024; Falcon (FN-DSA) ainda em finalização no que sei [C] |
| Assinaturas híbridas | Proteção clássica + pós-quântica | Transição | — | — | Atual |
| EIP-7932, abstração de conta | PQC no Ethereum | — | — | Ethereum | Proposta/discussão |
| Google Willow, Quantinuum, IBM Starling/Blue Jay, USTC Zuchongzhi 3.2, Microsoft Majorana 2 | Hardware quântico | Pesquisa | — | — | Experimental |
| GLM 5.3, Kimi K3, ChatGPT (GPT 5.6) | LLMs que ele usou para criticar o paper | Revisão cruzada de documentos | Como fonte final sem conferir | — | Modelos de 2026 (não consigo confirmar versões) [C] |
| BigQuery | Consultas públicas na blockchain | Dados de exposição | — | Google Cloud | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM perguntar "a criptografia do nosso sistema está em risco quântico?", ele separaria o teórico do prático e aplicaria Mosca: quanto tempo a migração leva e por quantos anos o dado precisa ficar seguro. [A/D]
- Se o PM pedir migração imediata e total para pós-quântico, ele recomendaria camadas e híbridos, não troca radical. [A]
- Se o PM perguntar como proteger cripto pessoal, não reusar endereço; passphrase não resolve isso. [A]
- Se o PM trouxer um paper complexo, ele leria, pediria crítica a várias LLMs e confirmaria pontos fortes e fracos em fontes externas. [A]
- Se uma manchete disser "trilhões em risco", ele perguntaria qual é a perda esperada, não o valor exposto. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a moldura (máquina ≠ data, valor em risco ≠ perda, Mosca, camadas, mineração segura). É uma leitura de risco madura.
- **Complemento importante [C]:** o post foca em assinaturas (cripto). Para sistemas comuns, o risco mais urgente é "colher agora, decifrar depois": tráfego TLS gravado hoje pode ser lido quando a máquina existir. Por isso navegadores e servidores já usam troca de chaves híbrida com ML-KEM (X25519MLKEM768). Para o PM: manter servidores e bibliotecas TLS atualizados resolve a maior parte.
- **Concordo em parte:** a aposta pessoal de "uma ordem de grandeza a mais" no prazo. É opinião declarada; o consenso de especialistas que ele mesmo cita é mais curto. Para planejar, use os roteiros, não a aposta.
- **Limite:** não consigo confirmar o paper (arXiv 2603.28846), a falha encontrada pela Trail of Bits nem a reprodução de Schrottenloher; trate números como relato do Akita.

## Termos explicados para o PM
- **Chave pública / privada:** o "cadeado" que todos veem e a "chave" que só você tem.
- **Shor:** algoritmo quântico que calcularia a chave privada a partir da pública.
- **Qubit físico vs lógico:** o hardware ruidoso vs o qubit corrigido, montado com centenas ou milhares de físicos.
- **CRQC:** computador quântico capaz de quebrar criptografia de verdade.
- **Prova de conhecimento zero:** provar que sabe algo sem mostrar o que é.
- **Mempool:** "sala de espera" das transações antes de entrarem num bloco.
- **Ataque no gasto / em repouso:** quebrar a chave durante a transação (corrida de minutos) / quebrar uma chave já exposta com calma.
- **xpub:** chave pública mestra que gera todos os endereços da carteira.
- **Teorema de Mosca:** se o tempo para migrar + o tempo que o dado precisa ficar seguro passa da data da ameaça, você já está atrasado.
- **Criptografia pós-quântica (PQC):** algoritmos que resistem a computadores quânticos.
- **Assinatura híbrida:** usar a clássica e a pós-quântica juntas.

## Ligações
- Notícias Quânticas: Majorana 2 e entendendo Shor (jul/2026): https://akitaonrails.com/2026/07/12/noticias-quanticas-majorana-2-e-entendendo-shor/
- Explorando o problema escandaloso do RNG da Coinkite (ago/2026, citado): https://akitaonrails.com/2026/08/01/explorando-o-problema-escandaloso-do-rng-da-coinkite/
- [Akitando] #122 - Detecção e Correção de Erros (hashes): https://akitaonrails.com/2022/07/13/akitando-122-detecao-e-correcao-de-erros-introducao-a-redes-parte-2/
