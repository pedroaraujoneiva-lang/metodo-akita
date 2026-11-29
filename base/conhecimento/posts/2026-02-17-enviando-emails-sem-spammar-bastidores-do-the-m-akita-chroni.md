# Enviando Emails sem Spammar | Bastidores do The M.Akita Chronicles

- **Fonte:** https://akitaonrails.com/2026/02/17/enviando-emails-sem-spammar-bastidores-do-the-m-akita-chronicles/
- **Data:** 17/02/2026 · **Tipo:** tutorial técnico (série M.Akita Chronicles, parte 1)
- **Situação em 2026:** Atual · padrões de entrega confiável e exigências do Gmail (List-Unsubscribe, DMARC) em vigor.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Para e-mail em massa, prefira "no máximo uma vez": um registro de entrega por destinatário, claim atômico, estados terminais que nunca voltam a pendente, estado `unknown` quando o provedor pode ter aceitado, reconciliação por webhooks, e DNS/headers corretos para não cair no spam.

## Quando a LLM deve consultar este cartão
- Implementar envio de newsletter, notificações ou qualquer e-mail em lote.
- Desenhar jobs que chamam serviços externos e podem morrer no meio.
- Configurar Amazon SES, DKIM/SPF/DMARC, descadastro em um clique.

## Regras práticas
1. Para e-mail, na dúvida, não reenvie (at-most-once): ninguém reclama de não receber uma edição, todos reclamam de receber duas. [A]
2. Não envie num laço sobre a lista; crie antes um registro por destinatário (`pending`) com índice único e um job por registro. [A]
3. Claim atômico: `UPDATE ... WHERE id = ? AND status IN (pending, failed)` e só envia se afetou 1 linha; contador de tentativas incrementado no banco. [A]
4. Separe "provedor rejeitou" (pode retentar) de "provedor aceitou e algo quebrou depois" (estado ambíguo → `unknown`, nunca retentar automaticamente). [A]
5. Estados terminais (`sent`, `unknown`, `bounced`) nunca voltam automaticamente; reenvio de `unknown` é decisão humana. [A]
6. Job periódico move entregas presas em `sending` há mais de 30 min para `unknown` e avisa a equipe. [A]
7. Retry só para erros transitórios (limite de taxa) com backoff polinomial; erros permanentes marcam falha; nunca `retry_on StandardError`. [A]
8. Marque cada envio com tags (IDs) para reconciliar eventos de entrega/bounce/complaint vindos por webhook (SNS). [A]
9. Use Configuration Sets para acompanhar reputação; o SES suspende acima de 5% de bounce ou 0,1% de complaints. [A]
10. Relatório de envio diferido (30 min) que se reagenda se >10% ainda pendente; `unknown` > 0 em destaque vermelho. [A]
11. Configure DKIM, SPF e DMARC; sem eles, spam. [A]
12. Coloque os headers `List-Unsubscribe` e `List-Unsubscribe-Post: List-Unsubscribe=One-Click` em todo e-mail e um endpoint que aceite POST sem CSRF (só nesse caso) e responda 200; sem isso o Gmail penaliza o domínio inteiro, inclusive e-mails transacionais. [A]
13. Saiba da suppression list do SES: ele aceita e não entrega para endereços com bounce/complaint; remova só endereços comprovadamente válidos. [A]
14. Cifre e-mails de assinantes no banco (Rails `encrypts :email, deterministic: true`) com chaves fora do banco. [A]
15. Para sair do sandbox do SES: domínio com DKIM, opt-in duplo, tratamento de bounce explicado, começar pequeno. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| SES em vez de SendGrid/Mailgun/Resend | Preço (US$ 0,10/mil), já usa AWS | 2026 | Sim, com mais trabalho |
| Construir em vez de alugar (Mailchimp etc.) dá zero lock-in | ~US$ 0,40/mês para 1000 assinantes | 2026 | Troca: trabalho inicial |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Amazon SES v2 + SNS | Envio e eventos | Volume barato | Quem quer painel pronto | AWS | Atual |
| Rails Active Job (`retry_on`, `polynomially_longer`) | Jobs | — | — | Rails 8 | Atual |
| Active Record Encryption | Cifrar colunas | Dados pessoais | — | Rails 7+ | Atual |
| `aws sesv2 list-suppressed-destinations` | Ver supressões | Diagnóstico | — | CLI | Atual |

## Receitas e comandos
```ruby
EmailDelivery.insert_all(rows, unique_by: [:newsletter_id, :subscriber_id])
updated = EmailDelivery.where(id: id, status: %w[pending failed])
  .update_all(status: "sending", sending_started_at: Time.current,
              send_attempts: Arel.sql("COALESCE(send_attempts, 0) + 1"))
claimed = (updated == 1)
skip_forgery_protection only: :destroy, if: :one_click_unsubscribe?   # RFC 8058
```

## Como o Akita decidiria (heurísticas)
- Se um job chama serviço externo e pode morrer depois da chamada, ele criaria um estado "desconhecido" e reconciliação, em vez de retentar às cegas. [D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** padrões corretos e transferíveis a pagamentos/notificações (com a ressalva de que pagamentos exigem idempotência com chave, não at-most-once).
- **Concordo em parte:** criptografia determinística permite busca, mas revela quando dois registros têm o mesmo valor; é troca aceitável para e-mail [C].

## Termos explicados para o PM
- **At-most-once / at-least-once:** no máximo uma vez (pode perder) / pelo menos uma vez (pode duplicar).
- **Bounce / complaint:** e-mail devolvido / marcado como spam.
- **DKIM, SPF, DMARC:** registros de DNS que provam que o e-mail é legítimo do seu domínio.
- **Idempotência:** rodar de novo não muda o resultado.

## Ligações
- Vibe Code: Do Zero à Produção em 6 Dias · https://akitaonrails.com/2026/02/16/vibe-code-do-zero-a-producao-em-6-dias-the-m-akita-chronicles/
- Jobs Assíncronos que sobrevivem ao Caos · https://akitaonrails.com/2026/02/19/jobs-asssincronos-que-sobrevivem-ao-caos-bastidores-do-the-m-akita-chronicles/
