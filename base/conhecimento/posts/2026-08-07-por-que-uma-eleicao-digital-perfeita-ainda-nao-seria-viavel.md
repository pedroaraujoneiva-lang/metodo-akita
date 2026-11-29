# Por que uma eleição digital perfeita ainda não seria viável?

- **Fonte:** https://akitaonrails.com/2026/08/07/por-que-uma-eleicao-digital-perfeita-ainda-nao-seria-viavel/
- **Data:** 07/08/2026 · **Tipo:** post (ensaio + tutorial de criptografia)
- **Situação em 2026:** Atemporal na parte técnica (compromissos, Merkle, Benaloh, ZK, assinatura cega) · a parte sobre o sistema eleitoral brasileiro é opinião política datada de 2026.
- **Marcação:** [A] o Akita diz · [D] deduzido do que ele diz · [C] complemento seu, não é do Akita

## Em uma frase
Dá para montar, com peças criptográficas já em produção (compromissos Pedersen, Merkle tree pública, desafio de Benaloh, provas de conhecimento zero, assinaturas cegas), uma eleição digital verificável por qualquer um sem segredo nenhum; mas mesmo esse sistema "perfeito" falharia porque quase ninguém entende a matemática, e verificação que só especialista faz não é verificação pública.

## Quando a LLM deve consultar este cartão
- Projetar sistemas que precisam ser auditáveis por terceiros (logs, votações, registros).
- Explicar ao PM hash como compromisso, Merkle proof, ZK, assinatura cega.
- Decidir entre "segurança por custódia/sigilo" e "segurança por verificação pública".
- Avaliar se uma solução técnica resolve um problema que é, na verdade, de confiança social.

## Regras práticas
1. Prefira segurança por verificação pública ("não confie, confira") a segurança por custódia e sigilo; com verificação certa, o sistema pode até estar online. [A]
2. Isolamento (air gap) não prova honestidade do software; malware chega por fábrica, atualização, pendrive (Stuxnet). [A]
3. Hash como compromisso: publique `hash(valor:nonce)` e revele depois; o nonce impede adivinhar valores. Se o usuário puder revelar, ele pode provar a terceiros (coerção). [A]
4. Compromisso Pedersen oculta perfeitamente e vincula computacionalmente; se quem gera o nonce é o sistema e o descarta, o usuário não consegue provar o conteúdo a ninguém. [A]
5. Registros públicos devem ser append-only em Merkle tree, replicados e assinados por observadores independentes (modelo Certificate Transparency); prova de inclusão precisa de só ~log2(n) hashes (≈28 para 150 milhões). [A]
6. Para checar que uma máquina registrou o que mostrou, use o desafio de Benaloh: o usuário pode "testar" uma cédula (máquina revela, cédula anulada) sem que a máquina saiba antes se será teste ou valendo. [A]
7. Validade sem revelar conteúdo: prova de conhecimento zero (Schnorr; versão não interativa via Fiat-Shamir; disjunção "0 ou 1"). [A]
8. Impedir registros fantasmas: cada entrada exige credencial (assinatura cega) emitida por evento de autenticação público; confira "entradas == autenticações". [A]
9. O elo mais fraco é humano/físico (autenticação); o bom desenho limita o estrago de cada fraude a uma unidade e torna falhas visíveis. Biometria é dado irrevogável: banco central dela é ponto único de falha. [A]
10. Incentive a verificação (ex.: sorteio entre recibos verificados), em vez de cobrar para participar. [A]
11. Antes de propor solução técnica, pergunte se as pessoas que precisam confiar conseguem entender e fiscalizar; se não, a opacidade só troca de lugar. [A]
12. Código e números de brinquedo servem para ensinar; produção usa primos de 2048 bits ou curvas elípticas e implementações auditadas. [A/C]

