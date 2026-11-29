import os, re, json, sys, collections, yaml
from urllib.parse import urlparse
root = sys.argv[1]
cat = {x["slug"]: x for x in json.load(open("catalogo.json", encoding="utf-8")) if x["slug"]}
refs = collections.defaultdict(lambda: {"posts": [], "textos": collections.Counter()})
LINK = re.compile(r'(!?)\[([^\]]{0,200})\]\((https?://[^)\s]+)\)')
BARE = re.compile(r'(?<![(\["])(https?://[^\s)<>"\]]+)')
for d, _, files in os.walk(os.path.join(root, "content")):
    if "index.md" not in files: continue
    txt = open(os.path.join(d, "index.md"), encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n(.*)", txt, re.S)
    if not m: continue
    fm = yaml.safe_load(m.group(1)); body = re.sub(r"```.*?```", "", m.group(2), flags=re.S)
    post = cat.get(fm.get("slug"))
    if not post: continue
    seen = set()
    found = [(t, u) for img, t, u in LINK.findall(body) if not img]
    found += [("", u) for u in BARE.findall(LINK.sub("", body))]
    for t, u in found:
        u = u.rstrip(".,;:'")
        host = urlparse(u).netloc.lower().removeprefix("www.")
        if not host or "akitaonrails" in host or host.endswith("amazonaws.com") and "/images" in u: continue
        if re.search(r"\.(png|jpe?g|gif|webp|svg)(\?|$)", u, re.I): continue
        if u in seen: continue
        seen.add(u)
        r = refs[u]; r["posts"].append(post); 
        if t.strip(): r["textos"][t.strip()] += 1
def tipo(host, u):
    if "github.com/akitaonrails" in u.lower() or "UCib793mnUOhWymCh2VJKplQ" in u or "@akitando" in u.lower() or "codeminer42" in host or "themakitachronicles" in host or "theconf" in host: return "Do próprio Akita"
    if "amazon." in host or "goodreads" in host or "casadocodigo" in host or "pragprog" in host or "oreilly" in host or "manning" in host: return "Livro"
    if "wikipedia" in host: return "Wikipédia"
    if "youtube" in host or "youtu.be" in host or "vimeo" in host: return "Vídeo"
    if "github.com" in host or "gitlab.com" in host: return "Código / repositório"
    if "arxiv" in host or "acm.org" in host or "ieee" in host or u.lower().endswith(".pdf"): return "Paper / PDF"
    if "twitter.com" in host or host == "x.com" or "facebook" in host or "instagram" in host or "linkedin" in host: return "Rede social"
    if "slideshare" in host or "speakerdeck" in host: return "Slides"
    return "Artigo / site"
rows = []
for u, r in refs.items():
    host = urlparse(u).netloc.lower().removeprefix("www.")
    ps = sorted(r["posts"], key=lambda x: x["data"])
    rows.append(dict(url=u, dominio=host, tipo=tipo(host, u), texto=(r["textos"].most_common(1)[0][0] if r["textos"] else ""),
        citacoes=len(ps), primeira=ps[0]["data"], ultima=ps[-1]["data"],
        primeiro_post=ps[0]["titulo"], link_post=ps[0]["url"], areas=", ".join(sorted({p["area"] for p in ps}))))
rows.sort(key=lambda x: (-x["citacoes"], x["primeira"]))
json.dump(rows, open("referencias.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(rows), "links externos únicos")
print(collections.Counter(x["tipo"] for x in rows))
print(collections.Counter(x["dominio"] for x in rows).most_common(25))
for x in rows[:15]: print(x["citacoes"], x["url"][:90], "|", x["texto"][:40])

import csv
with open("referencias-akita.csv","w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["Citações","Tipo","Texto do link","Link","Domínio","Primeira citação","Última citação","Primeiro post que cita","Link do post","Áreas"])
    for x in rows: w.writerow([x["citacoes"],x["tipo"],x["texto"],x["url"],x["dominio"],x["primeira"],x["ultima"],x["primeiro_post"],x["link_post"],x["areas"]])
