# A Solução de Upload Nativa do Rails 5.2: ActiveStorage

- **Fonte:** https://akitaonrails.com/2017/07/07/a-solucao-de-upload-nativa-do-rails-5-2-activestorage/
- **Data:** 07/07/2017 · **Tipo:** análise técnica
- **Situação em 2026:** Atual na estrutura do problema (upload, transformação, entrega) e nas recomendações de arquitetura; o Active Storage hoje já tem direct upload e variantes de imagem (previstos/ausentes no post).
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Upload de arquivos tem três etapas (receber, transformar, entregar); sem proxy reverso ou em PaaS com timeout, o upload deve ir direto do navegador para a nuvem, a transformação deve ser assíncrona ou sob demanda com cache, e a entrega deve ser por storage/CDN ou `X-Sendfile`; para começar, um serviço completo (Cloudinary) reduz partes móveis, ao custo de dependência do fornecedor.

## Quando a LLM deve consultar este cartão
- **Implementar upload de arquivos/imagens** em Rails.
- Escolher entre Active Storage, Shrine, Cloudinary.
- Redimensionar imagens para vários tamanhos.

## Regras práticas
1. Nunca exponha o processo Ruby direto à internet: use proxy reverso (Nginx, HAProxy) que recebe o upload inteiro antes de repassar. [A]
2. Em PaaS com timeout de 30 s, uploads grandes precisam de direct upload para a nuvem. [A]
3. Transformar imagens é trabalho de CPU: não faça na action; use job em background (Active Job + Sidekiq) ou transformação sob demanda com cache. [A]
4. Gere tamanhos adequados para cada dispositivo (miniatura, mobile, alta resolução). [A]
5. Para servir arquivos locais, use `X-Sendfile`/`X-Accel-Redirect` para o proxy entregar sem ocupar o Ruby; em nuvem, link direto. [A]
6. Arquivos de acesso restrito podem exigir streaming pelo app ou URLs assinadas. [A, URLs assinadas C]
7. Sempre CDN na frente. [A]
8. Negócio começando: serviço completo (Cloudinary) com menos partes móveis; fotos sim, vídeos/binários enormes pedem solução própria (Shrine ou similar). Isso troca facilidade por vendor lock-in. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Active Storage substituiria Paperclip e CarrierWave | Solução nativa | 2017 | Sim, se confirmou [C] |
| Timeout de 30 s do Heroku é bom (requisição não deveria durar isso) | Exceto uploads | 2017 | Sim |
| Twitter é péssimo para discussões técnicas profundas | Por isso o post | 2017 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Active Storage | Upload nativo do Rails | Padrão | Necessidades muito avançadas | Rails 5.2+ | Atual, com direct upload e variants [C] |
| Shrine, Refile, CarrierWave(+Direct), Paperclip, Dragonfly | Upload | Shrine para casos avançados | Paperclip/Refile (mortos) [C] | Ruby | — |
| Cloudinary + Attachinary | Upload e transformação como serviço | Começar rápido com imagens | Lock-in, custo em escala | SaaS | Cloudinary ativo [C] |
| RMagick/MiniMagick | Transformar imagens | — | — | — | Hoje image_processing + libvips [C] |
| Nginx/HAProxy | Proxy reverso | Servidor próprio | — | Linux | Ativos |
| Active Job + Sidekiq | Jobs | Transformações | — | — | Ativos |

## Receitas e comandos
```ruby
class User < ApplicationRecord
  has_one_attached :avatar do |a|
    a.variant :thumb, resize_to_limit: [100, 100]     # Rails 7+ [C]
  end
end
```

## Como o Akita decidiria (heurísticas)
- MVP com fotos de usuário: serviço pronto ou Active Storage com direct upload + CDN. [A/C]
- Vídeos/arquivos enormes: solução sob medida, estudando requisitos. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a decomposição em três etapas e as regras.
- **Concordo em parte:** com Active Storage maduro, a recomendação de começar pelo Cloudinary perdeu força para a maioria.
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| Datas "07/11/2017" e "07/20/2017" das atualizações | Formato americano: 11 e 20 de julho de 2017 [C] |

## Termos explicados para o PM
- **Proxy reverso:** servidor na frente que recebe a requisição e repassa ao app.
- **Variante:** versão redimensionada de uma imagem.
- **Vendor lock-in:** ficar preso a um fornecedor por depender de recursos só dele.
- **X-Sendfile:** cabeçalho que pede ao servidor web para enviar o arquivo diretamente.

## Ligações
- "[Small Bites] Direct Upload para S3" (2014), "Sua aplicação Rails está pronta para Produção?" (2016), mesmo lote.