## Decisões e opiniões do Akita
| Afirmação | Argumento dele | Contexto/época | Ainda vale? |
|---|---|---|---|
| "Abrir a urna" para técnicos é teatro | Hardware não prova ausência de malware | 2026 | Opinião política dele |
| Não defende o sistema atual nem uma alternativa | Processos ao redor são opacos | 2026 | Opinião |
| Tecnologia para eleição digital verificável existe | Peças já usadas em Monero, Zcash, CT | 2026 | Sim |
| Mesmo assim não serviria | Confiança exige entendimento público; papel contado em público é o padrão-ouro | 2026 | Argumento sólido [D] |
| Sistema atual é auditável de formas reais, mas todas dependem do software | BU × RDV provam consistência interna, não fidelidade ao voto | 2026 | Sim, bem fundamentado com fontes |

## Tecnologias, ferramentas e linguagens citadas
| Item | Para quê | Quando usar | Quando evitar | Sistema operacional / ambiente | Situação em 2026 |
|---|---|---|---|---|---|
| SHA-256 | Hash/compromisso | Integridade | — | — | Atual |
| Pedersen, ElGamal | Compromisso oculto; cifra apurável | Votação, valores confidenciais | Implementação caseira | — | Atual |
| Merkle tree / transparency log | Registro público imutável | Auditoria | — | — | Atual |
| Benaloh challenge, Helios, ElectionGuard | Votação verificável | Pesquisa/pilotos | — | — | Atual |
| Schnorr, Fiat-Shamir, zk-SNARKs | Provas ZK | Provar sem revelar | — | — | Atual |
| Assinatura cega (Chaum), mix-net | Anonimato na emissão e apuração | — | — | — | Atual |
| Monero (ring signatures, stealth, RingCT), Zcash | Cripto com privacidade | — | — | — | Atual |

## Receitas e comandos
```python
import hashlib
def commit(voto, nonce): return hashlib.sha256(f"{voto}:{nonce}".encode()).hexdigest()
p, q, g, h = 23, 11, 4, 8            # números de brinquedo
def pedersen(v, n): return (pow(g, v, p) * pow(h, n, p)) % p
def merkle_verify(leaf, proof, root):
    cur = leaf
    for h_, side in proof:
        cur = H(h_ + cur) if side == "esq" else H(cur + h_)
    return cur == root
```
- Schnorr: `t = g^r`, desafio `c`, resposta `z = r + c·s mod q`; verifica `g^z == t·y^c (mod p)`. [A]

## Como o Akita decidiria (heurísticas)
- Se o PM pedir um registro "à prova de adulteração", ele usaria log append-only com Merkle tree replicado e provas de inclusão, não "confie no banco". [D]
- Se o PM pedir sistema que prove algo sem expor dados, ele mencionaria compromissos e ZK, mas avisaria que exige biblioteca auditada. [D]
- Se a solução técnica exigir que usuários comuns confiem em matemática que não entendem, ele apontaria o limite social. [A]

## Leitura crítica (perspectiva de 2026)
- **Concordo:** a parte técnica é correta e didática; a conclusão epistemológica é forte.
- **Concordo em parte:** "o único que tem 100% de certeza é quem verifica a matemática" vale para quase toda tecnologia (TLS, bancos); a sociedade aceita confiança delegada quando há muitos verificadores independentes. A diferença está no peso político da eleição.
- **Discordo / alternativa:** sem divergência técnica; trate as avaliações do sistema eleitoral como opinião dele, com as fontes citadas no apêndice.

## Termos explicados para o PM
- **Compromisso (commitment):** "envelope lacrado" digital: fixa um valor sem revelar.
- **Prova de inclusão Merkle:** poucos hashes que provam que um item está num conjunto.
- **Prova de conhecimento zero:** convencer que algo é verdade sem revelar o segredo.
- **Assinatura cega:** assinar um documento sem ver o conteúdo.
- **Mix-net:** embaralha registros cifrados para cortar o vínculo com a origem.
- **Append-only:** só acrescenta, nunca apaga.

## Ligações
- [Akitando] #147 - Criptografia na Prática (Merkle, assinaturas): https://akitaonrails.com/2023/11/10/akitando-147-criptografia-na-pratica-certificados-bittorrent-git-bitcoin/
- Explorando o problema escandaloso do RNG da Coinkite: https://akitaonrails.com/2026/08/01/explorando-o-problema-escandaloso-do-rng-da-coinkite/
