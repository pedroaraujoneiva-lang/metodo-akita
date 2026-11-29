# [Criptografia] Não use TripleDES/ECB - e uma curiosidade sobre Cipher Key do .Net

- **Fonte:** https://akitaonrails.com/2014/01/13/criptografia-nao-use-tripledes-ecb-e-uma-curiosidade-sobre-cipher-key-do-net/
- **Data:** 13/01/2014 · **Tipo:** tutorial / alerta de segurança
- **Situação em 2026:** Atual · as recomendações (não usar 3DES/ECB, não usar MD5/SHA1 para senha, entender o que copia) valem e ficaram mais fortes: 3DES foi descontinuado pelo NIST (uso proibido após 2023); hoje prefira AES-GCM (cifra autenticada) e Argon2id/bcrypt para senhas.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Criptografado não é seguro: código copiado de tutorial com TripleDES em modo ECB e chave derivada de MD5 é fraco; use AES com modo adequado, IV aleatório e hash lento para senhas — e, ao integrar, replique exatamente as particularidades da outra implementação.

## Quando a LLM deve consultar este cartão
- Criptografar dados ou integrar com sistema que criptografa.
- Armazenar senhas.
- Copiar código de criptografia da internet.

## Regras práticas
1. Não use TripleDES; prefira AES. [A] Em 2026: AES-256-GCM ou ChaCha20-Poly1305 (autenticadas). [C]
2. Nunca use modo ECB: mesmo dado e mesma chave geram a mesma saída, revelando padrões. [A]
3. Em modos com IV (CBC etc.), gere um IV aleatório novo a cada criptografia; nunca reutilize. [A]
4. Não derive chave de senha com MD5; não guarde senhas com MD5/SHA1. Use algoritmo lento: bcrypt. [A] Hoje também Argon2id. [C]
5. MD5/SHA são aceitáveis para checar integridade de download, não para segredos. [A] (Para integridade contra adulteração, prefira SHA-256.) [C]
6. Entenda o que está copiando; tutoriais simplificam e omitem implicações de segurança. [A]
7. Ao integrar entre linguagens, detalhes de implementação mudam o resultado (ex.: .NET completa chave de 16 bytes repetindo os 8 primeiros; Ruby/OpenSSL recusa). Teste com vetores conhecidos. [A]
8. Não guarde chave fixa no código (o exemplo usa "abc123"). [D]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Grandes empresas usam código assim em sistemas com milhões de usuários | Viu na prática | 2014 | Infelizmente sim [C] |
| Não é especialista em segurança | Humildade | 2014 | — |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| TripleDES (3DES) | Cifra antiga | Só para interoperar com legado | Sempre em projeto novo | — | Obsoleto [C] |
| AES (Rijndael) | Cifra moderna | Sempre | Modo ECB | — | Atual |
| bcrypt / Argon2id | Hash de senha | Sempre para senhas | — | — | Atuais |
| MD5 / SHA1 | Digest rápido | Checksums não críticos | Senhas, assinaturas | — | Inseguros para segurança |
| OpenSSL (Ruby) | Criptografia | Integrações | — | Ruby | Atual |

## Receitas e comandos
```ruby
# compatibilidade com o legado .NET (3DES-ECB, chave MD5 de 16 bytes estendida para 24)
digest = Digest::MD5.digest(passphrase)
cipher = OpenSSL::Cipher.new('des-ede3'); cipher.encrypt
cipher.key = digest + digest[0..7]
Base64.encode64(cipher.update(message) + cipher.final)
# projeto novo [C]: OpenSSL::Cipher.new('aes-256-gcm') com iv = cipher.random_iv e auth_tag
```

## Como o Akita decidiria (heurísticas)
- Se o PM precisar integrar com um parceiro que usa cripto fraca, ele replicaria para funcionar, mas registraria o risco e proporia migrar para algo moderno. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** integralmente.
- **Complemento:** CBC sem autenticação (MAC) também é vulnerável (padding oracle); prefira modos autenticados. Em Rails, use `ActiveRecord::Encryption` e `has_secure_password`. [C]

## Correções
| No original | Correto |
|---|---|
| ECB "impede o uso de ataques baseados em dicionários e rainbow tables" | O sentido é o oposto: ECB **facilita** esses ataques; IV aleatório é que os dificulta [D] |
| Rainbow tables ligadas a ECB | Rainbow tables são ataque a hashes de senha, não a cifras; a analogia é com o "salt" [C] |

## Termos explicados para o PM
- **Criptografia simétrica:** a mesma chave tranca e destranca.
- **Modo ECB vs CBC/GCM:** maneiras de aplicar a cifra a vários blocos; ECB vaza padrões.
- **IV:** valor aleatório que faz a mesma mensagem virar textos cifrados diferentes.
- **Hash lento (bcrypt):** transforma senha em código de forma propositalmente demorada, dificultando força bruta.

## Ligações
- Segurança em Rails — https://akitaonrails.com/2014/05/22/seguranca-em-rails/
- [Small Bite] Session Injection Challenge — https://akitaonrails.com/2014/08/28/small-bite-session-injection-challenge/
