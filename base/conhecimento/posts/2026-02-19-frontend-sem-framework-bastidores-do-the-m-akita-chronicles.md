# Frontend Sem Framework | Bastidores do The M.Akita Chronicles

- **Fonte:** https://akitaonrails.com/2026/02/19/frontend-sem-framework-bastidores-do-the-m-akita-chronicles/
- **Data:** 19/02/2026 · **Tipo:** tutorial técnico (série, parte 4)
- **Situação em 2026:** Atual · Tailwind v4, Hugo, e-mail HTML com tabelas e CSS inline, paleta HSL e WCAG são práticas vigentes.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Frontend moderno sem framework JS: Tailwind v4 no Rails, Hugo/Hextra no blog com shortcodes e partials, e-mail em tabelas com CSS inline e tema escolhido pelo assinante, paleta derivada de HSL com contraste WCAG; o conteúdo (Markdown + YAML) é a fonte única, renderizada por pipelines diferentes.

## Quando a LLM deve consultar este cartão
- Decidir se o projeto precisa de React/Vue ou não.
- Fazer templates de e-mail que funcionem no Outlook e não caiam no spam.
- Criar paleta de cores consistente com modo escuro e acessível.
- Publicar o mesmo conteúdo em web, e-mail, RSS e podcast.

## Regras práticas
1. Não presuma que frontend precisa de framework JS; para sites de conteúdo, HTML + CSS + templates bastam. [A]
2. Use Tailwind para ter um sistema de design com restrições (escala de espaçamentos) em vez de CSS artesanal imprevisível; no v4 a configuração é em CSS (`@theme`). [A]
3. Respeite o modo escuro do sistema (`dark:` / `prefers-color-scheme`) e defina 4-5 pares fixos de cores (fundo, texto primário, secundário, borda) para cobrir 90% dos componentes. [A]
4. Conteúdo como fonte única (Markdown + front matter); cada saída tem seu pipeline (Hugo para web, Rails para e-mail). [A]
5. Elimine duplicação em templates com partials parametrizados. [A]
6. E-mail HTML: layout com `<table>`, CSS inline em todo elemento, `padding` na célula em vez de `margin` na imagem, pilha de fontes de sistema, URLs absolutas, tema escolhido pelo assinante (clientes de e-mail não suportam bem modo escuro). [A]
7. HTML de e-mail bem formado também evita spam: tags fechadas, proporção texto/imagem (~60/40), `alt` em todas as imagens, nada escondido com CSS, HTML leve (<100 KB), texto do link igual ao domínio do `href`. Teste em Litmus/Email on Acid. [A]
8. Paleta com HSL: distribua os matizes igualmente no círculo; fixe saturação e luminosidade por camada (fundo ~95% claro / ~11% escuro; texto ~20% / ~82%; bordas ~50%); o modo escuro é inverter a luminosidade. [A]
9. Verifique contraste WCAG: AA 4,5:1, AAA 7:1 para texto normal. [A]
10. RSS de podcast exige XML válido, metadados completos (duração, tamanho, GUID), capa ≥1400×1400 e tags iTunes. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "A melhor abstração de frontend é nenhuma" | HTML/CSS/Markdown duram 10 anos | 2026 | Para sites de conteúdo, sim; apps muito interativos podem precisar de framework [C] |
| CSS sempre foi sua "kryptonita" | Imprevisível | — | Opinião |
| Framework da moda "vai morrer em 18 meses" | — | 2026 | Exagero retórico |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Tailwind CSS v4 (`tailwindcss-rails`) | Estilos utilitários | Web | E-mail (precisa CSS inline) | Rails | Atual |
| Hugo + Hextra | Blog estático rápido | Sites de conteúdo | — | Go | Atual |
| ERB com tema em hash Ruby | E-mail | — | — | Rails | Atual |
| Litmus, Email on Acid | Testar e-mail | Antes de enviar | — | Web | Atual |

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um site de conteúdo, ele não usaria React; usaria gerador estático ou Rails com Tailwind. [D]
- Se precisar de cores para várias seções, ele definiria regras HSL em vez de escolher no olho. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** e-mail HTML, HSL, WCAG, conteúdo como fonte única.
- **Concordo em parte:** "sem framework" é ótimo aqui; aplicações com muita interação (editores, dashboards em tempo real) ganham com componentes, como o próprio FrankMD (Stimulus + CodeMirror) mostra.

## Termos explicados para o PM
- **HSL:** forma de descrever cor por matiz, saturação e luminosidade.
- **WCAG:** guia internacional de acessibilidade; define contraste mínimo.
- **Shortcode/partial:** pedaço reutilizável de template.
- **CSS inline:** estilo escrito dentro de cada elemento HTML.

## Ligações
- Enviando Emails sem Spammar · https://akitaonrails.com/2026/02/17/enviando-emails-sem-spammar-bastidores-do-the-m-akita-chronicles/
- Vibe Code: Do Zero à Produção em 6 Dias · https://akitaonrails.com/2026/02/16/vibe-code-do-zero-a-producao-em-6-dias-the-m-akita-chronicles/
