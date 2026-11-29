# Davi e Golias digital: Entendendo MegaLag vs Honey/Paypal

- **Fonte:** https://akitaonrails.com/2026/08/12/davi-e-golias-digital-entendendo-megalag-vs-honey-paypal/
- **Data:** 12/08/2026 · **Tipo:** post (análise de caso)
- **Situação em 2026:** Atual · caso judicial em andamento (fase de provas em 2026, julgamento previsto para 2027); lições técnicas e éticas são atemporais.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
A extensão Honey (PayPal) roubava comissões de afiliados forçando o "último clique" no checkout e, para não ser pega, usava um "defeat device" configurado remotamente em JSON (`ssd.json`) que só obedecia às regras de stand down quando o usuário parecia auditor (conta nova, poucos pontos, cookie de painel de afiliados, e-mail com "test"); a configuração em texto claro e a telemetria entregaram tudo.

## Quando a LLM deve consultar este cartão
- Projetar integrações de afiliados, cupons ou extensões de navegador.
- Decidir sobre configuração remota (feature flags vindas do servidor) e seus riscos éticos e legais.
- Avaliar permissões pedidas por extensões/apps.
- Explicar ao PM atribuição last-click e stand down.
- Investigar comportamento suspeito de software de terceiros.

## Regras práticas
1. Nunca construa lógica que se comporta diferente quando detecta auditoria ou teste ("defeat device"): é fraude e, quando descoberta, prova intenção. [A/D]
2. Regras de negócio buscadas do servidor contornam a revisão das lojas de extensões; isso é poder grande que deve ser usado com transparência e registro. [A/D]
3. Telemetria registra decisões: o que você loga vira evidência (contra ou a favor). Logue com propósito. [A/D]
4. Respeite contratos de plataforma (stand down de afiliados desde 2002): se o usuário chegou por link de outro afiliado, não interfira. [A]
5. Separar dados relacionados em listas paralelas para "esconder" a relação não engana análise; ofuscação não é defesa. [A]
6. Source maps publicados expõem código; o app iOS vazou praticamente sem ofuscação. [A]
7. Para investigar software: capture tráfego (Fiddler, packet capture), compare builds antigos arquivados, reproduza na versão pública sem modificar. [A]
8. Como usuário: desconfie de extensões que leem e modificam dados em todo site; desinstale as que monetizam no checkout. [A]
9. Empresas acusadas devem responder com fatos, não ameaças e negação; a estratégia "negar, ameaçar, minimizar" piora o caso. [A]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| PayPal mentiu ao dizer que o código era anterior à aquisição | O sistema foi reconstruído em 2021 sob o PayPal | 2026 | Sim, com base nos builds arquivados |
| Honey é causa perdida; desinstale | Permissões amplas, histórico de abuso | 2026 | Sim |
| Lojas "pagam para sair" do Honey: extorsão econômica | Política de não remover códigos sem relação comercial | 2026 | Sim (citando o MegaLag) |
| Um dev independente fez o que redes bilionárias não fizeram em oito anos | Análise técnica cuidadosa | 2026 | Sim |
| PayPal deve buscar acordo para evitar depoimentos | Palpite | 2026 | Opinião |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| Extensões de navegador (Chrome Web Store) | Cupons, cashback | — | Com permissões de ler/alterar todos os sites sem necessidade | Navegador | Atual (regras da loja endurecidas em 2025) |
| Cookies de afiliado / last-click attribution | Atribuir comissão | Padrão do mercado | — | Web | Atual |
| Rakuten PublisherStandown-SDK | Implementar stand down corretamente | Extensões de afiliado | — | JavaScript | Atual |
| Fiddler, Wayback Machine, source maps | Investigação | Auditoria | — | — | Atual |

## Receitas e comandos
```json
{"ssd": {"base": {"gca": 1, "bl": 1, "uP": 65000}, "LS": {"uP": 5001}}}
```
- Leitura: `gca` = procurar cookies de painel de afiliados (se achar, comporta-se bem); `uP` = pontos mínimos para ignorar stand down; `bl` = lista negra; mais `uL` (logado) e `uA` (idade da conta). [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir "deixa a regra configurável pelo servidor para mudar sem atualizar o app", ele aceitaria com log e transparência, e recusaria qualquer regra que trate auditores de forma diferente. [D]
- Se o PM quiser monetizar com afiliados, ele seguiria stand down e as regras das redes. [D]
- Se aparecer comportamento estranho num software, ele capturaria tráfego e compararia versões. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a análise técnica é sólida e baseada em fontes primárias (vídeos, Edelman, petições).
- **Concordo em parte:** o caso ainda não foi julgado; "roubou" é a acusação sustentada por evidências fortes, não sentença.
- **Discordo / alternativa:** nada de fundo.

## Termos explicados para o PM
- **Afiliado:** quem indica um produto por link e ganha comissão na venda.
- **Last-click attribution:** o último link clicado antes da compra leva a comissão.
- **Stand down:** regra que obriga extensões a "sair do caminho" quando outro afiliado trouxe o cliente.
- **Defeat device:** mecanismo que faz o produto se comportar bem só durante testes (como o Dieselgate).
- **Configuração remota:** regras baixadas do servidor que mudam o comportamento sem nova versão.
- **Discovery:** fase do processo americano em que as partes entregam documentos internos.

## Ligações
- Fiz o Fable 5 analisar código do TikTok, Clash of Kings e Gov.br (análise estática de apps): https://akitaonrails.com/2026/07/08/fable-5-analisar-codigo-tiktok-clash-of-kings-govbr-fingerprint/
- [Akitando] #113 - Os 12 Fatores (feature flags e configuração): https://akitaonrails.com/2022/01/29/akitando-113-a-forma-ideal-de-projetos-web-os-12-fatores/
