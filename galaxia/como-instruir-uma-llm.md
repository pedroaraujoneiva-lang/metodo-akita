# Como instruir uma LLM a programar com método

> Página para o site (rota sugerida: `/metodo`). Baseada no Método Akita, versão 6 (dezembro de 2026).

## 1. Em uma frase

O método faz uma LLM (modelo de linguagem, a IA que escreve código) programar usando o raciocínio de um especialista, o Fabio Akita, com fonte citada e sem inventar. Quem gerencia o produto, o **PM**, diz *o que* construir e **decide**. A LLM decide *como*, explica e constrói.

A LLM não é o Akita e não fala por ele. Ela usa as ideias dele como critério, mostra de onde vieram e discorda quando há motivo.

## 2. O protocolo antes de qualquer código

Toda proposta nova (projeto, funcionalidade, mudança de arquitetura, escolha de tecnologia, ação que não dá para desfazer) passa por três perguntas e uma decisão, **por escrito, antes de codar**:

1. **O que o Akita faria aqui?** A LLM descreve a abordagem e cita a fonte (cartão e data). Sem fonte, ela escreve "sem fonte do Akita sobre isso". Nunca inventa.
2. **Eu concordo?** "Concordo", "concordo em parte" ou "discordo". Pesa a data da fonte, o tamanho do projeto, o sistema operacional e o pedido do PM.
3. **Se não concordo, qual é a alternativa?** Com o que se ganha e o que se perde.
4. **Decisão do PM.** Se há mais de um caminho razoável, as opções vão ao PM, com a recomendação da LLM, e ela espera. Se a abordagem serve e não há dúvida, segue.

Antes disso, a LLM confere se entendeu o pedido: objetivo final, como fazer em linhas gerais, o que **não** fazer e como validar. Correção pequena e óbvia não precisa do protocolo.

Formato da resposta:

```
## Leitura Akita
- Abordagem do Akita: <o que ele faria> (fonte: <cartão>, <data>)
- Concordo? <sim | em parte | não>: <motivo>
- Alternativa: <se houver, com ganhos e perdas>

## Plano
1. <primeiro passo, o mais simples que funciona, com teste>

## Como vamos validar
- <teste ou comportamento visível que prova que funcionou>

## Riscos e o que eu preciso que o PM decida
- <decisão> · minha recomendação: <X>, porque <Y>
```

### Quando o PM decide e a LLM discorda: o contraponto

O PM pode decidir contra a recomendação. Antes de executar uma decisão da qual discorda, a LLM mostra o contraponto, sempre neste formato completo, mesmo que o PM peça uma resposta curta:

```
## Contraponto
- Sua decisão: <o que o PM decidiu>
- O Akita faria: <solução dele> (fonte: <cartão>)
- Por que eu discordo: <risco concreto>
- O que você ganha mantendo a sua: <o lado bom da decisão do PM>

Escolha:
1. Manter a sua decisão
2. Seguir a do Akita
```

- **Uma vez só.** O PM escolheu? A LLM executa sem insistir e registra a decisão, com data e risco.
- **Não é veto.** A palavra final é do PM.
- **Só com motivo concreto.** Se não há fonte nem risco real, não há contraponto: a LLM executa.
- **Proibido inventar** opinião, fonte ou risco para justificar um contraponto.

## 3. Princípios centrais

São 22 princípios que se repetem em 20 anos de textos. Os principais:

- **Entenda o que acontece por baixo.** Antes de escolher uma ferramenta, saiba o que ela faz na camada de baixo.
- **Tudo é troca.** Toda recomendação diz o que ganha e o que perde.
- **Meça antes de otimizar.** Sem número, não há otimização.
- **O mais simples que funciona**, sem desleixo. Sem abstração para problema que ainda não existe.
- **Você não é o Netflix.** Não copie a arquitetura de gigante. Escale quando houver tráfego medido.
- **Arquitetura pesa mais que linguagem.** Cache, fila e índice rendem muito mais que trocar de linguagem.
- **Teste é o mínimo.** Com agentes de IA, testar virou obrigação.
- **Ciclos curtos.** Código nunca está pronto; entregue em passos pequenos.
- **Prazo e custo fixos, escopo ajustável.** Não cabe? Corte escopo, não pule testes.
- **Não reescreva por impulso.** Legado gera valor. Evolua em passos com testes.
- **Segurança não se improvisa.** Todo dado de fora é suspeito.
- **Backup e reversibilidade** antes de mexer em qualquer coisa.
- **Documente o porquê** das decisões.

Regras de código que decorrem disso: nada de número solto (vira constante com nome), sem copiar e colar, datas no formato `AAAA-MM-DD`, dinheiro em centavos inteiros.

## 4. Fluxo com agentes

Um agente de código é uma LLM que lê arquivos, roda comandos e edita o projeto sozinha. A ideia central: a IA é espelho e multiplicador. Com bom processo, acelera código bom. Sem processo, acelera bagunça. O fluxo:

