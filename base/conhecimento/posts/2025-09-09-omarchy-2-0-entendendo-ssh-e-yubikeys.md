# Omarchy 2.0 - Entendendo SSH e Yubikeys

- **Fonte:** https://akitaonrails.com/2025/09/09/omarchy-2-0-entendendo-ssh-e-yubikeys/
- **Data:** 09/09/2025 · **Tipo:** post (tutorial)
- **Situação em 2026:** Atual · gestão de chaves SSH (ED25519, chave física FIDO2, ssh-agent, login só por chave) é prática corrente; há um erro grave sobre "resistência quântica" (ver Correções).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Todo programador deve saber gerenciar chaves SSH: gere ED25519 com passphrase longa, proteja a chave privada (ou guarde-a numa Yubikey 5 via FIDO2/PIV), desligue login por senha nos servidores e use o ssh-agent com tempo limitado para não digitar a passphrase toda hora.

## Quando a LLM deve consultar este cartão
- Configurar acesso ao GitHub/GitLab por SSH.
- Configurar acesso a um servidor (VPS, home server).
- Endurecer (hardening) um servidor SSH.
- Decidir entre chave local e chave física (Yubikey).
- Explicar ao PM chave pública × privada no dia a dia.

## Regras práticas
1. Gere chaves ED25519: `ssh-keygen -t ed25519 -a 100 -C "email" -f ~/.ssh/id_ed25519`, com passphrase longa. [A]
2. A chave privada nunca sai da máquina (nem em pendrive). Só a `.pub` vai para GitHub ou `authorized_keys`. [A]
3. Permissões: chave privada `600`, `.pub` `644`; ninguém além de você deve listar `~/.ssh`. [A] (O diretório deve ser `700`. [C])
4. O mais seguro é chave em hardware (Yubikey 5): a privada é gerada dentro dela e nunca pode ser lida. Empresas podem exigir; se exigirem, devem pagar. [A]
5. Yubikey antiga (azul, 4.3.1) só faz U2F para sites; para SSH precisa de FIDO2 ou PIV, ou seja, série 5. Confira com `ykman info`. [A]
6. Com Yubikey 5: FIDO2 → `ssh-keygen -t ed25519-sk` (o arquivo local é só um ponteiro); PIV → chave RSA/ECC gerada no slot 9a e usada via `opensc-pkcs11.so`. [A]
7. Depois de colocar sua chave no servidor, desative login por senha (`PasswordAuthentication no`, etc.) para acabar com tentativas de força bruta. [A]
8. Chave local é aceitável numa máquina de trabalho limpa (sem pirataria, sem clicar em links). [A]
9. Use ssh-agent com tempo: `ssh-add -t 30m` (pede a passphrase uma vez a cada 30 min); ou `AddKeysToAgent yes` no `~/.ssh/config`. [A]
10. Crie chaves separadas por serviço se quiser isolar riscos (ex.: uma para Heroku, outra para Google Cloud). [A]
11. Nunca clique em links recebidos; copie, cole no terminal e confira o domínio. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| ED25519 é melhor que RSA | Mais moderna, chave curta | 2025 | Sim |
| ED25519 é "quantum-resistant" | — | 2025 | **Não** (ver Correções) |
| Investir ~R$ 800 numa Yubikey 5 vale a pena mesmo para uso pessoal | Segurança | 2025 | Sim, para quem tem acesso a servidores ou contas críticas [D] |
| Usa chaves locais há anos sem problema | É paranoico com a máquina | 2025 | Pessoal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| OpenSSH (`ssh-keygen`, `ssh-copy-id`, `ssh-agent`, `ssh-add`) | Chaves e conexões seguras | Sempre | — | Linux, macOS, Windows | Atual |
| ED25519 / ed25519-sk | Algoritmo de chave | Padrão | — | — | Atual (padrão do ssh-keygen desde o OpenSSH 9.5 [C]) |
| Yubikey 5 (FIDO2, PIV, OpenPGP) | Chave física | Contas e servidores críticos | Modelos antigos U2F para SSH | USB/NFC | Atual |
| yubikey-manager (`ykman`), yubico-piv-tool, opensc, libfido2 | Gerenciar a Yubikey | — | — | Arch e outros | Atual |
| systemd user service | Rodar ssh-agent | Linux | — | Linux | Atual |

