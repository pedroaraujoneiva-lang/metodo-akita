# [Akitando] #39 - A História do Front-End para Iniciantes em Programação | Série "Começando aos 40"

- **Fonte:** https://akitaonrails.com/2019/02/13/akitando-39-a-historia-do-front-end-para-iniciantes-em-programacao-serie-comecando-aos-40/ · vídeo https://www.youtube.com/watch?v=VKmPGmFY7H4
- **Data:** 13/02/2019 · **Tipo:** transcrição Akitando #39
- **Situação em 2026:** Atemporal · a história (DNS, HTTP, CGI, PHP/ASP, CSS, guerra dos navegadores, AJAX, jQuery, Sass, CoffeeScript, HTML5, frameworks JS, apps híbridos) e o método "para entender uma tecnologia, estude sua história" não envelhecem; a lista do "estado atual" (2019) precisa de complemento.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
A "sopa de letrinhas" do front-end só faz sentido pela história da web: cada ferramenta nasceu para resolver um problema da sua época (layout copiado em 10 páginas → templates; incompatibilidade entre navegadores → jQuery; CSS difícil → Sass; JS ruim → CoffeeScript; muitos arquivos → pipelines; apps complexos → frameworks como React/Angular/Ember); para escolher o que estudar, pergunte que problema a tecnologia resolve e se ainda é a melhor solução.

## Quando a LLM deve consultar este cartão
- **Explicar ao PM como a web funciona** (DNS, portas, servidor web × servidor de aplicação).
- PM confuso com a quantidade de ferramentas de front-end.
- Avaliar se uma tecnologia ainda vale a pena.

## Regras práticas
1. Para avaliar qualquer tecnologia, estude sua história: que problema resolvia, se ainda resolve melhor, se surgiram substitutos, quem a mantém. [A]
2. Entenda a cadeia básica: DNS traduz nome em IP; o navegador conecta via TCP numa porta (80 HTTP, 443 HTTPS, 22 SSH; 3000/5000/8080 em desenvolvimento por convenção). [A]
3. Servidor web (Apache, Nginx) serve arquivos; servidor de aplicação executa programas que geram HTML; todo servidor de aplicação é servidor web, não o contrário. [A]
4. Servir arquivos traduzindo a URL direto para o disco sem checagem é falha de segurança (travessia de diretórios). [A]
5. Separe conteúdo (HTML), estilo (CSS) e comportamento (JS); use templates para não repetir layout. [A]
6. Aprenda por projetos: pegue um projeto open source, identifique cada peça (framework JS, Sass, pipeline, Nginx) e estude os 20% de cada uma, ~1 mês por item, praticando. [A]
7. Git e Linux de verdade são as duas bases mais importantes para começar. [A]
8. Ter muitas perguntas é sinal de esforço; pergunta errada traz resposta errada. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Front-end é dos assuntos "mais desnecessariamente complicados" da carreira web | Camadas históricas | 2019 | Sim [C] |
| Sass é superior ao Less | — | 2019 | Sim; e CSS nativo ganhou variáveis e nesting [C] |
| CoffeeScript é demonizado injustamente: ajudou quando JS era ruim | Contexto | 2019 | Sim |
| Não é o melhor programador de front-end | Humildade declarada | 2019 | — |
| Flash, applets, ActiveX, Silverlight, ASP clássico, GWT, CoffeeScript morreram | — | 2019 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| HTML5, CSS3, JavaScript ES6+ | Base do front | Sempre | — | Navegador | Atuais |
| Sass, Less, BEM, SMACSS | CSS organizado | Sass/BEM quando ajudam | — | — | Sass ativo; Tailwind popular [C] |
| jQuery, CoffeeScript | Compatibilidade / JS melhor | Legado | Projetos novos | — | Legado |
| React, Vue, Angular, Ember | Frameworks de UI | Apps muito interativos | Sites simples | — | React/Vue/Angular ativos; Svelte também [C] |
| npm, Yarn, Webpack | Pacotes e build | — | — | Node | Vite/esbuild/Bun substituem Webpack em muitos casos [C] |
| TypeScript, Flow, Dart | JS tipado / alternativas | TypeScript | Flow (abandonado) [C] | — | TypeScript domina [C] |
| Apache, Nginx, IIS | Servidores web | — | — | — | Ativos |
| CGI, PHP, ASP, ColdFusion, Java app servers | Geração dinâmica de HTML | — | — | — | PHP e Java ativos; outros legado |
| Electron/apps híbridos | Desktop/mobile com JS | — | — | — | Ativos (Tauri como alternativa) [C] |

## Como o Akita decidiria (heurísticas)
- PM pergunta "React ou Vue ou Angular?": primeiro, qual problema o app tem (estado complexo no cliente?); se não tiver, HTML do servidor resolve. [D]
- Iniciante: história → base (HTML/CSS/JS) → uma ferramenta por vez via projeto real. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** método histórico e a explicação de base.
- **Concordo em parte:** a fala inclui imprecisões históricas (ver Correções); o espírito está certo.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| "AJAX inaugurado pela Mozilla" | O XMLHttpRequest nasceu na Microsoft (IE5, Outlook Web Access), como o próprio Akita diz em 2014 [C] |
| "Universal Resource Locator" | Uniform Resource Locator [C] |
| "MIME = Multipurpose Internet Email Extensions" | Multipurpose Internet Mail Extensions [C] |
| "HTML5 e CSS3 só em 2014" | HTML5 virou recomendação W3C em 2014; CSS3 é modular, sem data única [C] |
| "Hamptom Caitlin", "Syntathically" | Hampton Catlin, Syntactically [C] |
| "Webpacker" | Webpack (o próprio vídeo corrige) [A] |
| Safari "evolução do Konqueror" | O WebKit é um fork do KHTML (motor do Konqueror) [C] |

## Termos explicados para o PM
- **DNS:** "lista telefônica" da internet, troca nomes por números IP.
- **Porta:** número que identifica qual programa recebe a conexão numa máquina.
- **CGI:** jeito antigo de o servidor web rodar um programa para gerar a página.
- **AJAX:** a página busca dados no servidor sem recarregar.
- **Design responsivo:** layout que se adapta ao tamanho da tela.

## Ligações
- "Web Components é uma Revolução?" (2014), "Iniciante Experimentando o Rails 5.1.x" (2017), "[Akitando] #29" (mesmo lote).
