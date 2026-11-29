# Cuidado! Pseudo-Techcrunch tentou me pegar em golpe! E Calendly é uma MERDA
- **Fonte:** https://akitaonrails.com/2026/09/22/pseudo-techcrunch-tentou-me-pegar-em-golpe-calendly-e-uma-merda/ · **Data:** 22/09/2026 · **Situação em 2026:** Atual · golpe de phishing por OAuth ativo em 2026; o checklist é atemporal.
- **O que é:** relato de um golpe por DM no X: falsa jornalista da TechCrunch manda link de Calendly cujo "redirecionar após agendamento" leva a uma tela OAuth genuína do X autorizando o app malicioso "Events Portal" (callback em domínio registrado 6 dias antes), com permissões de sequestro total da conta; mesmo golpe que pegou José Valim em março/2026.
- **Ideia útil para a LLM:**
  - Contato frio pedindo reunião é golpe até prova em contrário; agendador de verdade nunca pede login de rede social. [A]
  - App de terceiro pedindo permissões sensíveis e avisado como "não afiliado" é bandeira vermelha; se autorizou, revogue em Configurações → Segurança e acesso à conta → Apps e sessões. [A]
  - O golpe não falsifica telas: encadeia recursos legítimos (redirecionamento livre do Calendly + OAuth real do X). Ao construir produto, não ofereça redirecionamento aberto para qualquer URL sem checagem de destino (open redirect). [A fato · D regra para o projeto]
  - Verifique por conta própria: idade e registro do domínio (WHOIS), cabeçalhos e cookies, pesquisas de segurança publicadas. [A]
  - Nunca publique nada que pareça token, mesmo um "request token" OAuth 1.0a não usado (expira e não é credencial, mas por regra geral). [A]
