# [Akitando] #60 - Entendendo WSL 2 | E uma curta história sobre Windows NT

- **Fonte:** https://akitaonrails.com/2019/09/04/akitando-60-entendendo-wsl-2-e-uma-curta-historia-sobre-windows-nt/ · vídeo https://www.youtube.com/watch?v=28jHuWBi72w
- **Data:** 04/09/2019 · **Tipo:** transcrição Akitando #60 (história + tutorial)
- **Situação em 2026:** Atual na conclusão (WSL2 = Linux real numa VM leve do Hyper-V; ótimo para dev web no Windows; integração com VS Code) e Datado nas limitações citadas (sem systemd, sem GPU, X server externo, exigir Insider/Pro): WSL2 ganhou systemd (2022), GPU/CUDA (2020-2021), WSLg para GUI (Windows 11) e roda no Windows Home.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Depois de décadas de tentativas (Xenix, subsistema POSIX, SFU, Cygwin, coLinux, WSL1), o WSL2 roda um kernel Linux real numa VM leve do Hyper-V: compatibilidade total para dev web no Windows, integrado ao VS Code e ao localhost, sem vantagem real para quem já usa VMware/VirtualBox.

## Quando a LLM deve consultar este cartão
- O PM usa Windows e vai desenvolver web (Rails, Node, Python, Postgres, Docker).
- Explicar diferença entre WSL1, WSL2, Cygwin, VM, Wine.
- Problemas de serviços que não sobem automaticamente no WSL.
- Projetos de machine learning com GPU no Windows.
- Escolher entre PowerShell e Bash.

## Regras práticas
1. Para dev web no Windows (Postgres, Redis, NGINX, Node, Rails, Elixir), use WSL2; servidores dentro dele aparecem no `localhost` do Windows. [A]
2. Use VS Code com a extensão Remote - WSL: editor no Windows, arquivos e terminal dentro do Linux. [A]
3. Instale a distro (Ubuntu pela loja; Arch via ArchWSL) e depois siga o mesmo setup do Linux: `apt update/upgrade`, build-essential, asdf, chaves GPG dos plugins. [A]
4. Leia os erros e instale as dependências que faltam (o vídeo mostra os "oops" reais: build-essential, sqlite3, chaves GPG do Node). [A]
5. Sem systemd (2019), suba daemons manualmente (ex.: dockerd). [A] Em 2026, ative systemd em `/etc/wsl.conf` (`[boot] systemd=true`) ou use Docker Desktop com backend WSL2. [C]
6. Para machine learning com GPU, prefira Linux nativo/dual boot (2019). [A] Em 2026, CUDA funciona no WSL2. [C]
7. Se você já desenvolve bem em VM (VirtualBox/VMware), o WSL2 não traz grande vantagem além do suporte oficial e menos recursos reservados. [A]
8. Prefira rodar Node, PHP, Python dentro do WSL a usar as versões nativas do Windows. [A]
9. PowerShell é tecnicamente excelente (pipe de objetos, .NET) para administrar Windows; Bash/GNU para o mundo Linux. [A]
10. Mantenha os projetos no sistema de arquivos do Linux (não em /mnt/c) para desempenho. [C]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| WSL2 é excelente para dev web e, com VS Code, um pacote atraente | Kernel real, VM leve, localhost | 2019 | Sim, consenso em 2026 [C] |
| Gostava mais da ideia do WSL1 (integração real), mas era impraticável | Emular kernel é difícil | 2019 | Sim |
| PowerShell pode ser superior ao Bash em vários aspectos | Pipe de objetos | 2019 | Opinião técnica válida |
| Windows NT 3.5 era o mais estável (menor kernel) | Drivers voltaram ao Ring-0 no NT 4 | 2019 | Histórico |
| X410 (pago) como servidor X | Gosto | 2019 | WSLg dispensa [C] |
| Usa WSL2 numa máquina e VMware noutra | — | 2019 | Contexto pessoal |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| WSL2 (Hyper-V leve, kernel MS, 9P) | Linux no Windows | Dev web no Windows | — | Windows 10/11 | Atual, padrão [C] |
| WSL1 (pico processes) | Tradução de syscalls | — | Projetos com I/O pesado | Windows | Ainda disponível, legado [C] |
| Xenix, subsistema POSIX, SFU/Interix, coLinux | Unix no Windows (histórico) | — | — | — | Mortos |
| Cygwin | Ferramentas GNU compiladas para Windows | Casos pontuais | Ambiente de dev completo | Windows | Existe (MSYS2/Git Bash também) [C] |
| Wine / Proton | Apps Windows no Linux | Jogos, apps pontuais | — | Linux | Atuais |
| PowerShell (Core) | Shell de objetos | Administrar Windows; multiplataforma | — | Win/Linux/Mac | Atual (PowerShell 7) [C] |
| Windows Terminal | Terminal moderno | Sempre no Windows | cmd antigo | Windows | Atual, padrão no 11 [C] |
| VcXsrv, Xming, X410 | Servidor X | WSL 2019 | — | Windows | WSLg nativo [C] |
| VS Code + Remote WSL | Editor | Dev no WSL | — | Windows | Atual |
| ArchWSL, Pengwin, Ubuntu, Fedora, openSUSE | Distros WSL | — | — | WSL | Atuais |
| Docker no WSL2 | Containers | Dev | — | WSL2 | Docker Desktop ou dockerd com systemd [C] |
| Rails 6 + webpacker + yarn | Demo | 2019 | — | — | Rails 8 usa importmap/propshaft [C] |

