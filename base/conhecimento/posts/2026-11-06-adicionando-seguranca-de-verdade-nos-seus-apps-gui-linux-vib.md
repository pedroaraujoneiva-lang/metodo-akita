# Adicionando segurança de verdade nos seus apps GUI de Linux vibecoded

- **Fonte:** https://akitaonrails.com/2026/11/06/adicionando-seguranca-de-verdade-nos-seus-apps-gui-linux-vibecoded/
- **Data:** 06/11/2026 · **Tipo:** tutorial (segurança, Linux, Rust)
- **Situação em 2026:** Atual · receitas de criptografia em repouso, custódia de chave, sandbox e backup aplicáveis hoje; princípios (modelo de ameaça, defesa em camadas) são atemporais.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Segurança começa no primeiro commit ("security first" até no hello world): ele pegou um app financeiro pessoal feito no embalo do vibecoding (SQLite em texto puro, Chromium `--no-sandbox`, CDP aberto, credenciais salvas) e o reescreveu em camadas: SQLCipher com migração verificada por hash, chave selada no TPM 2.0 liberada via Polkit e entregue por FD 3 com queda de privilégios, navegador em Bubblewrap com firewall por UID e parser de PDF sem rede, e backups autenticados testados na restauração; a IA implementa isso se você souber pedir, mas não adivinha seu modelo de ameaça.

## Quando a LLM deve consultar este cartão
- O PM pede um app que guarda dados sensíveis (financeiros, clientes, contratos, documentos).
- Decidir onde guardar chaves e segredos (nunca em `.env`/config na home).
- Automatizar navegador (scraping de portais sem API) com segurança.
- Processar arquivos externos (PDF, XLSX) de forma isolada.
- Desenhar backup e recuperação de desastre.
- Revisar um protótipo "vibecoded" antes de usar de verdade.

