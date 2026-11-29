# Meu Novo Blog - Como Eu Fiz

- **Fonte:** https://akitaonrails.com/2025/09/10/meu-novo-blog-como-eu-fiz/ · repositório: https://github.com/akitaonrails/akitaonrails.github.io
- **Data:** 10/09/2025 · **Tipo:** post (relato + receitas)
- **Situação em 2026:** Atual · migração do blog de Rails/Postgres/Heroku para site estático (Hugo + tema Hextra) com deploy automático; é a base deste próprio acervo.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
O blog perfeito não existe: escreva ("just write"), use o mais simples que funciona (gerador de site estático, Markdown no Git, deploy automático grátis), e automatize os atritos do seu fluxo (script de índice, upload para S3 pelo menu do gerenciador de arquivos).

## Quando a LLM deve consultar este cartão
- O PM quer um blog, site institucional, documentação ou portfólio.
- Decidir entre CMS com banco (WordPress/Rails) e site estático.
- Configurar deploy automático de site (GitHub Actions, Netlify, GitHub Pages).
- Automatizar upload de arquivos para S3 e outros atritos de rotina.
- Motivar o hábito de escrever/documentar.

## Regras práticas
1. Não gaste semanas criando a engine ideal; você vai trocar de engine várias vezes (ele trocou meia dúzia em 20 anos). O que importa é o conteúdo. [A]
2. Escreva primeiro para você mesmo: o blog é "backup do cérebro"; anote passo a passo o que fez para poder refazer daqui a anos. [A]
3. Escrever treina comunicação; trate cada comentário como um teste que falhou e mostra o que corrigir. [A]
4. Para blog pessoal, use gerador de site estático (Hugo, Jekyll): Markdown em arquivos, sem banco, sem servidor para manter, hospedagem grátis. Ele saiu do Rails por cansaço de atualizar versões, fazer deploy e backup de banco. [A]
5. Se odeia front-end, use um tema pronto e bem feito (Hextra) e um template inicial. [A]
6. Conteúdo público pode ficar em repositório aberto: recebe correções por pull request. [A]
7. Ao migrar, preserve as URLs antigas para não perder o Google. Apague posts obsoletos que não fazem mais sentido. [A]
8. Automatize o deploy: `git push` dispara o build (Actions) e publica (Netlify, grátis para sites pequenos). [A]
9. Tire complexidade que o tamanho não exige (CloudFront/CDN para um site pequeno). [A]
10. Transforme passos manuais chatos em automação no lugar onde você já está (script do Nautilus: botão direito → enviar ao S3 → URL na área de transferência, com notificação). [A]
11. Documente bugs conhecidos do seu script e convide correções em vez de esconder. [A]
12. Post de blog não é documentação nem TCC: o mínimo de texto para o máximo de informação, de um jeito que você goste de reler. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Programadores são péssimos comunicadores | Falam só para si (post de 2013) | 2013–2025 | Sim, como alerta |
| Site estático é o jeito mais prático para programador blogar | Sem banco/servidor | 2025 | Sim |
| Escolheu Netlify só para aprender; é grátis | Curiosidade | 2025 | Ok |
| Nautilus > Dolphin/Thunar (parece Finder) | Gosto | 2025 | Pessoal |
| "Fiz em Ruby porque quis" | Liberdade de escolha para scripts pessoais | 2025 | Sim, para script pessoal [D] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Hugo (Go) + tema Hextra | Site estático | Blog, docs | Site com login/dados dinâmicos | Todos | Atual |
| Jekyll | Site estático (Ruby) | Alternativa | — | Todos | Atual |
| Netlify / GitHub Pages | Hospedagem estática | Sites pequenos (grátis) | — | Nuvem | Atual |
| GitHub Actions | Build/deploy automático | Sempre | — | GitHub | Atual |
| AWS S3 (+ aws-cli) | Guardar imagens | Uploads | CDN se não precisa | Nuvem | Atual |
| Nautilus scripts, wl-copy, notify-send | Automação no desktop | Wayland/GNOME/Omarchy | — | Linux | Atual |
| grim + slurp + satty, Pinta | Screenshots no Wayland, edição | Omarchy | Ferramentas só-X11 | Linux | Atual |
| Rails + ActiveAdmin + Postgres + Heroku | Engine antiga | — | Blog simples | — | Abandonada por ele |

## Receitas e comandos
```bash
hugo new site meu-blog ; hugo server --buildDrafts --disableFastRender   # localhost:1313
cd content && ruby generate_index.rb && cd ..                            # índice (script dele)
git add . && git commit -m "novo post" && git push origin master         # dispara o deploy
mkdir -p ~/.local/share/nautilus/scripts                                 # script "Send to AWS S3"
sleep 10 && grim -g "2813,948 2560x1440" ~/Pictures/Screenshots/x.png    # screenshot com timer
```
- Estrutura do post: `content/AAAA/MM/DD/slug/index.md` com front matter (title, date, slug, tags, draft). [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um blog/site de conteúdo, ele faria site estático com tema pronto e deploy por git push, não um sistema com banco. [A]
- Se o PM travar tentando deixar o site perfeito antes de escrever, ele mandaria publicar e iterar. [A]
- Se uma tarefa manual se repete, ele criaria um script integrado ao fluxo. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** "just write", site estático, deploy automático, automação de atritos.
- **Concordo em parte:** bucket S3 com leitura pública direta funciona, mas exige cuidado com permissões e custo de tráfego; para imagens de blog, guardar no próprio repositório ou usar CDN gratuita é mais simples. [C]
- **Discordo / alternativa:** nada.

## Correções
| No original | Correto |
|---|---|
| A GitHub Action mostrada "manda pro Netlify direto" | O workflow exibido é o modelo de deploy para GitHub Pages (`actions/deploy-pages`); integração com Netlify costuma ser pelo próprio Netlify ligado ao repositório ou por outra action [C] |
| Caminho do post `content/09/10/...` | Falta o ano: `content/2025/09/10/...` (como nos demais posts do repositório) |
| Bug do `generate_index.rb` atribuído ao agrupamento por mês | Ele mesmo explica: posts do mesmo dia saem fora de ordem porque a data não tem hora; ordenar pelo timestamp do front matter resolveria |

## Termos explicados para o PM
- **Site estático:** páginas HTML prontas, geradas antes; sem banco de dados nem servidor de aplicação.
- **Gerador de site estático (Hugo):** programa que transforma arquivos Markdown em site.
- **Deploy automático:** publicar sozinho a cada `git push`.
- **Bucket S3:** "pasta" na nuvem da Amazon para guardar arquivos.

## Ligações
- Como Contribuir no Blog do AkitaOnRails usando Docker (2025)
- [Akitando #112] Heroku (2022)
