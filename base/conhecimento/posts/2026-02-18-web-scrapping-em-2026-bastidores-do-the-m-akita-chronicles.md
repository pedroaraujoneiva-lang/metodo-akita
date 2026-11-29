# Web Scrapping em 2026 | Bastidores do The M.Akita Chronicles

- **Fonte:** https://akitaonrails.com/2026/02/18/web-scrapping-em-2026-bastidores-do-the-m-akita-chronicles/
- **Data:** 18/02/2026 · **Tipo:** tutorial técnico (série, parte 2)
- **Situação em 2026:** Atual · panorama de scraping e anti-bot em 2026; detalhes de sites específicos mudam.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Prefira sempre a fonte mais simples que funciona (API > RSS > HTML do servidor > navegador headless > site com anti-bot); use Chromium headless com patches "stealth" só onde não há alternativa, nunca dependa de nomes de classe CSS, e às vezes o dado já está noutro lugar (Google News RSS em vez do site protegido).

## Quando a LLM deve consultar este cartão
- O PM quer coletar dados/notícias de sites automaticamente.
- Decidir entre HTTP simples e navegador headless.
- Fazer um extrator resistente a mudanças de layout.

## Regras práticas
1. Hierarquia de fontes: API oficial e RSS (rápidos, estáveis) antes de HTML; navegador headless só para SPAs e sites protegidos. [A]
2. Antes de brigar com anti-bot, procure o mesmo dado em outro formato (agregador RSS, API pública). [A]
3. Para SPA, use navegador controlado via CDP (em Ruby, Ferrum), espere a rede ficar ociosa e leia o DOM final. [A]
4. Patches "stealth" (esconder `navigator.webdriver`, simular plugins, WebGL, injetar antes da página com `Page.addScriptToEvaluateOnNewDocument`, `--disable-blink-features=AutomationControlled`) passam em muitos sites, mas não em DataDome/Cloudflare que detectam o próprio CDP. [A]
5. Não use seletores com nomes de classe ou hierarquia DOM fixos: sites com CSS-in-JS mudam classes a cada deploy. Identifique elementos por propriedades estruturais (URL longa, agrupamento de links iguais, título descritivo). [A]
6. Falhe com elegância: fallback para metadados OpenGraph, título derivado da URL; retorne vazio e registre log em vez de derrubar o job. [A]
7. Sempre feche o navegador em `ensure`; processos Chromium zumbis já consumiram 3 GB no servidor dele. Use timeouts. [A]
8. Conte o custo: +300 MB na imagem Docker, 200-400 MB de RAM por instância, 3-8 s por página. [A]
9. Nunca dependa de um único método de acesso; aceite que alguns sites são inacessíveis. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Browser-first para links arbitrários de leitores, com fallback HTTP | Maioria é SPA | 2026 | Sim |
| A web aberta está virando jardim murado; vai piorar | Anti-bot e abandono de RSS | 2026 | Opinião provável |
| Alternativas (nodriver, curl-impersonate, APIs de scraping, fork do Ferrum) têm custos | — | 2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Net::HTTP/HTTParty + Nokogiri/REXML | HTTP e parsing | APIs, RSS, HTML estático | SPAs | Ruby | Atual |
| Ferrum (CDP) + Chromium | Navegador headless | SPAs | Sites com DataDome | Docker | Atual |
| nodriver, curl-impersonate, ScraperAPI/ZenRows | Contornar detecção | Casos específicos | — | — | Atual |
| Google News RSS | Manchetes de sites protegidos | Newsletter | Texto completo | — | Atual |

## Receitas e comandos
```ruby
browser = Ferrum::Browser.new(headless: "new", timeout: 30)
begin
  browser.go_to(url); browser.network.wait_for_idle; html = browser.body
ensure
  browser&.quit
end
```

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "pega as notícias do site X todo dia", ele procuraria primeiro RSS/API; só então navegador headless. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** hierarquia de fontes, seletores estruturais, `ensure`.
- **Ressalva [C]:** respeite termos de uso, `robots.txt` e direitos autorais; contornar anti-bot pode violar contratos. O post não trata do aspecto legal.

## Termos explicados para o PM
- **Scraping:** extrair dados de páginas web automaticamente.
- **SPA:** site montado no navegador por JavaScript; o HTML inicial vem vazio.
- **Headless:** navegador sem janela, controlado por programa.
- **CDP:** protocolo que permite controlar o Chrome por código.

## Ligações
- Vibe Code: Do Zero à Produção em 6 Dias · https://akitaonrails.com/2026/02/16/vibe-code-do-zero-a-producao-em-6-dias-the-m-akita-chronicles/
- [Akitando #84] (projeto de feeds RSS com Bayes) · https://akitaonrails.com/2020/09/30/akitando-84-entendendo-o-dilema-social-e-como-voce-e-manipulado/
