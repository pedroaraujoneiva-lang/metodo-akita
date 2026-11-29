# [Akitando] #147 - Criptografia na Prática - Certificados, BitTorrent, Git, Bitcoin

- **Fonte:** https://akitaonrails.com/2023/11/10/akitando-147-criptografia-na-pratica-certificados-bittorrent-git-bitcoin/ · vídeo https://www.youtube.com/watch?v=iAA8NrfQtHo
- **Data:** 10/11/2023 · **Tipo:** transcrição Akitando #147 (tutorial)
- **Situação em 2026:** Atemporal nos conceitos (simétrica × assimétrica, certificados e CAs, hash × assinatura, árvores de Merkle) · os comandos OpenSSL são didáticos, não receitas de produção (ver Correções).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Criptografia prática se resume a: chave simétrica (AES) cifra os dados; par de chaves (RSA/ECC) troca essa chave com segurança; certificados assinados por uma autoridade confiável provam de quem é a chave pública; hashes servem de impressão digital; e árvores de Merkle permitem verificar pedaços de dados grandes, base de BitTorrent, Git, ZFS e Bitcoin.

## Quando a LLM deve consultar este cartão
- Configurar HTTPS/TLS e certificados (Let's Encrypt).
- Cifrar arquivos ou dados sensíveis na aplicação.
- Verificar integridade de downloads (checksum, assinatura GPG).
- Explicar ao PM o que é chave pública/privada, certificado, hash, assinatura.
- Entender Git (por que rebase "reescreve a história") e sistemas distribuídos (DHT, Merkle).
- Decidir se a equipe deve implementar criptografia "na mão" (resposta: não).

## Regras práticas
1. Mantenha criptografia de disco ligada (FileVault, BitLocker, LUKS); com AES acelerado por hardware o custo é imperceptível. Para desempenho, troque o SSD, não desligue a criptografia. [A]
2. Não tome decisões de criptografia sem estudar: tutoriais escolhem a opção mais fácil de explicar, que costuma ser a mais insegura. Use bibliotecas e padrões prontos. [A]
3. Se precisar escolher modo do AES, use GCM (autenticado), não ECB nem CBC sem cuidado. [A]
4. Chave privada nunca sai da máquina nem passa pela internet. Se vazar, gere outra e substitua o certificado na hora. [A]
5. Para mandar uma chave simétrica a alguém: ele gera o par de chaves e envia só a pública; você cifra a chave simétrica com ela. [A] Em sistemas reais, use troca de chaves (ECDH) via protocolos prontos (TLS), não um script. [A/C]
6. Confiança exige um terceiro em quem ambos confiam (autoridade certificadora). O navegador confia em certificados assinados por raízes pré-instaladas no sistema ou no navegador. [A]
7. Só confie em máquina que você instalou ou comprou nova em loja; máquina usada não formatada pode ter raízes falsas. Baixe navegadores só do site oficial. [A]
8. Para certificado de site, use Let's Encrypt (certbot); o desafio DNS (registro TXT) prova que você é dono do domínio. [A] Configure renovação automática; certificado manual não renova sozinho. [A]
9. Hash (SHA-256/512) identifica conteúdo: 1 bit diferente muda tudo. Use para conferir downloads (`sha512sum -c`). Não use MD5 nem SHA-1 para assinatura. [A]
10. Checksum baixado junto com o arquivo pode ter sido adulterado junto; prefira assinatura GPG verificada com a chave do projeto importada antes. [A]
11. Para guardar senha, não basta hash: precisa de salt e algoritmo próprio (ver cartão #131). [A]
12. Para verificar pedaços de dados grandes sem baixar tudo, use árvore de Merkle: basta ~log2(n) hashes para provar que um pedaço pertence ao todo. [A]
13. Nunca reescreva o histórico de um branch compartilhado: cada commit carrega o hash do pai, então mudar um commit muda todos os seguintes. [A]
14. Em Git distribuído, cada clone é um backup; um `push --force` errado pode ser desfeito com o clone de um colega. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Para coisas críticas, VeraCrypt com algoritmo escolhido é "exponencialmente" mais seguro | O atacante não sabe o algoritmo | 2023 | Exagero: esconder o algoritmo dá pouco ganho (princípio de Kerckhoffs); AES bem usado já basta [C] |
| JWT deixava o desenvolvedor escolher combinações inseguras | Usabilidade × segurança | crítica antiga dele | Sim; prefira bibliotecas que restringem algoritmos [C] |
| ECC é mais moderna e eficiente que RSA | Chaves menores | 2023 | Sim |
| Computação distribuída (DHT) é fascinante porque ninguém para com uma canetada | Não há ponto único de falha | 2023 | Opinião |
| Blockchain só tem valor porque "rebase" é caríssimo (mineração) | Sem custo, seria um Git | 2023 | Sim, como explicação |
| Todo PC deveria ter chip TPM | Entropia, proteção contra rootkits, BitLocker | 2023 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| OpenSSL (LibreSSL, BoringSSL, NSS) | Biblioteca/CLI de criptografia | Estudo, certificados, testes | Inventar esquema próprio | Todos | Atual |
| AES (CBC, GCM...) | Cifra simétrica | Dados e discos | ECB; CBC sem autenticação | Todos | Atual (GCM preferido) |
| RSA, ECC (ECDH, ECDSA) | Criptografia assimétrica | Troca de chaves, assinatura | RSA < 2048 bits | Todos | Atual; pós-quântico (ML-KEM) começando a entrar no TLS [C] |
| `/dev/random`, rng-tools (`rngd`), TPM | Entropia | Gerar chaves | — | Linux | Atual (kernels modernos já têm boa entropia [C]) |
| certbot / Let's Encrypt | Certificados TLS grátis | Todo site | Desafio manual sem renovação | Linux | Atual |
| `sha512sum`, `sha1sum` | Hash de arquivos | Integridade | SHA-1 para segurança | Linux/macOS | Atual |
| GnuPG (GPG) | Assinaturas e cifra entre pessoas (OpenPGP) | Verificar ISOs e pacotes | — | Todos | Atual |
| BitTorrent (qBittorrent, Transmission), DHT, PEX, magnet | Distribuição P2P de arquivos | ISOs grandes | — | Todos | Atual |
| Git (Merkle DAG) | Versionamento | Sempre | — | Todos | Atual |
| ZFS, IPFS, Cassandra, Riak, Certificate Transparency, Bitcoin | Usos de árvores de Merkle | — | — | — | Atuais |

## Receitas e comandos
```sh
openssl rand -out key.bin 32                                   # chave de 256 bits
openssl enc -aes-256-cbc -salt -pbkdf2 -in test.txt -out test.txt.enc -pass file:./key.bin   # -pbkdf2 é complemento [C]
openssl enc -aes-256-cbc -d -pbkdf2 -in test.txt.enc -out test.txt.dec -pass file:./key.bin
openssl genpkey -algorithm RSA -out private.pem -pkeyopt rsa_keygen_bits:2048
openssl rsa -pubout -in private.pem -out public.pem
openssl pkeyutl -encrypt -pubin -inkey public.pem -in key.bin -out key.bin.enc
openssl pkeyutl -decrypt -inkey private.pem -in key.bin.enc -out key.bin.dec
sudo certbot certonly --manual --preferred-challenges dns -d exemplo.com
openssl x509 -pubkey -noout -in fullchain.pem > pubkey.pem
sha512sum -c arquivo.iso.sha512
gpg --import chaves.gpg && gpg --verify arquivo.iso.sig arquivo.iso
split -b 10K arquivo chunk_ && cat chunk_* > restaurado
transmission-show -m arquivo.torrent                            # gera link magnet
```
(Comandos do vídeo; o `-pbkdf2` foi acrescentado porque sem ele o OpenSSL usa uma derivação de chave fraca. Para RSA, prefira padding OAEP: `-pkeyopt rsa_padding_mode:oaep`. [C])

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "criptografa esses dados", ele usaria a biblioteca padrão da linguagem/framework com AES-GCM, sem inventar esquema. [A/D]
- Se o PM perguntar "o site precisa de HTTPS?", ele diria sim, com Let's Encrypt e renovação automática. [A/D]
- Se o PM baixar um instalador importante, ele conferiria assinatura/hash da fonte oficial. [A]
- Se alguém quiser fazer rebase em `main`, ele recusaria e explicaria a cadeia de hashes. [A]
- Se a equipe não tiver especialista, ele evitaria decisões de algoritmo e modo, delegando a padrões consolidados. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a lógica de confiança (CA), hash × assinatura, Merkle, "não invente criptografia".
- **Concordo em parte:** os comandos são bons para aprender, mas não são padrão de produção (derivação de chave, padding, modo).
- **Discordo / alternativa:** para aplicações, use bibliotecas de alto nível (libsodium, `cryptography` em Python, Tink) que já escolhem algoritmos seguros; e acompanhe a migração para criptografia pós-quântica no TLS.

## Correções
| No original | Correto |
|---|---|
| Base64 "converte 8 bits em 7 bits" | Base64 converte cada 3 bytes em 4 caracteres de 6 bits; fica ~33% maior |
| "ECC de 256 bits é mais forte que RSA de 3072" | São aproximadamente equivalentes (~128 bits de segurança); a vantagem da ECC é a chave muito menor |
| JWT = "JSON Web Authentication" | JSON Web Token |
| CA = "Central Authority" | Certificate Authority (autoridade certificadora) |
| Let's Encrypt R3 "assinada pela Digital Signature Trust" | A cadeia via DST Root CA X3 expirou em set/2021; hoje a raiz é ISRG Root X1 (intermediárias atuais têm outros nomes) |
| Windows 11 "voltou atrás" no TPM; iPhone tem "chip T2" | TPM 2.0 segue exigido; T2 é de Macs Intel, iPhone usa Secure Enclave no processador |
| Pacote Arch `rngd` | O pacote é `rng-tools` (serviço `rngd`) |
| Git "deve mudar" para SHA-256 | O Git já suporta repositórios SHA-256 desde 2.29 (2020); a troca de padrão está planejada. Conferir status |

## Termos explicados para o PM
- **Criptografia simétrica:** a mesma chave fecha e abre (como um cadeado com uma chave).
- **Criptografia assimétrica:** chave pública fecha, só a privada abre (como uma caixa de correio: qualquer um põe carta, só o dono abre).
- **Certificado digital:** "RG" de um site, com a chave pública e a assinatura de uma autoridade.
- **Hash / impressão digital:** número que identifica um conteúdo; qualquer mudança gera outro número.
- **Assinatura digital:** hash cifrado com a chave privada de quem assina; prova autoria e integridade.
- **Árvore de Merkle:** hashes de hashes organizados em árvore; permite provar que um pedaço faz parte do todo com poucos hashes.
- **DHT:** tabela distribuída entre milhares de computadores, sem servidor central.

## Ligações
- [Akitando] #131 - Sua Segurança é uma DROGA: https://akitaonrails.com/2022/11/08/akitando-131-sua-seguranca-e-uma-droga-gerenciadores-de-senhas-2fa-encriptacao/
- [Akitando] #146 - Protegendo e Recuperando Dados Perdidos (Git sem GitHub): https://akitaonrails.com/2023/10/19/akitando-146-protegendo-e-recuperando-dados-perdidos-git-backup-btrfs/
- Explorando o problema escandaloso do RNG da Coinkite (entropia na prática): https://akitaonrails.com/2026/08/01/explorando-o-problema-escandaloso-do-rng-da-coinkite/