## Regras práticas
1. Adote "security first" desde o primeiro commit; obscuridade não protege mais, porque agentes de IA baratearam explorar bugs triviais. [A]
2. Teste do processo comprometido: se um único processo malicioso no seu usuário consegue ler o banco (`cat`) ou conectar na porta de debug do navegador logado, a arquitetura tem problema grave. [A]
3. Criptografe o banco inteiro em repouso (SQLCipher no SQLite), com um inicializador único que recusa arquivo em texto puro e aplica os parâmetros fortes antes de qualquer query. [A]
4. Migre dados existentes com verificação: checkpoint do WAL, backup `0600`, hash lógico (esquema + linhas ordenadas), exportar, conferir hash idêntico, gerar backup, restaurá-lo e conferir de novo; só então trocar o arquivo, sem sobrescrever (`renameat2` + `RENAME_NOREPLACE`). [A]
5. Não guarde a chave em `.env`/`config.json` (é "cadeado com a chave pendurada") nem derive de senha humana curta lida pela UI; sele em hardware (TPM 2.0 via `systemd-creds`). [A]
6. Deixe o sistema operacional validar a senha (Polkit/PAM via `pkexec`): a senha nunca passa pelo app. [A]
7. Passe segredos por pipe anônimo num descritor (FD 3), nunca por argumento `--key=` ou variável de ambiente (vazam em `/proc/<pid>/cmdline` e `environ`). [A]
8. Depois de usar root para abrir a chave, derrube privilégios de forma irreversível (grupos, capabilities, `setresgid`/`setresuid`, verificar que `setuid(0)` falha, `NO_NEW_PRIVS`, `DUMPABLE=0`, core limit 0). [A]
9. Mantenha a chave em memória travada (`mlock`, `MADV_DONTDUMP`, `zeroize` ao destruir; em Rust, `Box<[u8;32]>` para o endereço não mudar) e trave automaticamente após inatividade (15 min). [A]
10. Separe UI e backend: a UI só troca mensagens (NDJSON com limite de tamanho) e nunca recebe a chave nem toca no banco. [A]
11. Isole o navegador: sandbox (Bubblewrap) com home sintética em RAM, compositor dedicado (`cage`), sandbox interno do Chromium ligado (nada de `--no-sandbox`), CDP em porta efêmera dentro do namespace, sessão descartada ao fim. [A]
12. Filtre a saída de rede por UID com `nftables` (política `drop`): só um broker interno sai, e só para IPs pré-resolvidos do domínio permitido na porta 443; rejeite IPs privados, loopback, link-local e metadados (anula DNS rebinding). `--disable-host-loopback` sozinho não basta. [A]
13. Clipboard para o sandbox só unidirecional e de uso único (`wl-copy --paste-once --sensitive`). [A]
14. Faça o parsing de arquivos externos (PDF/XLSX) em outro sandbox sem rede, somente leitura e com limites (`prlimit`: 768 MiB, 10 s de CPU, 64 FDs, 16 processos); aceite só JSON tipado e validado. Atualize bibliotecas com advisories (ex.: `RUSTSEC-2026-0436` na `calamine`). [A]
15. Segurança sem plano de recuperação é "forma sofisticada de perder dados": código de recuperação offline com checksum, exigindo redigitação; backups autenticados (HMAC) que são **restaurados e verificados** a cada criação ("backup que nunca foi testado na restauração não existe"); cópia externa diária criptografada (Restic no NAS) com rotação. [A]
16. Registre o modelo de ameaça e os riscos residuais aceitos num documento de decisão (ADR). [A]
17. Antes de empacotar/instalar algo que você desenvolve na mesma máquina, revise `git status` e o diff (malware no usuário pode alterar código ou scripts de build). [A]
18. Não aceite código de agente "de olhos fechados": sem entender permissões, processos, memória, rede e criptografia, o app nasce inseguro. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| A enxurrada de vulnerabilidades achadas por IA é boa | Eram riscos conhecidos há décadas mantidos por obscuridade | nov/2026 | Sim |
| Segurança é gestão de risco contínua, não interruptor | Custo em preço, tempo e usabilidade; risco residual sempre existe | Atemporal | Sim |
| "Seguro o suficiente para o meu modelo de ameaça" | Lista explícita de riscos aceitos (Secure Boot off, captura de tela pelo compositor, wear leveling do SSD, root comprometido) | nov/2026 | Sim |
| A IA implementa blindagens se você souber pedir, mas não adivinha o modelo de ameaça | — | nov/2026 | Sim |
| Login e 2FA manuais a cada coleta valem o custo | Nada de credencial salva nem OTP lido automaticamente | Escolha pessoal | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Rust + QtQuick/QML (Quickshell) | App desktop local | GUI nativa no Linux | — | Linux | Atual |
| SQLCipher (`rusqlite` feature `bundled-sqlcipher-vendored-openssl`) | Criptografia do SQLite inteiro (AES-256-CBC + HMAC-SHA512) | Dados sensíveis locais | — | Qualquer | Atual |
| TPM 2.0 + `systemd-creds` (`--with-key=host+tpm2`, `--refuse-null`) | Selar a chave em hardware | Chave de banco local | Sem plano de recuperação | Linux com systemd | Atual |
| Polkit / `pkexec` (`auth_self`, sem cache) | Autenticação pelo SO | Elevar privilégio pontualmente | — | Linux | Atual |
| Bubblewrap, slirp4netns, nftables, cage | Sandbox do navegador e do parser; firewall por UID; compositor isolado | Automação de navegador | — | Linux/Wayland | Atual |
| `wl-copy`/`wl-paste` | Ponte de clipboard unidirecional | — | — | Wayland | Atual |
| `prlimit` | Limites de recursos do parser | Processar arquivos externos | — | Linux | Atual |
| Restic (via NFS no NAS) | Backup incremental criptografado | Cópia externa diária | — | Linux | Atual |
| `secret-tool`, `mbsync`, Chromium `--no-sandbox`, CDP com `--remote-allow-origins=*` | O que ele usava no protótipo | — | Evitar como fizera | Linux | Antipadrão |
| `calamine` | Ler planilhas em Rust | — | Versões com advisory | Rust | Atual |

