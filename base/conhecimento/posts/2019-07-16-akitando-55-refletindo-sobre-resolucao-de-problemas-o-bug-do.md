# [Akitando] #55 - Refletindo sobre RESOLUÇÃO de Problemas | O bug do Premiere

- **Fonte:** https://akitaonrails.com/2019/07/16/akitando-55-refletindo-sobre-resolucao-de-problemas-o-bug-do-premiere/
- **Data:** 16/07/2019 · **Tipo:** transcrição Akitando #55
- **Situação em 2026:** Atemporal · método de investigação de problemas; o caso técnico (Premiere, OBS, proxies) é só ilustração.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Diante de um problema, a primeira hipótese é que você não sabe usar a ferramenta, não que o hardware, o sistema ou a ferramenta são ruins; investigue por eliminação, durma, converse com alguém, e não troque de ferramenta no meio de um prazo.

## Quando a LLM deve consultar este cartão
- Depurar um erro ou travamento num projeto do PM.
- Alguém propõe "trocar de linguagem/framework/servidor/computador" para resolver um bug.
- Prazo apertado com problema inesperado.
- Avaliar o próprio nível (júnior x sênior) e plano de estudo.

## Regras práticas
1. Primeira hipótese: o erro é seu (uso, configuração, conhecimento). Hardware, sistema operacional e ferramenta são as últimas hipóteses. Milhares de pessoas usam a mesma ferramenta para trabalhos maiores. [A]
2. As três respostas automáticas — comprar hardware melhor, trocar de sistema, trocar de ferramenta — quase nunca devem ser as primeiras. [A]
3. Leia o sintoma com precisão: "fica lento" é diferente de "trava tudo"; hardware fraco causa lentidão, não travamento. [A]
4. Investigue por eliminação: liste sintomas e hipóteses e teste uma de cada vez. [A]
5. Converse com alguém (método socrático, "Watson"): mesmo quem não sabe a resposta ajuda a organizar o raciocínio. Sozinho, escreva sintomas e hipóteses no papel. [A]
6. Quando estiver tarde e travado, vá dormir; insistir de madrugada rende pouco. [A]
7. Não migre de ferramenta, linguagem ou framework no meio de uma emergência com prazo; migração tem custo de aprendizado e riscos novos. Avalie com calma depois. [A]
8. Ecossistema (documentação, comunidade, recursos prontos) pesa na escolha de ferramenta, não só preço e recursos. [A]
9. Mesmo sem resolver, cada tentativa ensina algo útil para o futuro. [A]
10. Fazer a mesma coisa 50 vezes não te faz sênior: você chega aos 20% rápido e estaciona; só sobe de nível enfrentando problemas novos. Procure-os. [A]
11. Saber o que você não sabe é progresso; falsa humildade é inútil — liste objetivamente o que falta e treine um item por vez. [A]
12. Iniciante não deve começar como freelancer/home office: precisa de alguém para dialogar. [A]
13. Estimativas estouram com imprevistos; deixe margem. [D]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Windows 10 ficou estável como desktop; não usaria como servidor | Experiência de 2 anos | 2019 | Em linhas gerais [C] |
| Usa Linux em VM para desenvolver | Gosta de programas do Windows/Mac | 2019 | Hoje WSL2 é a alternativa comum [C] |
| Final Cut é o melhor em usabilidade; DaVinci Resolve é poderoso e grátis | Experiência | 2019 | Sim; DaVinci cresceu muito [C] |
| Ele se considera júnior em edição de vídeo após 50 vídeos | Repetição não é evolução | 2019 | — |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Adobe Premiere (proxies, Render and Replace) | Edição de vídeo | Ecossistema Adobe | — | Windows/macOS | Atual |
| OBS (MKV/H.264) | Gravar tela | — | — | Qualquer | Atual |
| DaVinci Resolve, Final Cut | Alternativas | — | Trocar no meio do prazo | — | Atuais |
| ProRes / Cineform | Codecs de edição | Pré-renderizar | — | — | Atuais |

## Como o Akita decidiria (heurísticas)
- Se o PM disser "o sistema travou, vamos trocar de framework/servidor", ele investigaria a causa e o uso antes de trocar qualquer coisa. [A]
- Se um bug aparecer às vésperas da entrega, ele contornaria com o que já conhece e deixaria a migração para depois. [A]
- Se a LLM e o PM estiverem travados, ele pediria para listar sintomas e hipóteses e testar uma de cada vez. [A/D]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a ordem de hipóteses, eliminação, dormir, conversar, não migrar sob pressão.
- **Concordo em parte:** "todo bug é sempre culpa sua" — excelente ponto de partida, mas ferramentas têm bugs reais (ele mesmo diz que "parece um bug do programa"); depois de descartar o seu lado, procure issues conhecidas e reporte. [C]
- **Para PM + LLM:** a LLM também tende a sugerir "troque de biblioteca"; aplique a mesma regra: primeiro entender o erro. [C]

## Correções
| No original | Correto |
|---|---|
| "GTX 1070Ti com 16GB de VRAM" | A GTX 1070 Ti tem **8 GB** de VRAM |
| "Da Vince Resolve"; "Sony Vega" | DaVinci Resolve; Sony Vegas |

## Termos explicados para o PM
- **Proxy:** cópia em baixa resolução usada para editar com fluidez; o original entra só na exportação.
- **Render and Replace:** pré-calcular um trecho com efeitos e trocar pelo resultado.
- **Codec / container:** forma de comprimir o vídeo (H.264) / "envelope" do arquivo (MP4, MKV).
- **Método socrático:** chegar à resposta por perguntas simples em diálogo.
- **Thermal throttle:** a CPU reduz a velocidade quando esquenta demais.

## Ligações
- Akitando #38 - Conhecimentos Básicos (2019): https://akitaonrails.com/2019/02/06/akitando-38-conhecimentos-basicos-para-iniciantes-em-programacao-serie-comecando-aos-40/
- Akitando #76 - Aprendendo a Aprender (2020): https://akitaonrails.com/2020/04/01/akitando-76-guia-definitivo-de-aprendendo-a-aprender-a-maior-bronca-da-sua-vida-rated-r/
- Akitando #92 - RANT de 200K! Upgrade do meu PC (2021): https://akitaonrails.com/2021/02/11/akitando-92-rant-de-200k-upgrade-do-meu-pc/
