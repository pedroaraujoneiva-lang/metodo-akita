# [Akitando] #104 - RANT: Empreendendo com Software do JEITO ERRADO!

- **Fonte:** https://akitaonrails.com/2021/09/28/akitando-104-rant-empreendendo-com-software-do-jeito-errado/
- **Data:** 28/09/2021 · **Tipo:** transcrição Akitando #104 (opinião)
- **Situação em 2026:** Atemporal · erros de quem encomenda software continuam os mesmos; vale muito para PM não técnico.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Quem não é técnico e quer construir um negócio de software precisa de um sócio técnico experiente, controle das próprias chaves e contas, uma versão mínima em 2–3 meses em vez de um projeto perfeito de 2 anos, e a consciência de que software nunca fica pronto — economia porca sempre sai caro.

## Quando a LLM deve consultar este cartão
- O PM vai começar um produto ou contratar quem desenvolva.
- O PM traz mockups/especificação completa e pede "prazo e preço fechados".
- Definir o que entra na versão 1 (admin, relatórios, integrações).
- Integrar com ERP ou serviço lento no fluxo de compra.
- Decidir sobre terceirização, contratos, NDA, propriedade do código.

## Regras práticas
1. Sua ideia provavelmente não é original; originalidade vem de anos no setor. Sem experiência no setor, tenha um sócio que tenha. [A]
2. Negócio de tecnologia precisa de um responsável técnico experiente de confiança (CTO/sócio); não terceirize o negócio central inteiro. [A]
3. Um curso rápido de programação não torna o fundador capaz de construir sistemas robustos. [A]
4. As chaves são suas: contas de nuvem, GitHub, domínio, banco de dados devem estar em nome da empresa, com o dono capaz de remover o acesso de qualquer terceiro. [A]
5. Com LGPD, vazamento causado por terceiro é responsabilidade sua; leia a lei antes de compartilhar dados. [A]
6. Se o negócio central não é tecnologia (ex.: vender produtos), use plataforma pronta (Shopify, Magento); construa sob medida só quando tiver volume e margem. [A]
7. Não gaste mockups em login/cadastro/"esqueci a senha"; especifique o que ninguém lembra: área administrativa, relatórios, integrações com backoffice, controles. [A]
8. Design emerge do software em uso; o que você desenha antes é o que "acha" que precisa, não o que precisa. [A]
9. Planeje uma versão mínima de 2–3 meses para testar ideia e mercado; se falhar, perdeu 3 meses, não 2 anos. [A]
10. Software nunca termina: sempre haverá atualizações de segurança, bibliotecas, suporte e melhorias; orce isso como rotina. [A]
11. Integrações lentas (ERP) não podem bloquear o fluxo crítico (checkout): torne assíncrono com fila — e monitore a fila. [A]
12. Não exagere no oposto: prever tudo antes de ter usuários torna o projeto lento e caro. [A]
13. Time só de seniores é desperdício e desmotiva; seniores orientando juniores produz mais e forma a próxima geração. [A]
14. Cuidado com fornecedor barato cujo contrato não te dá a propriedade do código; software é propriedade intelectual. [A]
15. Site não é a página inicial: o grosso do trabalho é invisível (integrações, banco, admin). Desconfie de "faço igual por mil dólares". [A]
16. NDA para ideia é inútil e cláusula de exclusividade de setor é abusiva. [A]
17. Terceiros devem trabalhar junto com sua equipe de confiança, nunca como caixa-preta que entrega meses depois. [A]
18. A linguagem/framework certa é a que seus melhores profissionais preferem; não é o fundador quem deve escolher. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| Fundador não técnico sem sócio técnico experiente "nem comece" | Core business sem dono | 2021 | Sim; com LLMs, o papel de "dono técnico" ainda é necessário para revisar e decidir [C] |
| Pagar metade a um fornecedor muito barato leva a pagar o dobro depois para consertar | Caso real | Atemporal | Sim |
| Licitações de software que pedem prazo fechado com "definir escopo" como tarefa são absurdas | Escopo não definido | 2021 | Sim |

## Como o Akita decidiria (heurísticas)
- Se o PM chegar com 100 telas desenhadas, ele jogaria a maioria fora e definiria uma versão mínima de 2–3 meses, incluindo admin e relatórios. [A]
- Se o PM pedir "preço fechado para o sistema todo", ele daria ordem de grandeza da versão mínima e explicaria o custo contínuo. [A]
- Se um freelancer controlar as senhas, ele mandaria transferir as contas para a empresa imediatamente. [A]
- Se uma integração lenta travar vendas, ele a tornaria assíncrona com fila. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** praticamente tudo.
- **Complemento PM + LLM:** a LLM pode fazer parte do papel técnico, mas as regras 4, 9, 10 e 17 continuam: contas no nome do PM, entregas pequenas e testáveis, nada de caixa-preta. [C]
- **Concordo em parte:** "curso de programação não faz diferença para o fundador" — não o torna desenvolvedor, mas entender o básico ajuda a avaliar fornecedores e LLMs. [C]

## Termos explicados para o PM
- **Core business:** a atividade principal que gera valor para a empresa.
- **Mockup:** desenho das telas antes de programar.
- **Backoffice / ERP:** sistemas internos (estoque, financeiro, RH).
- **Assíncrono com fila:** a tarefa lenta é colocada numa fila e feita depois, sem travar o usuário.
- **Capex x opex:** comprar/construir x alugar/assinar.
- **NDA:** acordo de confidencialidade.

## Ligações
- Akitando #34 - Conhecendo a SAP (2018): https://akitaonrails.com/2018/12/26/akitando-34-voce-nao-sabe-nada-de-enterprise-conhecendo-a-sap/
- A Economia do Desenvolvimento de Software (2017): https://akitaonrails.com/2017/06/22/a-economia-do-desenvolvimento-de-software/
- Estimativas São Promessas (2017): https://akitaonrails.com/2017/06/26/estimativas-sao-promessas-uma-metafora-melhor/
- Akitando #49 - filas e cache (2019): https://akitaonrails.com/2019/04/24/akitando-49-devo-usar-nosql-endgame-para-iniciantes-em-programacao-serie-comecando-aos-40/
