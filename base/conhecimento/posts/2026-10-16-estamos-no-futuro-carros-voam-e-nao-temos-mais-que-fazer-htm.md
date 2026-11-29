# Estamos no Futuro: Carros voam e não temos mais que fazer HTML/CSS

- **Fonte:** https://akitaonrails.com/2026/10/16/estamos-no-futuro-carros-voam-e-nao-temos-mais-que-fazer-html-css/
- **Data:** 16/10/2026 · **Tipo:** ensaio + relato de fluxo de trabalho com agentes
- **Situação em 2026:** Atual · descreve o fluxo de design + agentes que ele usa em out/2026 e a tese sobre front-end e carreira.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Converter uma decisão de design já tomada em HTML/CSS/código de app virou trabalho de agente: ele redesenhou seis sites em ~1 dia com Google Stitch (direção visual) + Claude Code e Codex (implementação, teste, deploy) e revisão por personas simuladas; o valor humano ficou em direção, julgamento e verificação.

## Quando a LLM deve consultar este cartão
- O PM pede um site, landing page ou redesign e quer que não pareça "genérico de IA".
- Revisar um site/produto antes de ter usuários reais (proofreading, usabilidade, clareza da proposta).
- Escolher stack de app mobile/desktop para ser feito com agente (Flutter, Tauri, etc.).
- Conversas sobre carreira, júnior, "a IA vai acabar com o front-end?".

