# Backup de Gmail pra Maildir em Linux

- **Fonte:** https://akitaonrails.com/2026/05/28/backup-gmail-maildir-linux/
- **Data:** 28/05/2026 · **Tipo:** tutorial
- **Situação em 2026:** Atual · substitui o fluxo antigo (Thunderbird manual) citado em 2021.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
"Se está na nuvem, não é meu": espelhe o Gmail localmente em Maildir (formato aberto, um arquivo por e-mail) com `mbsync` só-puxar, senha no keyring, timer do systemd, snapshots criptografados com restic no NAS e cópia off-site; qualquer cliente ou script lê os e-mails sem API.

## Quando a LLM deve consultar este cartão
- Fazer backup/arquivo de e-mail (Gmail ou qualquer IMAP).
- Processar e-mails com scripts/IA sem OAuth nem cotas de API.
- Agendar tarefas no Linux com systemd timers; guardar senhas fora de arquivos.
- Escolher formato aberto para dados pessoais.

## Regras práticas
1. Prefira formatos abertos que qualquer ferramenta lê (Maildir) a formatos internos de um programa (perfil do Thunderbird). [A]
2. Backup deve ser só-puxar e acumulativo: `Sync Pull`, `Expunge None`, `Remove None` (o que some do servidor continua no backup; o que você apaga localmente não some do servidor). [A]
3. Senha nunca em texto no config: `PassCmd` chamando `secret-tool lookup` no keyring. No Gmail, use app password (revogável). [A]
4. Exclua lixo (Trash, Spam, Drafts) dos padrões de sincronização. [A]
5. Automatize com systemd user timer (`OnBootSec=10m`, `OnUnitActiveSec=30m`, `Persistent=true`), `flock` contra execuções paralelas, log em arquivo; `loginctl enable-linger` para rodar sem sessão aberta. [A]
6. Inclua o Maildir no backup geral: restic (incremental, deduplicado, criptografado) para o NAS e cópia off-site (Glacier). [A]
7. Para automações (filtros, bots, classificação por LLM), leia o Maildir direto (Python `mailbox`): sem OAuth, sem projeto no Google Cloud, sem rate limit. [A]
8. Prefira `mbsync` (C, rápido, menos problemas com Gmail) a `offlineimap`. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Não confia em Google Drive, OneDrive, Dropbox nem Gmail | Contas são fechadas | 2026 | Coerente com 2021 e 2024 |
| Gmail vira só interface; a propriedade fica no disco | — | 2026 | Princípio dele |
| "É o jeito definitivo de fazer isso" | — | 2026 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Maildir | Armazenar e-mail (1 arquivo por mensagem, entrega atômica) | Sempre | — | Unix | Atemporal (1995) |
| mbsync (isync) | IMAP → Maildir | Backup/espelho | — | Linux/Mac | Atual |
| offlineimap | Alternativa | — | Caixas grandes | — | Ativo, mais lento |
| secret-tool (libsecret) | Keyring | Senhas | — | Linux desktop | Atual |
| systemd user timers / journalctl | Agendamento e logs | Tarefas periódicas | — | Linux | Atual |
| restic | Backup incremental criptografado | Home → NAS | — | Todos | Atual |
| Synology Glacier Backup | Off-site | NAS Synology | — | — | Atual |
| mutt/neomutt, aerc, Thunderbird, Claws | Clientes que leem Maildir | Escolha livre | — | Linux | Atual |
| Python `mailbox` | Ler Maildir em scripts | Automação | — | Qualquer | Atual |

## Receitas e comandos
```ini
# ~/.config/isyncrc (resumo)
IMAPAccount minha-conta
Host imap.gmail.com
User you@example.com
PassCmd "~/.config/mbsync/bin/mbsync-password you@example.com"
TLSType IMAPS
Channel minha-backup
Far :minha-remote:
Near :minha-local:
Patterns * !"[Gmail]/Trash" !"[Gmail]/Spam" !"[Gmail]/Drafts"
Create Near
Sync Pull New Flags
Expunge None
Remove None
```
```bash
secret-tool store --label="mbsync gmail" service mbsync account you@example.com
systemctl --user daemon-reload && systemctl --user enable --now mbsync-backup.timer
systemctl --user list-timers mbsync-backup.timer
journalctl --user -u mbsync-backup.service -f
sudo loginctl enable-linger $USER
```
```python
import mailbox
for key, msg in mailbox.Maildir("~/.local/share/mail/.../INBOX").iteritems():
    print(msg.get("From"), msg.get("Subject"))
```

## Como o Akita decidiria (heurísticas)
- Se o PM quer preservar e-mails ou documentos, ele espelharia localmente em formato aberto e faria backup criptografado fora de casa. [A]
- Se o PM quer automatizar algo com e-mails, ele leria a cópia local em vez de integrar a API do provedor. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** formato aberto, pull-only, keyring, timer, restic.
- **Concordo em parte:** app passwords dependem de 2FA e o Google vem restringindo autenticação básica; pode ser necessário OAuth2 (XOAUTH2) no futuro. [C, conferir]
- **Discordo / alternativa:** nada.

## Correções
Nenhuma relevante.

## Termos explicados para o PM
- **IMAP:** protocolo para ler e-mails guardados no servidor.
- **Maildir:** pasta em que cada e-mail é um arquivo de texto.
- **App password:** senha especial só para um programa, que pode ser revogada.
- **systemd timer:** "agendador de tarefas" do Linux.
- **restic:** programa de backup que guarda só o que mudou, criptografado.

## Ligações
- [Akitando #99] Quebrei 3 HDs (backup de e-mail com Thunderbird) (2021)
- Meu "Netflix Pessoal" (controle físico dos dados) (2024)
- Desastre no meu NAS (2026)
