# [Akitando] #74 - Emacs vs Java | Oracle vs Google

- **Fonte:** https://akitaonrails.com/2020/03/18/akitando-74-emacs-vs-java-oracle-vs-google/ · vídeo https://www.youtube.com/watch?v=2q4WN-sIN6s
- **Data:** 18/03/2020 · **Tipo:** transcrição Akitando #74
- **Situação em 2026:** Histórico · A história (Emacs, GPL, Java, Oracle x Google) é de registro e o caso terminou em 2021; as lições sobre licença e dependência de fornecedor continuam válidas.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
A briga Stallman x Gosling pelo Emacs ajudou a criar a GPL e atrasou a abertura do Java, e isso desembocou no processo Oracle x Google; a lição é que licença e contrato por escrito valem mais que promessas de "empresa boazinha".

## Quando a LLM deve consultar este cartão
- Escolher uma licença para o código do PM (MIT, GPL, LGPL) ou avaliar a licença de uma dependência.
- Decidir se usa Java e qual JDK (Oracle JDK x OpenJDK).
- Avaliar risco de depender de uma tecnologia controlada por uma empresa só.
- Reimplementar uma API de terceiros (compatibilidade, "clean room").
- Explicar ao PM o que é software livre, copyleft, GNU/Linux.

## Regras práticas
1. Ao depender de tecnologia de uma empresa, leia a licença; não confie em promessa verbal ou "eles nunca vão fazer maldade". Tenha tudo por escrito. [A]
2. Se precisar de Java, use uma distribuição do OpenJDK, não o Oracle JDK pago. [A] Exemplos em 2026: Eclipse Temurin, Amazon Corretto. [C]
3. Ao usar código GPL, saiba que ligar seu programa a ele pode obrigar a abrir seu código; para bibliotecas existem LGPL e exceções (como a "classpath exception" do OpenJDK). [A]
4. Ao reimplementar algo de terceiros, não copie código original; implementação "clean room" (do zero, sem olhar a fonte) reduz risco jurídico. Copiar trechos foi o que complicou o Google. [A]
5. Julgue o software pelo software, não pela política ou personalidade do autor. Ninguém é perfeito; não coloque pessoas em pedestal. [A]
6. Seja pragmático na escolha de sistema e ferramenta, não evangelista. [A]
7. Entenda a história da tecnologia que você usa: ela não existe no vácuo e explica riscos atuais. [A]
8. Automação de release precisa conferir obrigações de licença (o próprio Emacs publicou binários sem fonte completa por erro de automação, 2009-2011). [A fato · D regra]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Todos no caso Emacs/Unipress foram vítimas de não entender copyright | Eram recém-formados; ingenuidade, não má-fé | Anos 1980 | Opinião histórica |
| APIs não deveriam ter copyright | Senão Linux (que reimplementa POSIX) ficaria em risco | 2020, caso em aberto | A Suprema Corte dos EUA decidiu em 2021 que o uso do Google foi "fair use", sem dizer se APIs têm copyright [C] |
| Nem Google nem Oracle estão totalmente certos | Google copiou código e apostou que sairia ileso; podia ter feito como a Microsoft com C# | 2020 | Leitura razoável |
| A plataforma Java é uma das melhores já criadas | Milhões de horas investidas | 2020 | Sim |
| Muitas empresas evitam Java por causa do licenciamento da Oracle | Fim das atualizações gratuitas em jan/2019 | 2019-2020 | Sim; a Oracle endureceu de novo em 2023 (assinatura por funcionário) [C] |
| Ele roda Windows com Linux por cima (WSL) | Pragmatismo | 2020 | Opinião de época; ver posts posteriores [D] |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| GNU Emacs | Editor programável em Emacs Lisp | Quem quer editor extensível ao extremo | Iniciante que só quer produtividade rápida [C] | Linux, macOS, Windows | Ativo |
| VI/VIM | Editor modal (Bill Joy / Bram Moolenaar) | Terminal, servidores | — | Unix/Linux | Ativo (Neovim popular) [C] |
| GPL / LGPL | Licenças copyleft | Quando quer que derivados continuem abertos | Biblioteca que você quer que empresas usem sem abrir código (prefira LGPL/MIT) [C] | — | Atuais |
| OpenJDK | Java aberto (GPL + classpath exception) | Sempre que precisar de Java | — | Qualquer | Padrão de fato |
| Oracle JDK | Java comercial | Só com contrato/suporte desejado | Sem orçamento de licença | Qualquer | Licença paga para produção [C] |
| Apache Harmony, GNU Classpath, GCJ | Reimplementações abertas antigas do Java | — | Sempre | — | Extintos |
| Dalvik | VM do Android original | — | — | Android | Substituída pelo ART (2014) [C] |

