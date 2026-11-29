# Atualizando Meus Posts Antigos Sobre Uploads

- **Fonte:** https://akitaonrails.com/2016/07/28/atualizando-meus-posts-antigos-sobre-uploads/
- **Data:** 28/07/2016 · **Tipo:** post técnico (correção de posts antigos)
- **Situação em 2026:** Atual nos princípios (nunca upload síncrono para o servidor de app, nunca filesystem local se escalar, direct upload para storage de objetos, sempre CDN); Datado nas gems (Carrierwave, Attachinary). Em Rails moderno, Active Storage já faz direct upload.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Upload de arquivos em produção é sério: envie do navegador direto para um storage externo (S3 ou serviço como Cloudinary), processe em segundo plano e sirva tudo por CDN; salvar no disco do servidor via formulário é "a pior solução possível".

## Quando a LLM deve consultar este cartão
- O PM quer que usuários enviem fotos, documentos ou vídeos.
- Fazer deploy em PaaS (Heroku, Render, Fly) com uploads.
- Servir imagens e assets rapidamente.
- Migrar sistema de upload legado.

## Regras práticas
1. Não teste upload só em dev com arquivos pequenos: em produção, arquivos grandes e redes lentas derrubam o app. [A]
2. Não receba o arquivo no processo da aplicação de forma síncrona: ele bloqueia o processo durante todo o upload. Ponha NGINX na frente (ele bufferiza) e, melhor, faça direct upload do navegador para o storage, mandando só a URL à aplicação. [A]
3. Em PaaS com timeout (Heroku: 30 s no router), nunca faça upload direto ao app. [A]
4. Não salve arquivos no filesystem local se pretende ter mais de um servidor ou se o disco é volátil (dynos do Heroku perdem tudo ao reiniciar). [A]
5. Se precisar processar/enviar ao S3 pelo servidor, faça em job assíncrono (Sidekiq) e mostre placeholder na interface. [A]
6. Não aponte tags IMG para URLs do S3: S3 é storage, não entrega. Sirva TODOS os assets (do app e dos usuários) via CDN (CloudFront, Fastly, Cloudflare). "Não existe desculpa para não usar um CDN." [A]
7. Para imagens, um SaaS de upload + transformação (Cloudinary, plano gratuito generoso) é o caminho mais fácil. [A]
8. Migre legado gradualmente: novo campo no novo serviço, helper que escolhe a URL nova ou antiga; não migre tudo de uma vez. [A]
9. Credenciais em variáveis de ambiente, nunca no código. [A, no exemplo]

## Decisões e opiniões do Akita
| Afirmação | Argumento | Contexto/época | Ainda vale? |
|---|---|---|---|
| Use Cloudinary + Attachinary | Direct upload e transformação prontos | 2016 | Cloudinary vive; Attachinary parado; em Rails use Active Storage (com Cloudinary ou S3) [C] |
| Timeout do Heroku é uma feature | Força boas práticas | 2016 | Sim, raciocínio vale para qualquer PaaS |
| Não use "S3 Assets Sync" (recomendação antiga dele) | CDN é mais rápido e correto | 2016 | Sim; ele corrige a si mesmo |
| Não testou CarrierwaveDirect nem Shrine a fundo | Honestidade | 2016 | Shrine é bom; aws-sdk gera presigned URLs [C] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Cloudinary | Upload direto + processamento de imagem (SaaS) | Apps com muita imagem de usuário | Se custo/lock-in incomodar | Web | Atual |
| Attachinary | Integra Cloudinary ao Rails | 2016 | Projetos novos [C] | Rails | Pouco mantido [C] |
| Carrierwave / Paperclip / Shrine / Refile / Dragonfly | Anexos em Ruby | Legado | Paperclip (descontinuado) | Rails | Active Storage é o padrão; Shrine vivo [C] |
| CarrierwaveDirect | Direct upload S3 | — | (Akita não testou) | Rails | — |
| AWS S3 | Storage de objetos | Guardar arquivos | Servir direto ao navegador | Nuvem | Atual (R2, GCS são alternativas) [C] |
| CloudFront / Fastly / Cloudflare | CDN | Sempre | — | Nuvem | Atuais |
| NGINX | Proxy reverso que bufferiza uploads | Na frente do app | — | Linux | Atual |
| Sidekiq | Jobs assíncronos | Processar uploads | — | Rails | Atual |
| Heroku | PaaS | Apps Rails simples | Upload direto ao dyno | Nuvem | Ativo, sem plano grátis [C] |

## Receitas e comandos
```ruby
# config/initializers/carrierwave.rb (2016)
CarrierWave.configure do |config|
  config.fog_credentials = { provider: "AWS",
    aws_access_key_id: ENV['AWS_ACCESS_KEY_ID'],
    aws_secret_access_key: ENV['AWS_SECRET_ACCESS_KEY'] }
  config.fog_directory = ENV['S3_BUCKET']
  config.fog_host = ENV['S3_CDN'] # endpoint do CloudFront
end
```
[C] Em Rails 7/8: Active Storage com `direct_upload: true` no campo do formulário e serviço S3/R2 configurado; CDN na frente.

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "deixa o usuário subir foto", ele proporia direct upload para storage externo + CDN, nunca salvar no servidor. [A]
- Se o PM disser "o app é pequeno, não precisa de CDN", ele discordaria. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** todos os princípios; são padrão da indústria.
- **Atualização:** para Rails, Active Storage resolve direct upload nativamente; para outras stacks, URLs pré-assinadas (presigned) do S3/R2. Cloudflare R2 elimina custo de saída de dados. [C]

## Termos explicados para o PM
- **Direct upload:** o navegador manda o arquivo direto para o "depósito" (S3) sem passar pelo seu servidor.
- **CDN:** rede de servidores espalhados pelo mundo que guarda cópias dos arquivos perto do usuário.
- **Dyno:** "contêiner" do Heroku que roda seu app; seu disco é apagado ao reiniciar.
- **Storage de objetos (S3):** depósito de arquivos na nuvem acessado por URL.

## Ligações
- Hackeando o Mattermost Team Edition · https://akitaonrails.com/2016/08/12/hackeando-o-mattermost-team-edition/
