# [Akitando] #68 - Entendendo Conceitos Básicos de CRIPTOGRAFIA | Parte 2/2

- **Fonte:** https://akitaonrails.com/2019/11/26/akitando-68-entendendo-conceitos-basicos-de-criptografia-parte-2-2/ · vídeo https://www.youtube.com/watch?v=HCHqtpipwu4
- **Data:** 26/11/2019 · **Tipo:** transcrição Akitando #68
- **Situação em 2026:** Atemporal · hash de senha com custo (PBKDF2, bcrypt, scrypt, Argon2), Base64 não é criptografia, Diffie-Hellman, RSA, certificados X.509, TLS/SSH, modos de cifra (ECB/CBC/GCM) e curvas elípticas seguem a base; a menção a isogenias supersingulares como futuro pós-quântico envelheceu (o SIKE foi quebrado em 2022).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Senhas se guardam com funções de derivação lentas e caras em memória (Argon2/scrypt/bcrypt), porque GPUs e ASICs geram bilhões de hashes por segundo; para comunicar com segurança, combinam-se assimétrica (RSA/curvas elípticas + certificados assinados por CA) para autenticar, Diffie-Hellman efêmero para combinar a chave, e AES-GCM para cifrar o tráfego.

## Quando a LLM deve consultar este cartão
- Implementar cadastro/login e armazenamento de senhas.
- Configurar HTTPS/TLS, chaves SSH, certificados.
- Escolher modo de cifra ou biblioteca de criptografia.
- Alguém propõe "esconder" dados com Base64.

## Regras práticas
1. Guarde senhas com função de derivação lenta, com salt e fator de custo: Argon2 (preferido) ou scrypt; bcrypt é aceitável e é o padrão de muitos frameworks. Nunca SHA-256/HMAC puro. [A]
2. Aumente o custo com o tempo; ao usuário logar com sucesso, regenere o hash com o custo novo. [A]
3. Parta do princípio de que a senha do usuário é fraca; trocar "a" por "@" não ajuda. [A]
4. Senhas quebradas valem para outros sites (reuso); 2FA no seu site não elimina o dano do vazamento. [A]
5. Base64 é só codificação de binário para texto; nunca é proteção. [A]
6. Disco cifrado: use o do sistema (BitLocker, FileVault, LUKS). [A]
7. Nunca trafegue a chave secreta; use troca de chaves (Diffie-Hellman) autenticada por certificados (X.509 assinados por CA) para evitar man-in-the-middle. [A]
8. Use criptografia assimétrica só para autenticar/combinar chaves; cifre os dados com simétrica (AES), porque RSA é caro. [A]
9. Prefira chaves efêmeras (ECDHE) para ter forward secrecy. [A]
10. Não use modo ECB; prefira AES-GCM (paralelo e autenticado). [A]
11. Para SSH, gere chaves ed25519. [A] `ssh-keygen -t ed25519`; proteja `~/.ssh` com permissões restritas. [A + C comando]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| bcrypt é "melhor que nada"; o mais resistente é Argon2 ou scrypt | Custo de memória contra GPU/ASIC | 2019 | Sim (OWASP recomenda Argon2id) [C] |
| Ele não é a pessoa indicada para as provas matemáticas | Humildade declarada | 2019 | — |
| Curvas elípticas estão sendo cada vez mais adotadas | Bitcoin, iMessage, SSH ed25519, TLS | 2019 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Argon2 / scrypt / bcrypt / PBKDF2 | Hash de senha | Sempre para senhas | Dados que precisam ser lidos de volta | Qualquer | Atuais (Argon2id preferido) |
| Base64 | Codificar binário em texto | Anexos, transporte | Como proteção | Qualquer | Atual |
| BitLocker / FileVault / LUKS | Disco cifrado | Notebooks, servidores | — | Windows / macOS / Linux | Atuais |
| Intel SGX | Enclaves de memória | Casos específicos | — | Intel | Descontinuado em CPUs de consumo; vulnerabilidades conhecidas [C] |
| TLS (ECDHE + AES-GCM + certificados X.509) | HTTPS | Sempre | — | Qualquer | Atual (TLS 1.3) |
| SSH com ed25519 | Acesso remoto | Sempre | Senha por SSH | Linux/macOS/Windows | Atual |
| Let's Encrypt / CAs | Certificados | Sites públicos | — | — | Atual [C] |

