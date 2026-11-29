# Removendo DRM de ebooks de Kindle em 2026

- **Fonte:** https://akitaonrails.com/2026/07/30/removendo-drm-de-ebooks-de-kindle-em-2026/
- **Data:** 30/07/2026 (atualizado em 19/08/2026) · **Tipo:** tutorial / ensaio
- **Situação em 2026:** Atual · o método depende de versões de ferramentas comunitárias que mudam a cada atualização do app da Amazon; o princípio (preservar o que comprou, em formato aberto, com backup testado) dura. Atenção legal: contornar DRM é proibido em vários países mesmo para livros comprados; o próprio Akita manda verificar a lei local.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Depois que a Amazon tirou o download via USB (fev/2025), ele recuperou 106 livros comprados convertendo-os para EPUB com Calibre e plugins comunitários, usando uma VM Windows descartável dentro do Linux, porque "se não está na sua máquina, não é seu".

## Quando a LLM deve consultar este cartão
- O PM quer preservar conteúdo digital comprado (livros, mídia) fora de uma plataforma.
- Explicar formatos de ebook (AZW/AZW3, KFX, EPUB) e diferença entre formato e DRM.
- Usar uma VM Windows descartável a partir do Linux para uma tarefa pontual.
- Lidar com conflito entre gerenciador de versões (mise) e apps que dependem do Python do sistema.
- Guardar arquivos de chave sensíveis.

## Regras práticas
1. Formato ≠ DRM: o formato empacota o conteúdo; o DRM é a trava por cima. Guarde em formato aberto (EPUB, padrão W3C). [A]
2. Antes de seguir tutorial antigo, confira a data: o caminho de 2024 (Kindle for PC antigo + serial do aparelho) "já acabou"; ferramentas precisam bater com a versão atual do app. [A]
3. Teste com um item antes do lote; valide o resultado (abrir, conferir capa, índice, imagens) antes de apagar originais. "Backup que nunca foi testado é só torcida organizada." [A]
4. Baixe ferramentas só da fonte oficial/release do projeto e confira o SHA-256; nunca DLL avulsa nem executável de mirror. [A]
5. Arquivos de chave derivados da sua conta são segredos: permissão 0600, cópia criptografada (SOPS + age) e nunca em repositório, nem privado. [A]
6. Para tarefa que exige Windows, use VM descartável (no Omarchy, `omarchy-windows-vm`, baseada em dockur/windows: QEMU/KVM em container), em vez de dual boot; habilite TPM 2.0 se o app exigir. [A]
7. Se um app do sistema quebra com erro de módulo Python, verifique se um shim do mise entrou antes de `/usr/bin` no PATH e lance-o com o PATH do sistema. [A]
8. Não jogue fora hardware antigo bom (Kindle): há comunidades de jailbreak/KOReader. [A]
9. Limite ético: só o que você comprou; não Kindle Unlimited, empréstimos ou livros de terceiros; verifique a legislação. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| DRM não impede pirataria; só atrapalha quem pagou | Livros populares saem em torrent no lançamento | 2026 | Opinião comum; contestada por editoras [C] |
| Compra digital virou aluguel por prazo indefinido | Remoção de 1984 (2009), edições alteradas, fim do USB | 2009–2026 | Fatos citados + opinião |
| Quer preservar a edição que comprou | Capas e textos mudam remotamente | 2026 | Princípio dele |
| A opção de EPUB/PDF para livros sem DRM (jan/2026) não resolve | Depende da editora | 2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Calibre | Biblioteca e conversão de ebooks | Sempre | Pacote de site aleatório | Linux/Mac/Win | Atual |
| DeDRM (fork Satsuoni) + KFX Input | Plugins comunitários | Só onde for legal | Versão desatualizada | Calibre | Pré-release, muda sempre |
| omarchy-windows-vm / dockur/windows | VM Windows em container | Tarefa pontual Windows | — | Linux | Atual |
| SOPS + age | Guardar segredos criptografados | Chaves, tokens | — | Todos | Atual |
| EPUB | Formato aberto | Arquivar | — | — | Atual |
| KOReader, Kindle Modding | Reaproveitar Kindles | Hardware antigo | — | E-readers | Atual |

## Receitas e comandos
```bash
sudo pacman -S calibre
env PATH="/usr/bin:$PATH" /usr/bin/python3 /usr/bin/calibre   # se o mise atrapalhar o Python
sha256sum arquivo-baixado.zip                                 # conferir integridade
omarchy-windows-vm install                                    # VM Windows descartável
chmod 600 arquivo-de-chave                                    # segredo
```
- O passo a passo de contorno do DRM está no post original; a LLM deve avaliar a legalidade no país do usuário antes de reproduzi-lo. [C]

## Como o Akita decidiria (heurísticas)
- Se o PM depende de uma plataforma para acessar algo que comprou, ele buscaria uma cópia local em formato aberto. [A]
- Se a tarefa exige Windows uma vez, VM descartável. [A]
- Se há um arquivo de chave, criptografar e separar do resto do backup. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** formato aberto, teste antes do lote, checagem de hash, cuidado com segredos.
- **Concordo em parte:** a defesa do contorno de DRM esbarra em leis (no Brasil, a Lei de Direito Autoral protege medidas técnicas; nos EUA, a DMCA): o risco é do usuário. Alternativa legal: preferir lojas DRM-free e editoras que oferecem EPUB sem trava. [C]
- **Discordo / alternativa:** nada técnico.

## Correções
Nenhuma factual relevante (o post traz marcadores de screenshots pendentes no original).

## Termos explicados para o PM
- **DRM:** trava digital que limita onde um arquivo comprado pode ser aberto.
- **EPUB:** formato aberto de livro digital, como um pequeno site empacotado.
- **VM descartável:** computador virtual criado só para uma tarefa e depois apagado.
- **SHA-256:** "impressão digital" do arquivo para conferir que é o mesmo.

## Ligações
- Meu "Netflix Pessoal" com Docker Compose (2024)
- Backup de Gmail pra Maildir em Linux (2026)
- Instalando Omarchy 2.0 do Zero (2025)
