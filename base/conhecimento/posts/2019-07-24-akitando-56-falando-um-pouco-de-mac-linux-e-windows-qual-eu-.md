# [Akitando] #56 - Falando um pouco de MAC, LINUX e WINDOWS | Qual eu devo escolher?

- **Fonte:** https://akitaonrails.com/2019/07/24/akitando-56-falando-um-pouco-de-mac-linux-e-windows-qual-eu-devo-escolher/ · vídeo https://www.youtube.com/watch?v=brIQSA8FtDo
- **Data:** 24/07/2019 · **Tipo:** transcrição Akitando #56
- **Situação em 2026:** Atual na matriz de decisão (perfil → sistema; não precisa de máquina cara; Linux para PC fraco; Mac só obrigatório para iOS; WSL2 como virada para Windows) e Histórico nas narrativas (OS X, PowerPC→Intel, compositing). Envelheceu: Apple Silicon (2020) e o fim dos teclados butterfly mudaram a avaliação do Mac.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Para quem tem dinheiro, tanto faz Mac, Linux ou Windows; sem dinheiro, PC com Linux (verificando compatibilidade); Mac só é obrigatório para iOS (e usado serve); Windows com WSL2 vira opção séria; ele usa Windows por suporte a Office/Adobe, sem lealdade a marca.

## Quando a LLM deve consultar este cartão
- O PM pergunta "Mac, Linux ou Windows?".
- Escolher distro conforme perfil (iniciante, avançado, máquina fraca).
- Explicar por que veteranos odeiam Windows ou amam Mac (contexto histórico).
- Avaliar segurança de Windows moderno.

## Regras práticas
1. PC fraco: instale Linux para tirar o máximo da máquina; distro leve (Lubuntu, Puppy) e ajustes de escalonador (MuQSS/BFQ) e swappiness. [A]
2. Sem necessidade de Microsoft Office, Adobe ou iOS: qualquer PC com boa distro Linux é a primeira escolha. [A]
3. iOS obriga Mac; um MacBook usado de alguns anos serve. [A]
4. Prefira distros maduras com grande ecossistema (Debian/Ubuntu, Fedora/RHEL, Arch); Debian é estável mas com pacotes antigos. Para aprender a fundo: Arch; hardcore: Slackware, Gentoo. [A]
5. Antes de comprar notebook para Linux, pesquise a compatibilidade do modelo. [A]
6. Windows 10 em 64 bits moderno é seguro o bastante: ASLR, Defender (com Hyper-V), Windows Sandbox para abrir coisas suspeitas. [A]
7. Só recomende ferramentas que você já usou como principal por um tempo. [A]
8. Não tenha lealdade a marcas; o mercado anda em ciclos. [A]
9. Veteranos falam mal de Windows pelo XP e bem do Mac pela fase de ouro (2005-2012); desconte o viés histórico. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Usa Windows 10 por suporte (Office, Adobe CC) em máquinas parrudas; recomenda Linux como principal | Não é mais programador em tempo integral | 2019 | Contexto pessoal; depois volta ao Linux (Arch) [C, conferir] |
| Mac tem a melhor consistência visual (HIG); Linux e Windows misturam toolkits | — | 2019 | Sim |
| Apple fez o melhor trabalho de 2000 a 2009 (OS X, Intel, Quartz, LLVM); depois sentou nos louros; teclados butterfly foram a pior construção | — | 2019 | Histórico; Apple Silicon recuperou [C] |
| WSL2 será a grande virada para devs no Windows | VM Hyper-V leve, recursos sob demanda | 2019 | Confirmado [C] |
| Pop!_OS não o agradou; Deepin é bonito | Gosto | 2019 | Deepin tem ressalvas de origem/telemetria; conferir [C] |
| Proton roda a maioria dos jogos no Linux | — | 2019 | Sim, ainda mais com Steam Deck [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Ubuntu, Mint, Elementary, Pop!_OS, Deepin | Distros derivadas de Debian | Iniciantes | — | Linux | Atuais |
| Fedora/CentOS | RHEL | Desktop/servidor | CentOS (encerrado 2021) [C] | Linux | Fedora atual; Rocky/Alma substituem CentOS [C] |
| Arch/Manjaro, Slackware, Gentoo | Distros para aprender | Estudo | Iniciante com pressa | Linux | Atuais |
| Lubuntu, Puppy Linux | PC fraco | Hardware antigo | — | Linux | Atuais |
| CFS/MuQSS, CFQ/BFQ | Escalonadores | Ajuste fino | — | Linux | CFS substituído por EEVDF (6.6); BFQ/mq-deadline [C] |
| Windows 10 + WSL2, Defender, Sandbox | Dev no Windows | Quem precisa de Office/Adobe | — | Windows | Windows 11 [C] |
| macOS, Xcode | iOS | Obrigatório para iOS | — | Mac | Atual |
| Steam Proton | Jogos no Linux | — | Jogos com anti-cheat restritivo [C] | Linux | Atual |
| Homebrew, CocoaPods | Pacotes no Mac/iOS (em Ruby) | — | — | Mac | Atuais (SPM também) [C] |

## Como o Akita decidiria (heurísticas)
- Orçamento curto → PC + Ubuntu/Manjaro; dinheiro sobrando → qualquer um; iOS → Mac (pode ser usado). [A]
- Se o PM precisa de Office/Adobe e programa web → Windows + WSL2. [D, coerente com #60]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** perfil decide; sem lealdade; Linux para hardware modesto.
- **Atualização:** em 2026 Macs Apple Silicon voltaram a ser referência de notebook para dev (bateria, desempenho); a escolha do PM pode ser qualquer uma das três. [C]

## Termos explicados para o PM
- **Compositing:** o sistema desenha cada janela separada e monta a tela com a placa de vídeo (animações suaves).
- **ASLR:** embaralha endereços de memória para dificultar ataques.
- **HIG:** guia de interface da Apple que deixa apps consistentes.

## Ligações
- [Akitando] #54 - O Guia DEFINITIVO de UBUNTU · https://akitaonrails.com/2019/07/12/akitando-54-o-guia-definitivo-de-ubuntu-para-devs-iniciantes/
- Da Microsoft para a Apple e de Volta · https://akitaonrails.com/2017/11/21/da-microsoft-para-a-apple-e-de-volta/
- [Akitando] #60 - Entendendo WSL 2 · https://akitaonrails.com/2019/09/04/akitando-60-entendendo-wsl-2-e-uma-curta-historia-sobre-windows-nt/
