import json, collections
p = json.load(open("catalogo.json", encoding="utf-8"))
ICON = {"Atual":"🟢","Atemporal":"🔵","Datado":"🟡","Superado":"🟠","Obsoleto":"🔴","Histórico":"🟣","Pessoal":"⚪"}
c = collections.Counter(x["situacao"] for x in p)
L = ["# Catálogo do blog AkitaOnRails e do canal Akitando", "",
"Catálogo em ordem cronológica de tudo que Fabio Akita publicou no blog (2006 até 27/11/2026) e dos vídeos do canal Akitando sem transcrição no blog.",
"Feito para estudo pessoal e para servir de fonte a qualquer LLM. Conteúdo original de Fabio Akita, licença CC BY-NC-SA 4.0 (dar crédito, uso não comercial, compartilhar igual). Fonte: github.com/akitaonrails/akitaonrails.github.io.", "",
"## Números", "", f"- {len(p)} itens: 836 posts e 5 vídeos sem transcrição.",
f"- {sum(1 for x in p if x['tipo'].startswith('Vídeo Akitando'))} posts são transcrições de vídeos do Akitando. O canal tem 149 vídeos públicos; 144 estão no blog.", "",
"## Legenda da situação", "",
"A situação foi classificada automaticamente (data, tags e versões citadas no título). É uma triagem: confira antes de tratar como verdade.", ""]
DESC = {"Atual":"publicado em 2025 ou 2026","Atemporal":"fundamento, princípio ou carreira; continua valendo","Datado":"a ideia pode valer, mas versões, ferramentas ou contexto mudaram","Superado":"benchmark de IA substituído por teste mais novo","Obsoleto":"tecnologia ou versão fora de uso","Histórico":"evento ou notícia da época","Pessoal":"relato pessoal ou entretenimento"}
for k in ["Atual","Atemporal","Datado","Superado","Obsoleto","Histórico","Pessoal"]:
    L.append(f"- {ICON[k]} **{k}** ({c[k]}): {DESC[k]}.")
L += ["", "## Linha do tempo", ""]
by = collections.defaultdict(list)
for x in p: by[x["data"][:4]].append(x)
for y in sorted(by):
    cy = collections.Counter(x["situacao"] for x in by[y])
    L.append(f"### {y} ({len(by[y])} itens: " + ", ".join(f"{v} {k.lower()}" for k,v in cy.most_common()) + ")")
    L.append("")
    for x in by[y]:
        v = " 🎬" if x["youtube"] else ""
        L.append(f"- {x['data']} {ICON[x['situacao']]} [{x['titulo']}]({x['url']}){v} | {x['area']} | {x['resumo']}")
    L.append("")
open("CATALOGO.md","w",encoding="utf-8").write("\n".join(L))
print(len(L), "linhas")
