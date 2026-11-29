# [Akitando] #131 - Sua Segurança é uma DROGA | Gerenciadores de Senhas, 2FA, Encriptação

- **Fonte:** https://akitaonrails.com/2022/11/08/akitando-131-sua-seguranca-e-uma-droga-gerenciadores-de-senhas-2fa-encriptacao/ · vídeo https://www.youtube.com/watch?v=s7ldn31OEFc
- **Data:** 08/11/2022 · **Tipo:** transcrição Akitando #131
- **Situação em 2026:** Atual · os princípios (senha aleatória única, hash lento com salt, 2FA sem SMS, backup com versões, disco criptografado, não clicar em links) seguem válidos; alguns produtos citados mudaram (LastPass vazou em 2022, passkeys surgiram).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Senha derivada de palavra cai em segundos; use senhas longas e aleatórias, uma por site, num gerenciador com senha mestra em forma de frase, 2FA por aplicativo (não SMS), backup com histórico contra ransomware, disco criptografado, e nunca clique em links recebidos. Para quem programa: guarde senhas com bcrypt/PBKDF2/Argon2 e salt, nunca SHA/MD5.

## Quando a LLM deve consultar este cartão
- Implementar cadastro e login (como guardar senha no banco).
- Definir regras de senha num formulário.
- Implementar ou escolher 2FA.
- Recomendar ao PM ferramentas de segurança pessoal (gerenciador, 2FA, backup).
- Proteger notebook/dados de trabalho; descartar discos.
- Rodar programa suspeito com segurança.

