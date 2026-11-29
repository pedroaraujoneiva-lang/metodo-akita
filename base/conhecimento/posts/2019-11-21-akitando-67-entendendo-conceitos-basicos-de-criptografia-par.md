# [Akitando] #67 - Entendendo Conceitos Básicos de CRIPTOGRAFIA | Parte 1/2

- **Fonte:** https://akitaonrails.com/2019/11/21/akitando-67-entendendo-conceitos-basicos-de-criptografia-parte-1-2/ · vídeo https://www.youtube.com/watch?v=CcU5Kc_FN_4
- **Data:** 21/11/2019 · **Tipo:** transcrição Akitando #67
- **Situação em 2026:** Atemporal · cifras de substituição, Enigma, DES → AES, hashes (MD5/SHA-1 inseguros, SHA-2/SHA-3), colisões, ataque de extensão de comprimento e HMAC continuam a base.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Criptografia simétrica (AES) é reversível com uma chave; hash é função de mão única com saída de tamanho fixo; senha nunca se guarda aberta nem cifrada, e segurança não se improvisa: use os mecanismos do framework e algoritmos padronizados, porque a força vem de como o algoritmo é construído, não só do tamanho da chave.

## Quando a LLM deve consultar este cartão
- Guardar senhas, tokens, chaves de API.
- Gerar links assinados/temporários (download privado), verificar integridade de arquivos.
- Escolher algoritmo de cifra ou hash.
- O PM sugere "fazer o SQL na mão para ficar mais rápido" ou desligar proteções do framework.

## Regras práticas
1. Não abra mão das proteções do framework (ORM contra SQL injection, CSRF, XSS) por promessa de performance. [A]
2. Nunca guarde senha em texto aberto; também não a cifre com chave reversível (se a chave vazar, todas as senhas vazam). [A] Use função de hash própria para senha com salt e custo (bcrypt, scrypt, Argon2). [C, detalhado na Parte 2]
3. Não invente criptografia nem hash "caseiro" (ex.: XOR); use bibliotecas e algoritmos padronizados. [A]
4. Para cifrar dados, use AES (128/256) — rápido com instruções de hardware e considerado seguro. [A] Prefira modos autenticados (AES-GCM) via biblioteca de alto nível. [C]
5. MD5 e SHA-1 são inseguros contra colisão; use SHA-2 ou SHA-3. [A]
6. Para assinar/autenticar mensagens com segredo (links de download, webhooks), use HMAC, não `hash(segredo + mensagem)`, que é vulnerável a extensão de comprimento. [A]
7. Hash pode colidir (paradoxo do aniversário); não trate hash como identificador garantidamente único. [A] Na prática, colisão acidental de SHA-256 é desprezível; o cuidado é com algoritmos fracos e entradas controladas por atacante. [C]
8. Cifra boa não deixa padrão do texto original aparecer no cifrado (confusão e difusão de Shannon); o Enigma caiu por padrões previsíveis ("Wetterbericht"). [A]
9. Atacantes reais usam dicionários e rainbow tables, não força bruta pura. [A]
10. UUID, hash MD5 e IPv6 têm "cara" parecida (128 bits em hexadecimal), mas são coisas diferentes. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| A maioria dos programadores não pensa em segurança nem o mínimo | Experiência | 2019 | Sim |
| Qualidade = funcionar + performance + escala + segurança + manutenção, com trocas | Não existe almoço grátis | — | Sim |
| AES-256 é "literalmente inquebrável" na prática | Espaço de 2^256 | 2019 | Sim, salvo erro de implementação |
| DES de 56 bits já foi quebrado (FPGA em ~26 h, 2012) | Espaço pequeno | — | Sim; não use DES/3DES [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| AES (Rijndael) | Cifra simétrica | Dados em repouso/trânsito | — | Qualquer (AES-NI em CPUs) | Atual |
| DES / 3DES | Cifra antiga | — | Sempre | — | Obsoletos |
| MD5, SHA-1 | Hash | Checksum não adversarial | Segurança | — | Inseguros |
| SHA-2, SHA-3 (Keccak) | Hash seguro | Integridade, assinaturas | Senhas | — | Atuais |
| HMAC | Autenticação de mensagem com segredo | Links assinados, webhooks, APIs | — | — | Atual |
| ORM (ActiveRecord, Django ORM, Eloquent) | Acesso a dados com sanitização | Sempre | — | — | Atuais |

## Receitas e comandos
Link de download assinado [C]:
```ruby
sig = OpenSSL::HMAC.hexdigest("SHA256", ENV.fetch("DOWNLOAD_SECRET"), "#{arquivo}|#{expira_em}")
# validar com comparação em tempo constante: ActiveSupport::SecurityUtils.secure_compare
```
No Rails, prefira `ActiveStorage` com URLs assinadas ou `MessageVerifier`. [C]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir para "guardar a senha cifrada para poder recuperar", ele recusaria: senha não se recupera, se redefine. [D]
- Se a LLM escrever SQL concatenando parâmetros, ele exigiria o ORM ou parâmetros vinculados. [A]
- Se o PM quiser link privado de download, ele usaria HMAC/URL assinada com expiração. [A + C expiração]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** não improvisar; usar o framework; AES e SHA-2/3; HMAC.
- **Concordo em parte:** "hash não serve como ID": com SHA-256 e entradas não adversariais, sistemas como git usam hash como ID com segurança prática. [C]
- **Discordo / alternativa:** nada central.

## Correções
| No original | Correto |
|---|---|
| Caesar com shift 2: "toda letra C vira um F" | C vira E [C] |
| "Hail Hitler" | "Heil Hitler" [C] |
| MD5 processa blocos de 128 bits; SHA-1 de 160 bits | Ambos processam blocos de 512 bits; a **saída** é 128 (MD5) e 160 bits (SHA-1) [C] |
| Saída do hash com "distribuição normal" | O desejável é distribuição **uniforme** [C] |
| HMAC = hash do segredo + hash da mensagem, duas vezes | HMAC = H((K ⊕ opad) ‖ H((K ⊕ ipad) ‖ m)); use a função pronta da biblioteca [C] |
| SHA-2 resolve extensão de comprimento | SHA-256/512 também são vulneráveis a extensão de comprimento; HMAC (ou SHA-3) evita [C] |

## Termos explicados para o PM
- **Criptografia simétrica:** a mesma chave tranca e destranca.
- **Hash:** impressão digital de tamanho fixo; não dá para voltar ao original.
- **Colisão:** dois conteúdos diferentes com o mesmo hash.
- **Salt:** valor aleatório misturado à senha antes do hash para impedir tabelas prontas.
- **HMAC:** "carimbo" que prova que a mensagem veio de quem tem o segredo e não foi alterada.
- **Rainbow table:** tabela pré-calculada de hashes de senhas comuns.

## Ligações
- Akitando #68 - Criptografia (Parte 2): https://akitaonrails.com/2019/11/26/akitando-68-entendendo-conceitos-basicos-de-criptografia-parte-2-2/
- Akitando #66 - Entendendo Supremacia Quântica: https://akitaonrails.com/2019/11/06/akitando-66-entendendo-supremacia-quantica/
- Por que Testar? (funções de mão única): https://akitaonrails.com/2007/08/25/por-que-testar/
