# [Small Bites] Direct Upload para S3: a Solução Definitiva!

- **Fonte:** https://akitaonrails.com/2014/12/18/small-bites-direct-upload-para-s3-a-solucao-definitiva/
- **Data:** 18/12/2014 (o próprio Akita avisou em 2016 que as recomendações mudaram) · **Tipo:** tutorial
- **Situação em 2026:** Datado · a gem Refile foi abandonada e o Rails 5.2+ trouxe Active Storage com direct upload nativo; os princípios (upload direto do navegador para storage, nunca guardar arquivo no disco do servidor nem em BLOB no banco, CDN na frente) continuam valendo.
- **Marcação:** [A] o Akita diz · [D] deduzido · [C] complemento seu

## Em uma frase
Upload pelo servidor trava o app com arquivos grandes e conexões lentas; o certo é o navegador enviar direto para o storage (S3) com URL pré-assinada, o app guardar só a chave do arquivo e servir as imagens por CDN.

## Quando a LLM deve consultar este cartão
- Funcionalidade de upload de fotos/documentos.
- App com vários servidores ou em PaaS com timeout.

## Regras práticas
1. Não faça upload passando pelo servidor de aplicação em arquivos grandes: conexões lentas seguram processos e PaaS tem timeout (Heroku: 30 s). [A]
2. Nunca guarde arquivos no disco do servidor (quebra com mais de um servidor) nem em BLOB no banco ("NUNCA FAÇA ISSO"). [A]
3. Use direct upload: navegador → S3 com URL pré-assinada; o app recebe só o identificador. [A]
4. Envie primeiro para área temporária (cache) e mova para a definitiva só ao salvar o formulário; limpe a área temporária com regra de expiração do bucket. [A]
5. Configure CORS no bucket para o navegador poder enviar. [A]
6. Desabilite o botão de envio enquanto o upload não termina (ou mostre progresso). [A]
7. Sirva arquivos por CDN (CloudFront) na frente do storage. [A]
8. Credenciais do S3 em variáveis de ambiente; libere os parâmetros novos no controller (strong parameters). [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Esqueça Paperclip, CarrierWave ou Dragonfly. Use Refile!" | Direct upload simples | 2014 | Não: Refile abandonado; ele mesmo atualizou em 2016; hoje Active Storage ou Shrine [C] |
| Servir assets/uploads pelo app, ou o app subir para o storage, "está errado" | Carga no servidor | 2014 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | SO / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Refile | Upload | — | Sempre | Rails | Abandonado [C] |
| Active Storage | Upload nativo | Padrão Rails 5.2+ | — | Rails | Atual [C] |
| Shrine | Upload flexível | Necessidades avançadas | — | Ruby | Ativo [C] |
| Amazon S3 / CloudFront | Storage / CDN | Sempre em produção | — | Nuvem | Atual (ou R2, Spaces, MinIO) [C] |
| mini_magick | Redimensionar imagens | — | — | — | Hoje libvips/image_processing [C] |

## Receitas e comandos
```erb
<%= form.file_field :avatar, direct_upload: true %>   <%# Active Storage [C] %>
```

## Como o Akita decidiria (heurísticas)
- PM pede "usuário envia foto/vídeo": storage em nuvem + direct upload desde o primeiro dia. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** arquitetura de upload.
- **Concordo em parte:** a ferramenta recomendada morreu em 2 anos: cuidado com "solução definitiva".
- **Discordo / alternativa:** —

## Correções
| No original | Correto |
|---|---|
| `config/initializer/refile.rb`, `config/model/user.rb` | `config/initializers/`, `app/models/user.rb` [C] |
| CORS com `AllowedOrigin *` | Restrinja à origem do seu domínio [C] |

## Termos explicados para o PM
- **Direct upload:** o arquivo vai do navegador direto para o armazenamento, sem passar pelo servidor do app.
- **URL pré-assinada:** link temporário que autoriza um único envio.
- **CORS:** regra que diz quais sites podem fazer requisições ao seu storage.
- **BLOB:** campo do banco que guarda dados binários.

## Ligações
- "[Heroku Tips] Enciclopédia do Heroku" (2012), "A Solução de Upload Nativa do Rails 5.2: ActiveStorage" (2017), mesmo lote.