## Receitas e comandos
```powershell
# 2019 (Insider); em 2026 basta: wsl --install
Enable-WindowsOptionalFeature -Online -FeatureName VirtualMachinePlatform
wsl --set-default-version 2
```
```bash
export WSL_HOST=$(tail -1 /etc/resolv.conf | cut -d ' ' -f2)   # 2019, X server externo
export DISPLAY=$WSL_HOST:0
```
```ini
# [C] /etc/wsl.conf em 2026
[boot]
systemd=true
```

## Como o Akita decidiria (heurísticas)
- PM no Windows querendo Rails/Node: WSL2 + Ubuntu + VS Code. [A]
- PM com ML pesado em GPU: Linux nativo (2019); hoje testar WSL2 com CUDA. [A + C]
- Quem já tem VM funcionando: não precisa migrar. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** WSL2 como caminho padrão para dev no Windows; desenvolver dentro do Linux.
- **Atualização:** a maioria das limitações listadas foi resolvida (systemd, GPU, GUI, Windows Home). Este é o setup mais simples para o PM se ele ficar no Windows. [C]

## Termos explicados para o PM
- **WSL2:** um Linux de verdade rodando escondido dentro do Windows, numa máquina virtual leve.
- **Kernel:** o núcleo do sistema operacional, que conversa com o hardware.
- **systemd:** programa que liga os serviços (banco, Docker) quando o Linux inicia.
- **Servidor X:** programa que desenha as janelas de apps gráficos Linux.

## Ligações
- O Ano do Linux no Desktop, pela Microsoft?? · https://akitaonrails.com/2016/04/12/o-ano-do-linux-no-desktop-pela-microsoft/
- Rodando Arch Linux sobre o Windows 10! · https://akitaonrails.com/2018/04/29/rodando-arch-linux-sobre-o-windows-10/
- [Akitando] #54 - O Guia DEFINITIVO de UBUNTU · https://akitaonrails.com/2019/07/12/akitando-54-o-guia-definitivo-de-ubuntu-para-devs-iniciantes/
- [Akitando] #48 - Entendendo "Devops" (Parte 2) · https://akitaonrails.com/2019/04/17/akitando-48-entendendo-devops-para-iniciantes-em-programacao-parte-2-serie-comecando-aos-40/