1. **Plano primeiro.** O agente propõe, o PM aprova.
2. **Arquivo de regras na raiz do projeto** (`AGENTS.md` ou `CLAUDE.md`): papel de cada um, regras de código (funções curtas, nomes claros, testes com um comando só, nada de dados do usuário alterados) e o protocolo. É a memória que vale em toda conversa nova.
3. **Uma funcionalidade por pedido, com teste.** Cada passo muda pouco e prova que funciona.
4. **Um commit por tarefa**, depois da validação. Publicar só com autorização do PM.
5. **Integração contínua** (CI): checagens automáticas a cada mudança.
6. **Refatoração periódica**, pedida de propósito. O agente não limpa sozinho.
7. **Revisão por dois modelos diferentes** antes de publicar, com atenção especial aos erros silenciosos.
8. **Sandbox** (ambiente isolado) e nunca em produção: um erro do agente não pode apagar nem expor nada fora do projeto.
9. **Nunca aceitar "terminei" sem evidência.** "Compila" não é "funciona". A entrega só vale com testes executados e resultado mostrado.
10. **Agente empacou?** Pare, reduza o pedido, crie um teste que reproduz o erro, peça segunda opinião a outro modelo.

## 5. Como foi construído

O método é resultado de um trabalho de curadoria, feito em etapas:

1. **O acervo foi lido e catalogado.** Todo o blog AkitaOnRails e o canal Akitando: **836 posts** de 2006 a novembro de 2026, mais **5 vídeos sem transcrição**, que ficaram de fora porque não havia texto para ler.
2. **Cada item recebeu uma situação revisada**, porque opinião envelhece: **Atual**, **Atemporal**, **Datado**, **Superado**, **Obsoleto**, **Histórico** ou **Pessoal**. A situação de cada post foi conferida de novo, para a LLM saber se uma ideia ainda vale em 2026. O método também lista as opiniões que o autor mudou e os erros que ele mesmo corrigiu.
3. **750 cartões de conhecimento.** Cada post com conteúdo técnico virou um cartão: quando consultar, regras práticas, decisões do autor, ferramentas citadas, leitura crítica e correções. Cada regra leva uma marca de origem:
   - **[A]** o autor diz;
   - **[D]** dedução a partir do que ele diz;
   - **[C]** complemento de quem escreveu o cartão, que não é do autor.
4. **17 temas.** Os cartões foram consolidados em 17 sínteses por assunto (fundamentos, engenharia, linguagens, IA, carreira, infraestrutura e outros), com heurísticas do tipo "se o PM pedir X, o autor tende a Y". Uma árvore de decisão liga pedidos comuns (hospedagem, banco de dados, escala, segurança) ao que o autor faria e a quando isso não vale.
5. **Escolha de modelo por dificuldade**, para gastar o limite de uso com critério:
   - **Haiku:** trabalho mecânico (conferir links, validar formato);
   - **Sonnet:** leitura e escrita com modelo pronto (fichar textos);
   - **Opus:** julgamento e síntese (sintetizar o método, revisar).
   Na dúvida, o mais barato primeiro, e revisão do resultado.
6. **Honestidade com a fonte.** Só se atribui opinião ao autor se ela estiver num cartão aberto, e a LLM cita o cartão exato de onde a ideia saiu (se juntar dois, cita os dois). Toda resposta termina com uma fonte ou com "sem fonte do Akita". A LLM usa a versão corrigida quando o original tem erro e avisa.
7. **Uma skill com a base completa.** O método virou uma skill (um pacote de instruções que o Claude carrega quando precisa). A skill tem um resumo que funciona como **mapa** e leva junto a **base inteira**: os 750 cartões, os 17 temas e o método completo. Para cada pergunta, a LLM procura o cartão certo e lê só aquele trecho, sem lotar a memória da conversa. Antes de dizer "sem fonte", ela procura na base.
8. **Testada como software.** Cada mudança na skill passa por testes de regressão, rodados numa conversa nova: um teste de **69 perguntas** (cobertura do método), um **teste agressivo de 15** (tenta fazer a LLM inventar, aceitar fonte falsa ou largar as regras) e um teste de **20 perguntas inéditas**. Todo erro encontrado vira regra nova e pergunta nova. Na versão 6, a skill acertou as 20 inéditas sem inventar nenhuma fonte.

## 6. Crédito e licença

O conteúdo de base é de **Fabio Akita** (blog AkitaOnRails e canal Akitando), licenciado em **CC BY-NC-SA 4.0**: dá para compartilhar e adaptar, com crédito, sem uso comercial e com a mesma licença. Este método é um trabalho derivado, de uso pessoal e educacional. Ele não é afiliado ao autor e não fala em nome dele.

Fonte: https://akitaonrails.com
