# Asset Pipeline para Iniciantes - Parte 2

- **Fonte:** https://akitaonrails.com/2012/07/01/asset-pipeline-para-iniciantes-parte-2/
- **Data:** 01/07/2012 · **Tipo:** tutorial
- **Situação em 2026:** Datado · sprites com Compass e `.js.erb` para caminhos de imagem ficaram para trás; continuam valendo: `public/` é servido direto, desenvolvimento sem pré-compilar, nada de URL de asset escrita à mão, cache longo e gzip no Nginx.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Em desenvolvimento deixe a pasta de assets compilados vazia (para ver mudanças na hora), declare arquivos extras para pré-compilar, use `image-url` no Sass em vez de URLs fixas, junte ícones em sprites e configure o Nginx com cache de um ano e gzip.

## Quando a LLM deve consultar este cartão
- "Mudei o CSS e não aparece" em projeto Rails com Sprockets.
- Configurar Nginx para servir assets com cache e compressão.

## Regras práticas
1. Tudo em `public/` é servido direto, sem passar pelo Rails; se houver assets pré-compilados lá em desenvolvimento, você verá versões velhas. Apague-os. [A]
2. Arquivos fora do manifesto `application` precisam ser declarados para pré-compilação. [A] Para apps pequenos, tudo em `application` é mais simples; separe só seções muito pesadas. [A]
3. Se está escrevendo URL de asset como string, está errado: use `image-url`/`asset-path` no Sass e helpers no ERB. [A]
4. Muitas imagens pequenas na mesma página: combine em sprite. [A] (hoje: SVG inline ou ícones em fonte/SVG sprite; HTTP/2 reduz o ganho [C])
5. No Nginx, assets com impressão digital: `expires 1y` + `Cache-Control public`; ative gzip para texto. [A] (hoje também Brotli [C])

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| O Asset Pipeline não é bicho de sete cabeças; reclamação costuma ser problema do usuário | Bugs iniciais foram corrigidos | 2012 | Histórico |
| Nunca altere arquivos direto no servidor de produção | — | 2012 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Nginx | Servir estáticos com cache/gzip | Servidor próprio | Em PaaS/CDN que já fazem isso [C] | Linux | Ativo |
| Compass sprites, Bourbon | Mixins/sprites Sass | — | Projetos novos | — | Obsoletos [C] |
| Rack::Static | Servir `public/` | — | — | Rails | Atual (ActionDispatch::Static) [C] |

## Receitas e comandos
```nginx
location ~ ^/assets/ {
  expires 1y;
  add_header Cache-Control public;
  gzip_static on;   # [C]
}
```

## Como o Akita decidiria (heurísticas)
- "Página lenta por muitas imagens pequenas": reduzir requisições e cachear, depois medir. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** cache, helpers, não editar produção.
- **Concordo em parte:** sprites e `.js.erb` para caminhos são técnicas superadas.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| `app/uploads`, `public/uploads` e `location ~ ^/uploads/` | `app/assets`, `public/assets`, `^/assets/` (substituição indevida no arquivo do blog) [C] |
| `var tag_audio = "<%= image_tag("rails.mp3") %>"` (e vídeo) | `audio_tag` / `video_tag` [C] |
| "adicionar duas novas imagens" (lista três) | três imagens [C] |

## Termos explicados para o PM
- **Sprite:** várias imagens pequenas juntas num único arquivo, recortadas via CSS.
- **gzip:** compressão que o navegador descompacta sozinho.
- **Cache-Control:** cabeçalho que diz ao navegador por quanto tempo guardar o arquivo.

## Ligações
- "Asset Pipeline para Iniciantes" (Parte 1), "[Small-Bites] Em defesa do Asset Pipeline" (2014), mesmo lote.
