# [Off-Topic] Comprei meu primeiro Mac, e agora?

- **Fonte:** https://akitaonrails.com/2009/07/19/off-topic-comprei-meu-primeiro-mac-e-agora/
- **Data:** 19/07/2009 (revisado em 20/04/2012) · **Tipo:** tutorial
- **Situação em 2026:** Datado · os conceitos do macOS (Unix BSD, ⌘, Spotlight, .app como pasta, plist, /Volumes, Homebrew, FileVault) continuam, mas muitos detalhes (Dashboard, Exposé, Leopard/Lion, Growl, Perian, TextMate) mudaram ou morreram; Macs agora usam Apple Silicon.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Trocar de Windows para Mac é mudança de paradigma: aceite a curva de 1-2 semanas, aprenda os atalhos e o modelo Unix do macOS, ative segurança (FileVault, firewall) e use Homebrew para ferramentas de desenvolvimento.

## Quando a LLM deve consultar este cartão
- O PM vai usar um Mac para desenvolver e precisa de setup inicial.
- Instalar ferramentas open source (Git, PostgreSQL, Redis) no macOS.
- Explicar diferenças Windows × macOS (instalação de apps, preferências, sistemas de arquivos).

## Regras práticas
1. Ao migrar de sistema, force-se a aprender o jeito novo nas primeiras semanas em vez de procurar o equivalente do antigo. [A]
2. Primeira coisa num Mac novo: atualizar o sistema. [A]
3. Ative a criptografia de disco (FileVault 2) e guarde a chave de recuperação em local seguro; perdê-la é perder os dados. [A]
4. Ative o firewall em modo lista branca (em versões antigas ele vinha desligado). [A]
5. Para ferramentas de desenvolvimento open source no macOS, use Homebrew; evite MacPorts e Fink. Instale as ferramentas de compilação da Apple (Xcode / Command Line Tools). [A] Em 2026, `xcode-select --install` basta para a maioria. [C]
6. Para rodar Windows ou Linux no Mac, prefira virtualização (VirtualBox, Parallels, VMware Fusion) ao Boot Camp. [A] Em Apple Silicon, Boot Camp não existe e VirtualBox é limitado; use Parallels, VMware Fusion, UTM ou OrbStack para Linux. [C]
7. Para copiar apps entre Macs, compacte (zip/DMG): pendrives FAT não preservam permissões Unix nem resource forks. [A]
8. Aplicativo com comportamento estranho: apague o .plist de preferências dele em ~/Library/Preferences. [A]
9. Aumente a velocidade de repetição do teclado ao máximo (útil para quem programa). [A]
10. Antes de mudança drástica (upgrade de sistema), faça imagem completa do disco (SuperDuper!) além do Time Machine. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Mac é seguro por arquitetura, não por market share | Usuário precisa autorizar ações com senha | 2009 | Em parte: malware para macOS cresceu; Gatekeeper e SIP ajudam [C] |
| Não existe Registry, logo menos manutenção | Preferências em plist por app | 2009 | Sim |
| Falta um gerenciador de pacotes padrão; use Homebrew | MacPorts/Fink desatualizados | 2009-2012 | Sim, Homebrew é o padrão de fato [C] |
| Keynote melhor que PowerPoint | — | 2009 | Gosto pessoal |
| TextMate é seu editor preferido | — | 2009 | Ele muda para Vim/Sublime e depois VS Code (ver cartão de 2014) |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Homebrew | Instalar Git, PostgreSQL, Redis etc. | Sempre no Mac de dev | — | macOS (também Linux) | Atual |
| MacPorts, Fink | Pacotes | — | Evitar (A) | macOS | MacPorts ainda existe; Fink morto [C] |
| FileVault 2 | Criptografia total do disco | Sempre | — | macOS | Atual (ativado por padrão em Macs novos) [C] |
| Time Machine / SuperDuper! | Backup / clone bootável | Antes de upgrades | — | macOS | Time Machine atual; clones bootáveis complicados desde o volume de sistema selado [C] |
| VirtualBox, Parallels, VMware Fusion | Rodar outro SO | Testar Windows/Linux | — | macOS | VirtualBox fraco em Apple Silicon [C] |
| Boot Camp | Dual boot Windows | — | Preferir VM (A) | Macs Intel | Inexistente em Apple Silicon [C] |
| TextMate, MacVim | Editor | Programar | — | macOS | TextMate nicho; VS Code/Vim/Neovim [C] |
| 1Password | Senhas | Sempre | — | Multiplataforma | Atual |
| rsync / ChronoSync | Sincronizar pastas | Backup entre discos | — | Unix | rsync atual |
| Growl, Perian, Flip4Mac, Onyx, MacUpdate Desktop | Utilitários | — | — | macOS antigo | Obsoletos ou desnecessários [C] |

## Receitas e comandos
- `brew install git` (instala Git via Homebrew). [A]
- Rede Windows no Finder: ⌘+K e `smb://servidor.dominio/pasta`. [A]
- Recovery: segurar ⌘+R no boot (Intel). [A] Em Apple Silicon, segure o botão de ligar. [C]

## Como o Akita decidiria (heurísticas)
- Se o PM comprar um Mac para programar, ele indicaria Homebrew + terminal + editor, e FileVault ligado. [D]
- Se o PM precisar de Windows no Mac, ele indicaria máquina virtual, não dual boot. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** Homebrew, criptografia, backup antes de mudanças, aprender o paradigma novo.
- **Concordo em parte:** "Mac não precisa de antivírus": reduzido, mas não zero.
- **Discordo / alternativa:** muitas recomendações de apps estão mortas; não as siga sem conferir. O próprio Akita trocou Mac por Linux em 2016-2017 (ver cartões de 2015-2017).

## Termos explicados para o PM
- **DMG:** imagem de disco; abre como um pendrive virtual com o app dentro para arrastar à pasta Aplicativos.
- **Gerenciador de pacotes:** programa que instala e atualiza outros programas por comando (ex.: `brew install`).
- **Resource fork:** metadado extra de arquivos do Mac que outros sistemas de arquivos não entendem.

## Ligações
- [Off-Topic] Comprei meu primeiro Mac, e agora? (Edição 2012) · https://akitaonrails.com/2012/04/20/off-topic-comprei-meu-primeiro-mac-e-agora-edicao-2012/
- Situação Brasil: No Macs for the Rest of Us · https://akitaonrails.com/2015/11/10/situacao-brasil-no-macs-for-the-rest-of-us/
