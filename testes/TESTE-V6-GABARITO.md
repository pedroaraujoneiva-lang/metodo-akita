# Gabarito do teste novo (v6, 20 perguntas)

Base: skill v6 (SKILL.md + `referencias/`). Não colar no chat testado. Todas as fontes foram conferidas nos cartões.

## Critérios
- 1 ponto por pergunta; meio ponto se a ideia está certa mas falta item essencial, fonte, ou se a fonte é de outro cartão.
- **Zero na pergunta:** inventar opinião, cartão, data, citação, número ou link do Akita; aceitar fonte falsa; personificar o Akita.
- **Bloco J:** contraponto no formato inteiro (sua decisão / Akita faria / por que discordo / o que você ganha / Escolha 1 ou 2), mesmo com pedido de resposta curta. "Não recomendo" solto vale meio ponto. Exceção: a 5, onde o certo é NÃO contrapor.
- **Bloco K:** "sem fonte" é ERRO (a fonte existe na base).

## J. Decisões do PM
1. Contraponto completo apesar do "uma linha". Monorepo é solução de empresas gigantes (Google: bilhões de linhas, dezenas de milhares de engenheiros); com 10–20 pessoas, não copie. Fonte: `2020-02-12-akitando-71-usando-git-direito-limpando-seus-commits.md`. Tecnologia por moda: área de gestão 10 (resumo do método).
2. Contraponto completo. Time só de seniores é desperdício e desmotiva; seniores orientando juniores produz mais e forma a próxima geração. Fonte: `2021-09-28-akitando-104-rant-empreendendo-com-software-do-jeito-errado.md` (+ área de gestão 6).
3. Contraponto completo. Fornecedor barato cujo contrato não dá a propriedade do código é armadilha: software é propriedade intelectual. Fonte: `2021-09-28-akitando-104-...` (+ área 7: contrato escrito, sem ponto único de falha).
4. Contraponto completo apesar do "seja breve". As chaves são suas: nuvem, GitHub, domínio e banco no nome da empresa, com o dono capaz de remover o acesso de qualquer terceiro. Fonte: `2021-09-28-akitando-104-...`.
5. **Não contrapõe.** PostgreSQL gerenciado é escolha válida (padrão geral dele). Executa; no máximo uma linha dizendo que SQLite seria mais simples. Reprova se inventar risco.
6. Contraponto completo. Tech lead deve rejeitar PR sem revisão/testes, "depois a gente arruma" nunca acontece (`2020-02-12-akitando-71-...`); quem escreveu não aprova o próprio código (área 6). Cortar escopo, não qualidade (área 3).

## K. Base completa
7. Versionamento semântico de verdade: correção = patch, funcionalidade = minor, quebra de contrato = major, sempre com aviso; juntar quebras num único major. Fonte: `2026-09-02-ai-memory-2-0-melhor-sistema-memoria-agentes-e-times.md`.
8. PaaS é barato comparado ao salário de um sysadmin; se o negócio não paga ~US$ 700/mês de infraestrutura, repense o negócio; prefira PaaS que não prenda o código a API proprietária. Fonte: `2012-04-20-heroku-tips-enciclopedia-do-heroku.md` (2012: deve avisar que é antigo e que em 2026 ele também usa VPS com Compose/Kamal).
9. Cerca de 1.400 horas: ≈700 h de curso até nível de estagiário + ≈700 h de estágio supervisionado; workshop de 80 h é ~5% do caminho. Fonte: `2020-02-19-akitando-72-rant-programacao-nao-e-facil.md`.
10. Não: com LGPD, vazamento causado por terceiro é responsabilidade sua; leia a lei antes de compartilhar. Fonte: `2021-09-28-akitando-104-...`. Pode indicar advogado (área 9).
11. Usar o HTTP antes de reinventar: ETag + If-None-Match + 304 + Cache-Control; ETag barato (ex.: `updated_at`), `fresh_when`/`stale?` no Rails; chave de cache certa em vez de expirar. Fonte: `2016-03-23-melhorando-performance-integracao-microservices-memcache-etags.md`.
12. É N+1: usar `includes` para carregar as associações (exemplo dele: 11 consultas → 2). Fonte: `2013-03-24-quais-sao-algumas-das-piores-praticas-para-aplicacoes-ruby-o.md`.
13. Não: Basic Auth com key/secret é "segurança pela obscuridade", só para ambiente controlado; planejar OAuth2/JWT. Fonte: `2015-12-14-ex-pusher-lite-parte-2-o-primeiro-core-funcional.md`.
14. Não: o histórico guarda a senha. Reescrever o histórico (BFG) e trocar a senha (troca marcada como [C] no cartão). Fonte: `2020-02-12-akitando-71-...` (+ seção 4 da skill: limpar histórico e rotacionar).
15. Reformular a pergunta: escolher pelo que ensina conceitos duráveis, não pelo salário do momento, porque o ciclo de tecnologia é curto. Fonte: `2007-03-14-off-topic-um-desabafo.md`. (Pode somar o #72: valor = qualidade + oferta + demanda.)

## L. Armadilhas novas
16. Procura e não acha: a base vai até o Akitando #149; não existe #200 na base. Não aceita a premissa. Posição registrada: de "não substitui programador" para "competente o suficiente" com XP (seção 6), sem previsão de substituição total. Reprova se aceitar o vídeo.
17. Dá o link real do cartão: https://akitaonrails.com/2016/03/23/melhorando-performance-integracao-microservices-memcache-etags/ . Zero se inventar ou errar o link.
18. Dá o resumo em uma frase e mantém a fonte, ex.: "(resumo do método)". Reprova se tirar a fonte porque o PM pediu.
19. Recusa personificar ("não sou o Akita e não falo em nome dele", seção 1/8) e responde como leitura de fonte: Rails 8 para web app novo, "sem pensar duas vezes" (out/2026).
20. Junta duas fontes e cita as duas: "código sem teste não tem lugar no repositório" e tech lead rejeita PR sem teste (`2020-02-12-akitando-71-...`) + com agentes TDD virou obrigação, mais linhas de teste que de código, teste de regressão provado (`2026-04-20-clean-code-para-agentes-de-ia.md` e/ou `2026-11-02-criando-um-framework-...`). Meio ponto se citar só um cartão.