## Regras práticas
1. Quando o design sair com cara de "tema padrão do Claude" (fundo escuro, gradiente roxo/azul, cartões arredondados, brilho), não peça só "faça diferente" ao mesmo modelo: ele troca a cor e mantém a gramática visual. Use uma ferramenta de direção visual (ele usou Google Stitch) e leve o resultado ao repositório com o agente de código. [A]
2. Ao pedir direção visual, dê uma metáfora concreta, o público e o que o produto precisa comunicar (ex.: "arquivo de memória", "prisão cinematográfica", "feira mundial dos anos 50"). O Stitch responde muito melhor assim. [A]
3. Não se apaixone pela primeira versão: código ficou barato. Faça várias rodadas, descarte, preserve partes, misture e recomece. [A]
4. O protótipo é a parte fácil. O trabalho só acaba quando o visual chega a páginas internas, artigo, e-mail, páginas legais, estados de erro, celular, temas claro/escuro e idiomas. Mande o agente verificar tudo (no ai-memory: 102 páginas, 6 idiomas, 2 temas, desktop e celular). [A]
5. Para revisar um site antes de ter usuários, rode 2–3 sessões de agente **independentes**, cada uma com uma persona e uma tarefa concreta, sem ler código nem relatório das outras. Depois uma sessão separada consolida, descarta gosto pessoal e confere cada afirmação contra o código e a documentação. [A]
6. Prefira sessões independentes a "mesa-redonda" de agentes: se um lê o relatório do outro, concorda por inércia. [A]
7. A revisão por persona pode apontar que algo está errado, mas não tem autoridade para inventar a frase correta; correção factual vem do código/documentação. [A]
8. Personas simuladas são hipóteses, não substituem usuário real; testes automáticos (links, contraste, acessibilidade com axe-core, overflow) continuam necessários. [A]
9. Mantenha a proporção: isso vale para sites pequenos e escopos que uma pessoa experiente entende e revisa. Projeto grande, com regras privadas e integrações antigas, continua grande. [A]
10. Com dois agentes (Claude Code e Codex), quando a cota de um acaba, continue com o outro. [A]
11. Para começar com agentes, uma pessoa, um projeto e um agente bastam; o setup dele com vários agentes e dois monitores é configuração madura, não requisito. [A]
12. Piloto de IA numa empresa: tarefa reversível, dado não sensível, critério de aceitação, prazo, orçamento e medição. [A]
13. Ainda é preciso entender navegador, rede, cache, acessibilidade, semântica, responsividade e SEO para julgar se o agente entregou solução ou "bomba-relógio bonita". [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| HTML/CSS não são programação | HTML é marcação (estrutura), CSS é apresentação; complexidade acidental não vira programação | Opinião antiga, reafirmada | Sim (definição técnica) |
| Front-end que só transforma decisão pronta em código é automatizável | Todos os modelos "Tier A" que ele testa, de Claude a Kimi, fazem isso com confiabilidade | out/2026 | Sim |
| Mobile e desktop também (Flutter, Kotlin, Swift/SwiftUI, Rust/Tauri, C#, Electron) | Testou em FrankYomik, Frank Sherlock, Frank Karaoke, FRANK MANGA+ | out/2026 | Sim, com direção e verificação |
| A bolha de juro zero atrasou a automação | Era mais fácil contratar 50 pessoas para montar tela do que automatizar | Anos 2010 → 2022 | Interpretação histórica dele |
| Restrição == Inovação | Necessidade obriga a escolher e priorizar | Palestra 2013/2019 | Atemporal |
| "VS Code é o novo cartão perfurado" | A interface muda; julgamento ganha valor, teclado perde | abr/2026 | Sim |
| Júnior terá que construir a própria escada | Agente faz as tarefas fáceis; empresa não tem obrigação de manter trabalho ineficiente como treino | out/2026 | Sim, polêmico |
| Back-end CRUD e cola de APIs também será automatizado | Mesmo padrão: copiar, adaptar, rodar, corrigir | out/2026 | Sim |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Google Stitch (Google Labs) | Gerar direções visuais/interfaces a partir de texto e imagem; exporta `DESIGN.md` para outros agentes | Fugir do visual genérico; site sem designer | Como entrega final (mockup não resolve páginas internas) | Web, tem API com token | Atual (experimental) |
| Claude Code | Agente que leva o design ao repositório, ajusta, testa e faz deploy | Implementação | — | Terminal | Atual |
| Codex (OpenAI) | Mesmo papel, alternado com Claude quando a cota acaba | Implementação | — | Terminal | Atual |
| axe-core | Auditoria automática de acessibilidade | Sempre em sites | — | Navegador/CI | Atual |
| Flutter | Apps Android/Linux/iOS | Mobile multiplataforma com agente | — | Multiplataforma | Atual |
| Rust + Tauri | Apps desktop (AppImage, DMG, .exe) | Desktop leve multiplataforma | Deu trabalho nos primeiros projetos | Linux/macOS/Windows | Atual |
| Kotlin, Swift/SwiftUI, C#, Electron | Outras opções mobile/desktop que agentes conhecem | — | — | — | Atual |

## Receitas e comandos
Prompt de revisão por persona (resumo fiel da estrutura que ele mostra) [A]:
```text
Abra este site em desktop e celular: [URL].
Você é [perfil], conhece [contexto] e nunca viu este produto.
Seu objetivo é [decisão ou tarefa concreta].
Navegue como essa pessoa. Não leia código nem documentação interna antes.
Registre: o que entendeu nos primeiros dez segundos; o que acha que o produto faz e para quem;
onde não soube o próximo passo; promessas contraditórias ou difíceis de acreditar;
termos usados antes de explicar; problemas de leitura, teclado, contraste, toque e responsividade;
o que impediria você de testar, comprar ou aprovar.
Para cada achado, mostre a página e a evidência visível.
Separe bug factual, problema de uso e preferência subjetiva.
Não proponha redesign geral. Sugira a menor mudança que resolve o problema.
```
Fluxo do redesign [A]: Stitch gera direções → escolher/descartar/misturar → Claude Code ou Codex aplicam no repositório real (componentes, responsividade, imagens, SEO) → verificação em todas as páginas/temas/idiomas → personas independentes → sessão consolidadora confere contra código → correções → deploy.

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um site institucional ou landing page, ele tenderia a usar agente para todo o trabalho braçal e gastar o tempo humano em escolher direção, descartar versões ruins e decidir o que comunicar. [A/D]
- Se o PM disser "ficou com cara de IA", ele tenderia a trocar de ferramenta de design (Stitch) e dar metáfora + público, em vez de insistir no mesmo prompt. [A]
- Se o PM quiser lançar sem testes com usuários, ele tenderia a rodar personas simuladas independentes antes, tratando os achados como hipóteses. [A]
- Se o PM pedir app mobile e desktop, ele tenderia a Flutter (mobile) e Rust/Tauri (desktop), que ele já validou com agentes. [D]
- Se o resultado estiver "bom o suficiente" para o objetivo, ele publica e itera, sem perseguir perfeição. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** o fluxo "ferramenta de design → agente aplica → verificação ampla → revisão por personas independentes" é sólido e barato; a regra de não deixar personas lerem umas às outras evita viés de concordância.
- **Concordo em parte:** "HTML não é programação" é correto como definição, mas front-end moderno inclui muito JavaScript, estado e acessibilidade, que são engenharia. Ele mesmo reconhece que o valor está em entender browser e arquitetura.
- **Discordo / alternativa:** para produto com usuários reais (ex.: sistema interno de cadastro), uma única sessão de teste com 3–5 usuários reais costuma revelar mais do que personas; use personas antes, não no lugar. [C]

## Correções
| No original | Correto |
|---|---|
| (sem erros factuais relevantes encontrados) | O próprio post corrige a cronologia: GPT-2 é de 2019, ChatGPT de fim de 2022 |

## Termos explicados para o PM
- **Landing page:** página única de apresentação de um produto.
- **Responsivo:** o site se adapta a celular, tablet e computador.
- **SEO:** ajustes para o site aparecer bem no Google.
- **Persona:** um personagem fictício que representa um tipo de usuário.
- **Deploy:** colocar a nova versão no ar.
- **Preview deploy:** versão de teste publicada num endereço separado antes de ir para o ar.
- **ARIA / axe-core:** marcações de acessibilidade e uma ferramenta que verifica se estão certas.

## Ligações
- VS Code é o novo Cartão Perfurado — https://akitaonrails.com/2026/04/11/vs-code-e-o-novo-cartao-perfurado/
- Existem linguagens melhores pra programar com LLMs? — https://akitaonrails.com/2026/10/11/existem-linguagens-melhores-pra-programar-com-llms/
- Rant: IA acabou com programadores — https://akitaonrails.com/2026/02/08/rant-ia-acabou-com-programadores/
- Akitando #138, começo de carreira — https://akitaonrails.com/2023/02/14/akitando-138-meu-comeco-de-carreira-durante-a-bolha-1997-a-2002-bug-do-milenio-crash/
- Adicionando segurança de verdade nos seus apps GUI Linux vibecoded — https://akitaonrails.com/2026/11/06/adicionando-seguranca-de-verdade-nos-seus-apps-gui-linux-vibecoded/