## Regras práticas
1. Para guardar senha de usuário, use uma função de derivação de chave lenta (bcrypt, PBKDF2, Argon2) com salt aleatório por usuário; nunca MD5/SHA-256/SHA-512 puro, que são rápidos e por isso fáceis de quebrar por força bruta em GPU. [A] Em 2026, a recomendação da OWASP é Argon2id, depois scrypt, bcrypt ou PBKDF2. [C]
2. Não limite o tamanho de senha a 8 ou 10 caracteres no seu sistema; deixe o usuário colar senhas longas. [A] (Limites altos, como 64+ caracteres, são aceitáveis; bcrypt só usa os primeiros 72 bytes. [C])
3. Senha boa é aleatória e longa (quanto mais, melhor; cada caractere a mais multiplica ~92 vezes as combinações). Palavra com troca de letras por números ("leet") já está em tabelas pré-computadas. [A]
4. Use um gerenciador de senhas (Bitwarden, 1Password etc.) e uma senha diferente por site; assim um vazamento não abre suas outras contas. [A]
5. A senha mestra do gerenciador deve ser uma frase longa (passphrase, 20+ caracteres) que só você sabe. [A]
6. Hospedar o próprio servidor de senhas só para quem é devops experiente; para 99% das pessoas, o serviço hospedado é mais seguro. [A] (Em 2025 ele próprio passa a hospedar o Vaultwarden em casa; ver cartão de 10/09/2025. [D])
7. Ative 2FA em todas as contas, por aplicativo TOTP ou chave física; evite SMS (roubo de chip, engenharia social na operadora, falta de sinal). [A]
8. Se o código 2FA não bate, verifique primeiro o relógio do celular (sincronização NTP). [A]
9. Não instale software pirata, cracks ou cheats; são a principal porta de ransomware. Se precisar rodar algo suspeito, use máquina virtual ou Windows Sandbox. [A]
10. Mantenha backup com várias semanas de histórico (snapshots em btrfs/ZFS, Timeshift, ou nuvem com versões tipo Backblaze), porque o ransomware criptografa aos poucos e o backup recente pode já estar infectado. [A]
11. Criptografe o disco de todo notebook: BitLocker (Windows), FileVault (macOS), LUKS (Linux). A senha de login não protege o disco removido. [A]
12. No Windows: ative TPM e Secure Boot na BIOS; não desligue o Defender; baixe drivers só do Windows Update ou do fabricante; nunca use "otimizadores" ou "atualizadores de driver". [A]
13. Em Wi-Fi público, use VPN e não baixe instaladores (risco de DNS envenenado). [A]
14. Ative "Buscar meu Mac/iPhone" (ou equivalente) para apagar remotamente. [A]
15. Antes de jogar um HD fora, destrua os discos fisicamente. [A]
16. Para dados muito sensíveis, use volumes VeraCrypt (inclusive volume oculto). [A]
17. Nunca clique em links de e-mail, SMS ou mensagem de desconhecidos; phishing é o golpe que mais funciona. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Qualquer gerenciador serve; o importante é usar | Diferença entre eles é gosto | 2022 | Em parte: o LastPass teve vazamento grave no fim de 2022; prefira Bitwarden, 1Password ou o do sistema [C] |
| Evite o Google Authenticator | Perdia os códigos na troca de celular | 2022 | Em parte: ganhou sincronização em nuvem em 2023 [C] |
| Gerenciador do navegador é melhor que nada | Sincroniza criptografado na conta Google/Apple/Microsoft | 2022 | Sim |
| YubiKey é teoricamente melhor que app de 2FA | Fator físico, mas suporte e usabilidade limitados | 2022 | Sim; e hoje há passkeys [C] |
| Quem tem máquina fraca deve ir para Linux, não desligar segurança | Defender custa recurso, mas risco não compensa | 2022 | Sim |
| Não existe "otimizador" de desempenho que funcione | Desempenho vem de hardware (SSD, RAM) | 2022 | Sim |
| VPN comercial em notebook | Protege em redes públicas | 2022 | Em parte: com HTTPS e DNS criptografado o ganho é menor que em 2022, mas segue útil em redes não confiáveis [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| bcrypt, PBKDF2, Argon2 | Hash de senha lento | Sempre que guardar senha | — | Bibliotecas de todos os frameworks | Atual (Argon2id preferido [C]) |
| SHA-256/512, MD5 | Impressão digital de arquivos | Conferir downloads, assinaturas | Para senhas | Qualquer | Atual (MD5 obsoleto para segurança [C]) |
| Hashcat | Quebrar hashes por força bruta/GPU | Auditoria | — | Linux, Windows | Atual |
| Have I Been Pwned | Ver se seu e-mail vazou | Sempre | — | Web | Atual |
| Bitwarden | Gerenciador de senhas + TOTP, código aberto, autohospedável | Escolha pessoal dele | — | Todos | Atual |
| 1Password, LastPass | Gerenciadores | — | LastPass após vazamento de 2022 [C] | Todos | 1Password atual; LastPass desaconselhado [C] |
| Authy, Microsoft Authenticator | App TOTP | 2FA | Google Authenticator (na época) | Celular | Authy encerrou o app de desktop em 2024 [C] |
| YubiKey | Chave física 2FA | Contas críticas | Onde não há suporte | USB/NFC | Atual |
| TPM, Secure Boot | Segurança de hardware/boot | Sempre em PC moderno | — | PC/Windows 11 | Atual (TPM 2.0 é exigido pelo Windows 11) |
| BitLocker / FileVault / LUKS | Criptografia de disco | Todo notebook | — | Windows / macOS / Linux | Atual |
| VeraCrypt | Volumes criptografados, volume oculto | Dados muito sensíveis | — | Todos | Atual |
| btrfs + Timeshift, ZFS | Snapshots | Backup com histórico | — | Linux | Atual |
| Backblaze | Backup em nuvem | Windows sem NAS | Se a internet for lenta para restaurar | Todos | Atual |
| Windows Sandbox, VirtualBox | Rodar programa suspeito isolado | Programas duvidosos | — | Windows (Pro) / todos | Atual |
| Rufus | Gravar ISO em pendrive | Antivírus de boot | — | Windows | Atual |
| Wine/Proton | Rodar jogos Windows no Linux | Single player | Jogos com anti-cheat que bloqueia Linux | Linux | Atual |
| ExpressVPN, NordVPN, Surfshark | VPN comercial | Wi-Fi público | — | Todos | Atual |

## Receitas e comandos
- TOTP (RFC 6238): o servidor e o app compartilham um segredo (seed, lido pelo QR Code); a cada 30 s ambos calculam HMAC-SHA1(seed, tempo) e truncam em 6 dígitos; se bater, o login passa. [A]
- Windows Sandbox: "Ativar ou desativar recursos do Windows" → marcar Windows Sandbox → reiniciar. Fechou a janela, tudo some. [A]
- Mac em Target Disk Mode: segurar T no boot (vira disco externo; por isso o FileVault é essencial). [A] (Em Macs com Apple Silicon o modo mudou para "Compartilhar disco". [C])

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "faz o login do app", ele usaria o mecanismo de senha do framework (bcrypt/Argon2 com salt) e ofereceria 2FA por TOTP, nunca SMS como única opção. [A/D]
- Se o PM pedir regra de senha, ele exigiria comprimento mínimo alto e não limitaria o máximo a valores baixos. [A]
- Se o PM perguntar qual gerenciador usar, ele diria "qualquer um, mas use hoje", com preferência pessoal por Bitwarden. [A]
- Se o PM precisar rodar um instalador de origem duvidosa, ele mandaria usar uma VM descartável. [A]
- Se o PM perguntar sobre backup, ele exigiria histórico de versões, não só cópia espelhada. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** hash lento com salt, senha única por site, gerenciador, 2FA sem SMS, criptografia de disco, backup com versões, desconfiança de links.
- **Concordo em parte:** "senhas com letras, números e símbolos". As diretrizes atuais (NIST SP 800-63B, revisão de 2024) priorizam comprimento e checagem contra senhas vazadas, não regras de composição. Para o usuário que usa gerenciador, dá no mesmo.
- **Concordo em parte:** "jamais clique em nenhum link". Na prática: não clique em links não solicitados; vá ao site digitando o endereço.
- **Discordo / alternativa:** para novos sistemas em 2026, considere passkeys (WebAuthn) além de senha + TOTP: resistem a phishing e dispensam senha. Ganha-se segurança e conveniência; perde-se um pouco de simplicidade de implementação.

## Correções
| No original | Correto |
|---|---|
| Secure Enclave "num iPhone é o chip T2" | No iPhone, o Secure Enclave é parte do processador da série A; o chip T2 é dos Macs Intel (2018-2020) |
| Windows 11 "voltou atrás" na exigência de TPM | O TPM 2.0 continua requisito oficial do Windows 11 (há contornos não oficiais) |
| Vazamento do Twitter de jan/2022 "via conta de funcionário interno" | Esse vazamento (~5,4 milhões de contas) veio de uma falha na API; o caso do funcionário foi o ataque de 2020. Precisa conferir |
| "kuznichik", "streebog" | Kuznyechik (cifra) e Streebog (hash), padrões russos |
| BlackBlaze | Backblaze |

## Termos explicados para o PM
- **Hash:** impressão digital de um dado; não dá para voltar ao original, só comparar.
- **Salt:** valor aleatório misturado à senha antes do hash, para senhas iguais terem hashes diferentes.
- **Rainbow table:** tabela gigante de hashes já calculados, usada para quebrar senhas rapidamente.
- **2FA / TOTP:** segundo fator; código de 6 dígitos que muda a cada 30 segundos.
- **Ransomware:** vírus que criptografa seus arquivos e pede resgate.
- **Phishing:** mensagem falsa para fazer você clicar e entregar dados.
- **Passkey:** login sem senha, com chave guardada no aparelho e liberada por biometria. [C]

## Ligações
- [Akitando] #147 - Criptografia na Prática: https://akitaonrails.com/2023/11/10/akitando-147-criptografia-na-pratica-certificados-bittorrent-git-bitcoin/
- [Akitando] #146 - Protegendo e Recuperando Dados Perdidos: https://akitaonrails.com/2023/10/19/akitando-146-protegendo-e-recuperando-dados-perdidos-git-backup-btrfs/
- Omarchy 2.0 - Bitwarden Self-Hosted / VaultWarden: https://akitaonrails.com/2025/09/10/omarchy-2-0-bitwarden-self-hosted-vaultwarden/
- Omarchy 2.0 - Entendendo SSH e Yubikeys: https://akitaonrails.com/2025/09/09/omarchy-2-0-entendendo-ssh-e-yubikeys/
