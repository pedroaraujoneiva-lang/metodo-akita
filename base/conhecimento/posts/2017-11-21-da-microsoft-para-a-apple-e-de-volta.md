# Da Microsoft para a Apple e de Volta

- **Fonte:** https://akitaonrails.com/2017/11/21/da-microsoft-para-a-apple-e-de-volta/
- **Data:** 21/11/2017 · **Tipo:** ensaio + review (Surface Book 2 e comparação de notebooks)
- **Situação em 2026:** Datado · preços, modelos e o veredito "macOS chegou ao fim" envelheceram (Apple Silicon, 2020); o setup "Windows host + Linux em VirtualBox" foi substituído pelo WSL2 que ele mesmo adota em 2019. Continuam úteis: a explicação de que Docker fora do Linux é sempre virtualização, os critérios de compra por perfil e "não sou definido pelas minhas ferramentas".
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Em 2017 o Akita deixou o Mac: Windows 10 merecia segunda chance (com Linux completo numa VM para desenvolver), Linux nativo é ótimo para dev web, e a Apple parecia ter abandonado o Mac; escolha hardware pelo perfil, não por lealdade.

## Quando a LLM deve consultar este cartão
- O PM pergunta qual notebook comprar e com qual sistema.
- Explicar por que Docker no Mac/Windows não é "mais rápido que VM".
- Decidir entre dual boot, VM e WSL.
- Segurança básica de estação Windows.

## Regras práticas
1. Escolha por perfil: profissional comum → máquina de entrada (i5, 8 GB, SSD 256 GB na época); trabalho pesado (vídeo, 3D) → GPU e mais RAM; designer que desenha → tela com caneta; dev full-time → notebook com bom suporte Linux (Dell XPS 13 na época). [A] Em 2026, para dev: 16-32 GB de RAM e SSD de 512 GB+. [C]
2. Desenvolvedores devem evitar hardware muito proprietário (Surface): drivers Linux faltam. [A]
3. Docker só é "nativo" no Linux; no Windows e no Mac ele roda dentro de uma VM Linux, então não é mágica de velocidade. [A]
4. Dual boot só se os usos forem totalmente separados (trabalho num, jogos noutro); para usar apps dos dois mundos ao mesmo tempo, use VM (ou, hoje, WSL2). [A]
5. Hyper-V (em 2017) era voltado a servidores e ruim de gráficos; para desktop, VirtualBox/VMware. [A] (O WSL2 roda sobre Hyper-V sem esse problema. [C])
6. Windows: criptografe o disco (BitLocker), faça backup frio frequente, nunca mexa no Registro nem use "limpadores" (CCleaner), agende atualizações. [A]
7. Rodar dois sistemas ao mesmo tempo exige hardware top (núcleos e RAM); não faça em máquina básica. [A]
8. Não seja leal a marcas; analise fatos e mude quando o fornecedor abandonar seu caso de uso. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Windows 10 merece segunda chance | Atualizações sólidas, recuperação em camadas, Office superior | 2017 | Sim (Windows 11 em 2026) [C] |
| macOS chegou ao fim; Mac virou runtime do Xcode | Foco em iPhone/iPad, touch bar | 2017 | Não se confirmou: Apple Silicon (2020) [C] |
| WSL (1) é lento demais no sistema de arquivos; use VirtualBox | I/O uma ordem de grandeza mais lento | 2017 | Superado pelo WSL2 (2019) |
| Office no Windows > tudo (LibreOffice, Google Docs, Pages) | Uso real | 2017 | Em grande parte |
| Linux é ótimo para dev web (Ubuntu ou Manjaro/Arch) | — | 2017 | Sim |
| Linux é medíocre para criação de conteúdo | Ferramentas por engenharia reversa | 2017 | Melhorou (Blender, DaVinci, Krita) [C] |
| Electron é pesado como a praga | RAM | 2017 | Ainda verdade |
| Recomenda antivírus de terceiros (Avast) | — | 2017 | Em 2026, o Microsoft Defender embutido basta para a maioria [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Surface Book 2 / Surface Pro | Notebook-tablet com caneta | Designers/ilustradores | Dev que quer Linux | Windows | Linha Surface continua [C] |
| Dell XPS 13/15 | Notebook | Dev (13), pesado (15) | — | Windows/Linux | Linha continua (renomeada em 2025) [C, conferir] |
| Razer Blade, HP Spectre, Lenovo Yoga, MacBook Pro 2017 | Comparados | — | — | — | Modelos antigos |
| Windows 10 + VirtualBox (Manjaro GNOME) | Setup de dev dele | 2017 | — | Windows | Use WSL2 [C] |
| WSL1 | Linux no Windows | — | Projetos com muito I/O (2017) | Windows | WSL2 [C] |
| Docker | Containers | Linux nativo | Achar que é mais rápido que VM fora do Linux | — | Atual |
| Hyper-V | Virtualização de servidor | Servidores | Desktop gráfico (2017) | Windows | Base do WSL2 [C] |
| BitLocker | Criptografia | Sempre (Windows Pro) | — | Windows | Atual |
| CCleaner | "Limpar" registro | Nunca | — | Windows | — |
| Tilix | Terminal estilo iTerm2 | Linux | — | Linux | Pouco mantido; Ghostty/WezTerm/Kitty [C] |
| Electron | Apps desktop em JS | — | Quando há nativo | — | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser Docker no Mac "porque é mais leve que VM", ele explicaria que por baixo é uma VM. [A]
- Se o PM precisar de Photoshop e Linux ao mesmo tempo, ele evitaria dual boot. [A]
- Se a máquina de dev é Windows, ele hoje usaria WSL2 (ver Akitando #60). [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** escolha por perfil, Docker = VM fora do Linux, sem lealdade a marcas, cuidados de segurança.
- **Discordo / alternativa:** o fim do Mac não aconteceu; em 2026, MacBook Air/Pro com Apple Silicon é excelente para dev web, com bateria muito superior. Para o PM: Mac, Linux ou Windows + WSL2 são todos viáveis. [C]

## Termos explicados para o PM
- **Host/convidado:** o sistema principal (host) roda outro sistema dentro de uma máquina virtual (convidado).
- **Dual boot:** escolher qual sistema iniciar ao ligar; só um roda por vez.
- **Registro do Windows:** banco de configurações do sistema; mexer nele sem saber quebra o Windows.

## Ligações
- Off-Topic: Por que Estamos Todos Migrando para Longe da Apple? · https://akitaonrails.com/2017/01/12/off-topic-por-que-estamos-todos-migrando-para-longe-da-apple/
- Rodando Arch Linux sobre o Windows 10! · https://akitaonrails.com/2018/04/29/rodando-arch-linux-sobre-o-windows-10/
- [Akitando] #56 - Falando um pouco de MAC, LINUX e WINDOWS · https://akitaonrails.com/2019/07/24/akitando-56-falando-um-pouco-de-mac-linux-e-windows-qual-eu-devo-escolher/