## Como o Akita decidiria (heurísticas)
- Se o PM quiser usar uma tecnologia "grátis" de uma empresa sem licença clara, ele alertaria para o risco de a empresa mudar as regras (BitKeeper, Sun/Oracle). [A/D]
- Se o PM precisar de Java, ele mandaria usar OpenJDK. [A]
- Se o PM perguntar se pode copiar código de um concorrente para ser compatível, ele diria não: reimplemente a interface do zero. [D]
- Se a discussão virar sobre a pessoa por trás do software, ele traria de volta para a qualidade técnica. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** desconfiar de dependência de fornecedor único; usar OpenJDK; entender licenças.
- **Concordo em parte:** "empresas evitam Java". Java segue muito usado em 2026 (Spring, Kotlin na JVM); o licenciamento é risco gerenciável com OpenJDK. [C]
- **Atualização:** o caso terminou. Em abril de 2021, a Suprema Corte dos EUA decidiu 6 a 2 a favor do Google (fair use). O medo de efeito cascata sobre Linux/POSIX não se concretizou. [C]
- **Alternativa:** para o projeto do PM, licença MIT ou Apache 2.0 é o caminho mais simples se não houver motivo para copyleft. [C]

## Correções
| No original | Correto |
|---|---|
| "GPK com cláusula de exclusão" | GPL com classpath exception |
| GCC Classpath | GNU Classpath |
| Oracle completava a compra da Sun em abril de 2009 | Anúncio em abril de 2009; conclusão em janeiro de 2010 |
| Google poderia pagar "até 80 bilhões" | A Oracle pedia cerca de US$ 8,8 bilhões |
| "Em 2020 ainda não temos veredito" | Decisão final em 05/04/2021, a favor do Google [C] |
| macOS "meio que derivado do FreeBSD" | O núcleo Darwin/XNU mistura Mach e código BSD, com muito da base vinda do FreeBSD; não é um derivado direto |
| Brian Reed; Mike Shamus; Brian Moolenar | Brian Reid; Michael Shamos; Bram Moolenaar |
| "free soft.org" | gnu.org / fsf.org |

## Termos explicados para o PM
- **Copyleft:** licença que obriga quem distribui versões modificadas a manter o código aberto.
- **GPL / LGPL:** a GPL "contamina" quem a usa; a LGPL é mais leve, feita para bibliotecas.
- **Clean room:** reescrever algo sem olhar o código original, para não ser acusado de cópia.
- **Fair use:** uso permitido de material protegido, sem pedir licença, em certas condições (lei dos EUA).
- **API:** o "cardápio" de funções que um sistema oferece para outros programas usarem.
- **POSIX:** padrão de API dos sistemas Unix, que o Linux segue.
- **OpenJDK:** a versão aberta e gratuita do Java.

## Ligações
- Akitando #70 (Git e o caso BitKeeper, outro exemplo de dependência de ferramenta comercial): https://akitaonrails.com/2020/02/05/akitando-70-entendendo-git-nao-e-um-tutorial/
- Akitando #117 (compilada x interpretada; JVM): https://akitaonrails.com/2022/04/15/akitando-117-linguagem-compilada-vs-interpretada-qual-e-melhor/
