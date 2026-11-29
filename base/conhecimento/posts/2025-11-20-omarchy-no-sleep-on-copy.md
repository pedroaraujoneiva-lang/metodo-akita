# Omarchy - Não entrar em Sleep enquanto Copia

- **Fonte:** https://akitaonrails.com/2025/11/20/omarchy-no-sleep-on-copy/
- **Data:** 20/11/2025 · **Tipo:** post (dica com script)
- **Situação em 2026:** Atual · solução de contorno válida em qualquer Linux com systemd.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Cópias longas (NAS → cartão SD) eram pausadas pelo sleep automático do hypridle; a solução foi um script que mede atividade de disco com `iostat` e, enquanto passar de 10%, segura um `systemd-inhibit` contra idle e sleep.

## Quando a LLM deve consultar este cartão
- Impedir suspensão do Linux durante tarefas longas (cópias, backups, builds, downloads).
- Usar `systemd-inhibit` em scripts.

## Regras práticas
1. Programas que fazem tarefas longas podem pedir ao sistema para não dormir; veja quem está segurando com `systemd-inhibit --list`. [A]
2. Se o programa não pede (Nautilus copiando), crie um vigia: medir `%util` do disco em intervalos e, acima de um limite, iniciar `systemd-inhibit --what=idle:sleep ... sleep infinity`; abaixo, matar o inibidor. [A]
3. Inicie o vigia junto com a sessão (Hyprland: `exec-once` em `autostart.conf`). [A]
4. Código gerado por IA precisou de várias correções até funcionar; teste. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Polling de iostat é solução provisória até achar algo melhor | Pede sugestões | 2025 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| hypridle | Desligar tela/suspender por inatividade | Hyprland | — | Linux | Atual |
| systemd-inhibit | Bloquear sleep/idle | Tarefas longas | — | systemd | Atual |
| iostat (sysstat), bc, awk | Medir uso de disco | Scripts | — | Linux | Atual |

## Receitas e comandos
```bash
sudo pacman -S sysstat bc
systemd-inhibit --list
# para um comando específico, sem script [C]:
systemd-inhibit --what=idle:sleep --why="copiando" rsync -a origem/ destino/
# vigia (resumo do script dele): se %util > 10, inicia; senão, mata
setsid systemd-inhibit --what=idle:sleep --why='Active I/O' --mode=block sleep infinity &
# ~/.config/hypr/autostart.conf
exec-once = ~/.local/bin/io_inhibit.sh &
```

## Como o Akita decidiria (heurísticas)
- Se uma tarefa longa é interrompida pela suspensão, ele inibiria o sleep pelo systemd em vez de desligar o sleep de vez. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** usar o mecanismo oficial (`systemd-inhibit`).
- **Concordo em parte:** para cópias iniciadas no terminal, prefixar o comando com `systemd-inhibit` é mais simples e preciso que vigiar o disco o tempo todo. [C]
- **Discordo / alternativa:** nada.

## Correções
Nenhuma relevante.

## Termos explicados para o PM
- **Suspender (sleep):** o PC "cochila" guardando o estado na RAM; tarefas param.
- **Inibidor:** pedido ao sistema para não suspender enquanto algo importante roda.
- **%util:** porcentagem do tempo em que o disco está ocupado.

## Ligações
- Instalando Omarchy 2.0 do Zero (2025)
- Tudo que Precisa Saber Sobre Retro-Gaming (2025) (cópias de ROMs)
