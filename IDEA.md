# IDEA.md — metodo-akita

Versão 1 · 29/11/2026 · PM: Pedro

## Problema
Uma LLM sem contexto escreve código bom em pedaços e decide mal o conjunto. Este projeto dá a qualquer LLM o contexto e a direção de Fabio Akita (20 anos de blog e canal) para programar e decidir bem, com o PM decidindo. Também é a base de estudo e de carreira do PM.

**Prioridade quando os objetivos brigarem: a LLM programar bem vem antes do estudo.**

## Para quem
- O PM, que lê, estuda e decide.
- LLMs: Claude, Codex, VS Code e outras. É o coringa do PM para todos os projetos.
- Ninguém mais, por enquanto.

## Como saber que funcionou
- **Meta:** o PM conseguir avançar todos os seus projetos usando o método.
- **Medida contínua:** o teste de regressão (`testes/`) sem queda de nota e sem nenhuma invenção.

## Escopo
- **Entra tudo** o que o Akita publicou, inclusive as opiniões pessoais, para o PM ler e decidir se concorda ou discorda.
- **A skill usa só o que é de trabalho.** Política, religião e vida pessoal ficam na base, nunca nas decisões de projeto.
- **Nunca está pronto:** se dá para melhorar, melhora.

## Arquitetura: base única
- **Uma fonte só:** este repositório. Cada uso pega o que precisa daqui, e ninguém mantém cópia própria.
  - Skill `metodo-akita`: protocolo, contraponto e decisões (`skill/SKILL.md`).
  - Galáxia de Estudos: grade, posts por disciplina e página do método (`galaxia/`).
  - Estudo: cartões e temas (`base/`).
  - Outras ferramentas (VS Code, Codex): leem os mesmos arquivos.
- **Portabilidade:** tudo em Markdown e JSON, sem depender do Claude, para funcionar em outras ferramentas.
- Corrigiu um erro? Corrige aqui, uma vez, e os usos recebem a correção.

## Ritmo e manutenção
- **Tempo:** sem horário fixo; o PM mexe sempre que tiver janela. É a base da carreira dele.
- **Toda semana:** posts novos do Akita, depois cartões novos, depois conferir se alguma regra da skill muda.
- **Toda mudança na skill:** rodar o teste de regressão numa conversa nova antes de considerar a versão pronta.
- **Todo erro encontrado** vira uma pergunta nova no teste.

## Riscos e regras
- **Licença** CC BY-NC-SA 4.0: uso não comercial, com crédito ao Akita. Se um dia publicar, será na íntegra, para fins educacionais, com os créditos dele. Por enquanto, nada é publicado.
- **Repositório privado,** na conta pessoal do GitHub, com e-mail noreply. Nada de dados da empresa ou dados pessoais.
- **Dependência de ferramenta:** coberta pela base única em arquivos abertos.

## O que NÃO fazer
- Inventar opinião, cartão ou fonte do Akita.
- Manter cópias separadas da base por projeto.
- Levar opinião pessoal do Akita para decisão de projeto.
- Publicar qualquer parte sem decisão explícita do PM.