## Receitas e comandos
```bash
ssh-keygen -t ed25519 -C "seu-email"   # [C] padrão moderno
```
```ruby
# Rails: has_secure_password usa bcrypt; para Argon2, gem argon2 [C]
```

## Como o Akita decidiria (heurísticas)
- Se a LLM gerar `Digest::SHA256.hexdigest(senha)` para guardar senha, ele trocaria por bcrypt/Argon2. [A]
- Se o PM perguntar se Base64 "protege" um dado, a resposta é não. [A]
- Para comunicação entre serviços, ele usaria TLS padrão, não esquemas próprios. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** custo de memória em hash de senha; híbrido assimétrica + simétrica; GCM; ed25519.
- **Concordo em parte:** a explicação de assinatura RSA "caractere a caractere" é didática, mas real: assina-se o hash da mensagem com padding (PSS). [C]
- **Discordo / alternativa:** em 2026, considere passkeys (WebAuthn) para reduzir dependência de senhas. [C]

## Correções
| No original | Correto |
|---|---|
| "1,3 gigahashes por segundo, ou seja, 1,3 milhões" | 1,3 bilhões de hashes por segundo [C] |
| Prêmio de bloco "uns 12 bitcoins" em nov/2019 | 12,5 BTC (caiu para 6,25 em 2020, 3,125 em 2024) [C] |
| "ECDHE substitui o STS e providencia autenticação" | ECDHE é a troca de chaves efêmera; a autenticação vem das assinaturas com certificado (RSA ou ECDSA/EdDSA) [C] |
| TLS usaria "só um hash simples" porque antecede KDFs | TLS usa função pseudoaleatória (PRF) e, no TLS 1.3, HKDF [C] |
| Isogenias supersingulares como caminho pós-quântico | O SIKE (baseado em isogenias) foi quebrado em 2022; os padrões NIST de 2024 são baseados em reticulados (ML-KEM, ML-DSA) e hash (SLH-DSA) [C] |

## Termos explicados para o PM
- **Função de derivação de chave (KDF):** transforma uma senha numa chave forte, de propósito lenta.
- **Base64:** jeito de escrever bytes como texto; qualquer um decodifica.
- **Diffie-Hellman:** duas partes combinam um segredo sem nunca enviá-lo.
- **Chave pública/privada:** o que uma tranca só a outra abre.
- **Certificado X.509 / CA:** documento que diz "esta chave pública é deste site", assinado por uma autoridade confiável.
- **Forward secrecy:** mesmo que a chave do servidor vaze depois, conversas antigas continuam protegidas.
- **ECB/CBC/GCM:** modos de usar uma cifra de bloco; GCM é o recomendado.

## Ligações
- Akitando #67 - Criptografia (Parte 1): https://akitaonrails.com/2019/11/21/akitando-67-entendendo-conceitos-basicos-de-criptografia-parte-1-2/
- Akitando #66 - Entendendo Supremacia Quântica: https://akitaonrails.com/2019/11/06/akitando-66-entendendo-supremacia-quantica/
- Como o Bitcoin Força Consenso entre os Generais Bizantinos?: https://akitaonrails.com/2017/11/01/como-o-bitcoin-forca-consenso-entre-os-generais-bizantinos/
- Ex Pusher Lite - Parte 1 (secure_compare, JWT): https://akitaonrails.com/2015/12/09/ex-pusher-lite-parte-1-phoenix-channels-e-aplicacoes-rails/
