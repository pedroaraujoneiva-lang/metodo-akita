# Omarchy 2.0 - Instale com a ISO do Omarchy

- **Fonte:** https://akitaonrails.com/2025/09/12/omarchy-2-0-instale-com-a-iso-do-omarchy/
- **Data:** 12/09/2025 · **Tipo:** post (correção de rota)
- **Situação em 2026:** Atual · corrige o próprio post de instalação: a ISO do Omarchy já traz Limine + Snapper (rollback btrfs) e LUKS (disco criptografado).
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Depois de instalar à mão, ele recomenda a ISO oficial do Omarchy: em 5 minutos entrega btrfs com snapshots e rollback (Limine + Snapper), criptografia de disco inteiro (LUKS) e login automático no Hyprland, escolhas de quem sabe o que está fazendo.

## Quando a LLM deve consultar este cartão
- Instalar Omarchy ou qualquer Linux em notebook.
- Decidir sobre criptografia de disco e tela de login.
- Escolher bootloader/snapshots (GRUB+Timeshift × Limine+Snapper).

## Regras práticas
1. Para instalar Omarchy, use a ISO oficial (grave com Rufus/Balena Etcher ou Caligula). [A]
2. O recurso mais importante é snapshot do sistema antes de cada atualização com possibilidade de bootar o anterior; Limine + Snapper faz isso tão bem quanto GRUB + Timeshift. [A]
3. Em notebook (ou casa com mais gente), criptografe o disco inteiro (LUKS). Sem criptografia, tela de login não protege nada: basta tirar o SSD. [A]
4. Com LUKS pedindo senha no boot, login automático (UWSM) não reduz a segurança; a tela de login seria redundante. [A]
5. Criptografia de disco quase não pesa: AES é acelerado pela CPU. A senha não é a chave; ela destrava uma chave forte derivada (KDF Argon2id). [A]
6. Admitir quando estava errado: ele achava que Limine não suportava rollback e que uma distro nova não cuidaria disso. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| A ISO do Omarchy é a melhor forma de instalar | Componentes integrados e seguros | 2025 | Sim |
| No desktop dele, sem LUKS, porque controla a rede, dados importantes ficam no NAS criptografado e o sensível em Veracrypt | Contexto próprio | 2025 | Decisão pessoal; para a maioria, criptografe [C] |
| LUKS é melhor que BitLocker por ser agnóstico de filesystem | Criptografia em nível de bloco | 2025 | Diferença real, mas BitLocker também é em nível de volume [C] |
| AES-256 é resistente a computação quântica | — | 2025 | Considerado seguro (Grover reduz para ~128 bits efetivos) [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| ISO do Omarchy | Instalação | Recomendado | — | Arch | Atual |
| Limine + Snapper | Boot + snapshots btrfs | Padrão do Omarchy | — | Linux | Atual |
| GRUB + Timeshift + grub-btrfs | Alternativa | Já instalado assim | — | Linux | Atual |
| LUKS (dm-crypt) | Criptografia de disco | Notebook, sempre que possível | — | Linux | Atual |
| UWSM | Iniciar sessão Hyprland (login automático) | Com LUKS | Sem LUKS | Omarchy | Atual |
| SDDM (+ temas sddm-sugar-dark, dark-arch-sddm) | Tela de login | Sem LUKS | — | Linux | Atual |
| Veracrypt | Contêineres criptografados | Arquivos sensíveis | — | Todos | Atual |

## Receitas e comandos
- Baixar ISO em omarchy.org → gravar no pendrive → bootar → seguir o assistente (~5 min). [A]
- Alternativa manual (o que ele fez): Arch + `curl -fsSL https://omarchy.org/install | bash`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM instala em notebook, ele exigiria criptografia de disco. [A]
- Se o PM vai instalar Omarchy, ISO oficial em vez de montar à mão. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** criptografia em notebook, snapshots, usar o instalador oficial.
- **Concordo em parte:** "impossível acessar seus dados" sem a senha: vale contra roubo do disco, não contra máquina ligada/desbloqueada ou senha fraca. [C]
- **Discordo / alternativa:** nada.

## Correções
| No original | Correto |
|---|---|
| "bootload Limine" | bootloader |
| "sempre digitar a senha segura do seu usuário no boot" | É a senha do LUKS (pode ser a mesma do usuário, configurada no instalador) [C] |

## Termos explicados para o PM
- **LUKS:** cadeado no disco inteiro; sem a senha, os dados são ilegíveis.
- **KDF (Argon2id):** função que transforma sua senha numa chave forte e lenta de adivinhar.
- **Snapper/Timeshift:** ferramentas que tiram "fotos" do sistema para voltar no tempo.
- **Bootloader (Limine/GRUB):** programa que inicia o sistema e deixa escolher o que bootar.

## Ligações
- Instalando Omarchy 2.0 do Zero (2025)
- Usuários Linux: sempre escolham BTRFS (2026)
- [Akitando #128] Slackware (LUKS em notebook) (2022)