## Receitas e comandos
PRAGMAs do SQLCipher que ele aplica [A]: `cipher_compatibility = 4`, `cipher_page_size = 4096`, `kdf_iter = 256000`, `cipher_kdf_algorithm = PBKDF2_HMAC_SHA512`, `cipher_hmac_algorithm = HMAC_SHA512`, `cipher_plaintext_header_size = 0`, `cipher_memory_security = ON`, `foreign_keys = ON`, `secure_delete = ON`, `temp_store = MEMORY`, `trusted_schema = OFF`; depois `SELECT count(*) FROM sqlite_schema` para validar a chave.
Fluxo de desbloqueio [A]: UI → `pkexec key-launcher` → Polkit pede senha de login → launcher (root) confere `PKEXEC_UID` e permissões (`O_NOFOLLOW`) → `systemd-creds decrypt` → 32 bytes em pipe no FD 3 → queda irreversível de privilégios → `execveat` do backend, que lê o FD 3 uma vez e fecha.
Regra nftables (essência) [A]: `policy drop`; navegador só para `127.0.0.1:<porta do broker>`; broker só para `{IPs pré-resolvidos}` na 443.
Formato `.mbbackup` [A]: cabeçalho mágico + versão; manifesto JSON canônico (RFC 8785) com fingerprint lógico; payload SQLCipher; HMAC-SHA256 com subchave HKDF; verificação por restauração imediata.

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um sistema com dados sensíveis, ele começaria pelo modelo de ameaça e pela custódia da chave, antes das telas. [A/D]
- Se o protótipo funcionou "no embalo", ele pararia e reescreveria a fundação de segurança antes de usar com dados reais. [A]
- Se for preciso raspar um portal sem API, ele faria o humano logar e passar o 2FA, e a automação só lê, numa sandbox descartável. [A]
- Se o sistema processa arquivos de fora, ele isolaria o parser sem rede e com limites. [A]
- Se houver criptografia atrelada a hardware, ele exigiria código de recuperação e backup restaurável. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** os princípios (segredo fora de argv/env, menor privilégio, sandbox de parser, backup verificado por restauração, ADR de riscos residuais) valem para qualquer stack.
- **Concordo em parte:** o nível de blindagem (TPM, namespaces, nftables por UID) é alto para a maioria dos apps; para um sistema web comum, o equivalente é cofre de segredos do provedor (KMS/Secret Manager), banco com criptografia em repouso e permissões mínimas. [C]
- **Discordo / alternativa:** para o PM (não dev), um sistema financeiro/sensível próprio deveria preferir serviços gerenciados com criptografia e backup prontos, em vez de manter essa pilha de Linux; a pilha do Akita exige conhecimento profundo para manter. [C]

## Termos explicados para o PM
- **Vibecoding:** pedir código à IA no embalo e aceitar sem entender ou revisar.
- **Criptografia em repouso:** dados ficam ilegíveis no disco sem a chave.
- **TPM:** chip da placa-mãe que guarda chaves que nunca saem dele.
- **Polkit/pkexec:** mecanismo do Linux que pede a senha do sistema para ações privilegiadas.
- **Queda de privilégios:** o programa abre mão, para sempre, dos poderes de administrador depois de usá-los.
- **Sandbox:** caixa isolada onde o programa não enxerga o resto do sistema.
- **Firewall por UID:** regra de rede que vale por usuário do processo.
- **HMAC:** assinatura que prova que o arquivo não foi alterado.
- **Modelo de ameaça:** lista de quem pode atacar, como, e o que você aceita não proteger.
- **ADR:** documento que registra uma decisão de arquitetura e seus motivos.

## Ligações
- Por que não fazemos provas formais definitivas pra ter código sem bug? — https://akitaonrails.com/2026/10/24/por-que-nao-fazemos-provas-formais-definitivas-de-codigo-sem-bug/
- Desastre no meu NAS: como quase perdi 90 TB de dados — https://akitaonrails.com/2026/10/06/desastre-no-meu-nas-como-quase-perdi-90-tb-de-dados/
- Configurando meu NAS Synology com NFS no Linux — https://akitaonrails.com/2025/04/17/configurando-meu-nas-synology-com-nfs-no-linux/
- Criando um framework para IA com IA: REA Launcher SDK — https://akitaonrails.com/2026/11/02/criando-um-framework-para-ia-com-ia-rea-launcher-sdk/