## Receitas e comandos
```sh
ssh-keygen -t ed25519 -a 100 -C "voce@exemplo.com" -f ~/.ssh/id_ed25519
ssh-keygen -t ed25519-sk -a 100 -C "voce@exemplo.com" -f ~/.ssh/id_ed25519_sk   # Yubikey 5 (FIDO2)
ssh-copy-id -i ~/.ssh/id_ed25519_sk.pub usuario@servidor
ykman info
# PIV
ykman piv access change-pin && ykman piv keys generate 9a pubkey.pem
ssh-keygen -D /usr/lib/opensc-pkcs11.so -e > ~/.ssh/id_yubikey.pub
ssh -I /usr/lib/opensc-pkcs11.so usuario@servidor
# /etc/ssh/sshd_config (depois de testar a chave!)
PasswordAuthentication no
KbdInteractiveAuthentication no
PubkeyAuthentication yes
# agente
systemctl --user enable --now ssh-agent.service
export SSH_AUTH_SOCK="$XDG_RUNTIME_DIR/ssh-agent.socket"
ssh-add -t 30m ~/.ssh/id_ed25519
```

## Como o Akita decidiria (heurísticas)
- Se o PM precisar acessar um servidor novo, ele configuraria chave ED25519, desligaria senha e, se possível, usaria chave física. [A]
- Se o PM reclamar de digitar a passphrase, ele configuraria o ssh-agent com expiração, não removeria a passphrase. [A/D]
- Se a empresa exigir chave física, ele pediria reembolso. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** ED25519, passphrase, chave física, login só por chave, agente com tempo limite.
- **Concordo em parte:** `UsePAM no` no sshd. Em várias distros isso quebra contas ou recursos (limites, sessões); desligar senha com `PasswordAuthentication no` e `KbdInteractiveAuthentication no` já basta. Teste numa segunda sessão aberta antes de reiniciar o sshd, para não se trancar fora. [C]
- **Discordo / alternativa:** a afirmação de resistência quântica está errada; se esse risco importar, acompanhe os algoritmos híbridos pós-quânticos que o OpenSSH já usa para troca de chaves (sntrup761/mlkem768 com X25519), mas a assinatura ED25519 em si não é pós-quântica.

## Correções
| No original | Correto |
|---|---|
| ED25519 é "quantum-resistant" | Falso. ED25519 é criptografia de curva elíptica e seria quebrada por um computador quântico grande (algoritmo de Shor), assim como RSA. O OpenSSH adotou troca de chaves híbrida pós-quântica, mas não assinaturas |
| ED25519 é "ordens de grandeza mais segura que RSA" | Ed25519 (~128 bits de segurança) equivale a RSA-3072; a vantagem é chave curta, rapidez e menos armadilhas de implementação |
| RSA "ainda é o padrão no ssh-keygen" | Desde o OpenSSH 9.5 (2023) o padrão é Ed25519 |
| Exemplo de envelope `BEGIN RSA PRIVATE KEY` para a chave ED25519 | Chaves ED25519 usam `-----BEGIN OPENSSH PRIVATE KEY-----` |
| Diretório `~/.ssh` com permissão 600 | Diretório 700 (precisa do bit de execução para ser acessado); arquivos privados 600 |
| PIV da Yubikey "só suporta RSA ou ECC P-256/P-384" | Verdade para firmware antigo; Yubikey 5 com firmware 5.7+ (2024) também suporta Ed25519 no PIV. Conferir modelo |
| "whatspp.com" | whatsapp.com |

## Termos explicados para o PM
- **SSH:** canal seguro para comandar outra máquina ou falar com o GitHub.
- **Par de chaves:** a pública é o cadeado que você distribui; a privada é a única chave que abre.
- **Passphrase:** senha longa que protege o arquivo da chave privada.
- **Yubikey / FIDO2:** chave USB que guarda a chave privada lá dentro, sem permitir cópia.
- **ssh-agent:** "porteiro" que lembra sua passphrase por um tempo.
- **authorized_keys:** lista, no servidor, das chaves públicas autorizadas a entrar.

## Ligações
- [Akitando] #131 - Sua Segurança é uma DROGA (YubiKey, 2FA): https://akitaonrails.com/2022/11/08/akitando-131-sua-seguranca-e-uma-droga-gerenciadores-de-senhas-2fa-encriptacao/
- [Akitando] #147 - Criptografia na Prática (chaves assimétricas): https://akitaonrails.com/2023/11/10/akitando-147-criptografia-na-pratica-certificados-bittorrent-git-bitcoin/
- Omarchy 2.0 - Bitwarden Self-Hosted / VaultWarden: https://akitaonrails.com/2025/09/10/omarchy-2-0-bitwarden-self-hosted-vaultwarden/
