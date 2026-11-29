# Distrobox de Emulação com Claude Code

- **Fonte:** https://akitaonrails.com/2026/04/11/distrobox-de-emulacao-com-claude-code/
- **Data:** 11/04/2026 · **Tipo:** post (infra pessoal com agente + automação Ansible)
- **Situação em 2026:** Atual · o método de usar agente como assistente de infraestrutura (objetivo → documentação → script/role → verificação) vale; versões de emuladores mudam.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Com Claude Code como "assistente de infraestrutura", ele montou num Distrobox Arch um ambiente de emulação de 12 plataformas e promoveu tudo a um projeto Ansible com 17 roles e runbook; o ganho real foi parar de ser "digitador de comando raro" e trabalhar por conversa, mantendo as decisões.

## Quando a LLM deve consultar este cartão
- Usar um agente para configurar máquina, ambiente de desenvolvimento ou servidor.
- Tornar um setup manual reproduzível (Ansible, scripts).
- Isolar um ambiente no Linux sem VM (Distrobox/containers).
- Escolher entre Nix, Ansible, Flatpak, AUR.

## Regras práticas
1. Comece pelo objetivo, não pelo comando: descreva o resultado desejado com restrições ("Arch com GPU NVIDIA, home separado, ROMs só leitura") e deixe o agente descobrir caminhos e formatos. [A]
2. Peça sempre que o agente documente o que fez; o que funcionar vira script ou role. Sem documentação, você fabricou uma gambiarra descartável. [A]
3. Trabalhe em fases (criação → bootstrap → configuração → atalhos → verificação). [A]
4. Peça verificações objetivas que falhem cedo: `command -v`, existência de arquivos, symlinks quebrados, UID/GID, caminhos, áudio, GPU. [A]
5. Não use o agente como papagaio de comando; use como assistente técnico. Você é o tech lead: observa, revisa, corrige a direção. [A]
6. Depois que funcionar, peça ao agente para reescrever os prompts de forma organizada num `docs/…-prompts.md`, como registro reproduzível. [A]
7. Agente em infraestrutura: tranquilo em máquina própria que você pode destruir e reconstruir; não cegamente em servidor de cliente. [A]
8. Escolha a ferramenta de reprodutibilidade pelo custo de aprender e manter: Ansible (que ele já conhece, YAML, `-vvv`) bastou; Nix só se precisasse de escala e rollback atômico. [A]
9. Distrobox isola ambientes com integração ao host (GPU, áudio, USB) sem custo de VM, mas não é fronteira de segurança. [A]
10. Separe trabalho de lazer/experimentos para não poluir a máquina principal com pacotes e configs. [A]
11. Em sistemas com duas GPUs, force a GPU certa explicitamente (`VK_ICD_FILENAMES` para o ICD da NVIDIA). [A]
12. Não distribua conteúdo protegido (ROMs, BIOS, chaves); o projeto só detecta e configura o que o usuário já tem. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Em 2026 a melhor resposta para separar ambientes no Linux é Distrobox | Sem VM, sem dual boot | abr/2026 | Sim |
| Não vale aprender Nix para ambiente pessoal | AUR atualiza mais rápido, Ansible já conhecido | — | Opinião razoável |
| Flatpak não funciona dentro do Distrobox | bwrap não aninha em namespaces do container | abr/2026 | Conferir |
| Agentes reduzem a fricção que afastava gente do desktop Linux | Leem docs, cruzam configs | — | Sim |
| "Talvez a graça estivesse no tuning" — não acha mais | Cansou | mudança de opinião | — |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Distrobox (podman/docker) | Ambientes integrados ao host | Separar contextos na mesma máquina | Como sandbox de segurança | Linux | Atual |
| Ansible (roles, playbooks) | Setup reproduzível | Máquinas pessoais e servidores | — | Linux/macOS | Atual |
| Nix/NixOS | Reprodutibilidade forte | Escala, rollback atômico | Quando a curva não compensa | Linux/macOS | Atual |
| AUR `-bin` | Binários upstream recentes | Arch | — | Arch | Atual |
| Flatpak | Apps isolados | Host | Dentro de Distrobox | Linux | Atual |
| EmuDeck | Automatizar emuladores | Steam Deck/Windows | Quando quer controle total | — | Atual |
| ES-DE, RetroArch, PCSX2, RPCS3, Dolphin etc. | Emulação | — | — | Linux | Atual |

## Receitas e comandos
- `distrobox create --name gaming --image archlinux:latest --nvidia --home /mnt/data/distrobox/gaming --volume /mnt/data/steam:/mnt/data/steam --volume /mnt/terachad/Emulators:/mnt/terachad/Emulators:ro` [A]
- Pegadinhas do Arch no Distrobox: ativar `[multilib]`, consertar `sudoers`, pacote "dummy" de `nvidia-utils` (libs do host vêm montadas só leitura); instalar `pipewire-pulse`. [A]
- Reproduzir: `ansible-galaxy collection install -r collections/requirements.yml; cp host_vars/localhost.yml.example host_vars/localhost.yml; ansible-playbook site.yml`. Backup: `podman commit`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "configura meu computador/servidor", ele usaria o agente em fases, exigindo documentação e transformando o resultado em Ansible ou script versionado. [A]
- Se alguém sugerir Nix "porque é o certo", ele pesaria a curva de aprendizado contra o ganho no caso concreto. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o método em 5 passos é excelente para qualquer automação com agente.
- **Concordo em parte:** reescrever os prompts depois do fato documenta, mas pode esconder tentativas e erros úteis; vale manter também um log das decisões. [C]
- **Discordo / alternativa:** para ambientes de desenvolvimento em equipe, Dev Containers ou Nix dão reprodutibilidade entre máquinas melhor que Ansible local. [C]

## Termos explicados para o PM
- **Distrobox:** um "Linux dentro do Linux" leve, que enxerga sua placa de vídeo e seus arquivos.
- **Ansible:** ferramenta que aplica receitas de configuração automaticamente; role = receita de uma parte.
- **Reprodutível:** dá para refazer igual do zero seguindo os arquivos.
- **Runbook:** passo a passo documentado para reconstruir ou operar algo.

## Ligações
- Migrando meu Home Server com Claude Code: https://akitaonrails.com/2026/03/31/migrando-meu-home-server-com-claude-code/
- Retrogames de corrida no Distrobox: https://akitaonrails.com/2026/04/19/retrogames-de-corrida-favoritos-no-distrobox/
- Driveclub, shadPS4 e IA: https://akitaonrails.com/2026/04/23/driveclub-shadps4-e-ia-como-aprender/
