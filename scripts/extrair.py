import os, re, sys, json, yaml, collections
root = sys.argv[1]; out = sys.argv[2]
posts = []
def en_url(d, rel):
    f = os.path.join(d, "index.en.md")
    if not os.path.exists(f): return ""
    m = re.match(r"---\n(.*?)\n---\n", open(f, encoding="utf-8").read(), re.S)
    slug = (yaml.safe_load(m.group(1)) or {}).get("slug") if m else None
    return f"https://akitaonrails.com/en/{rel[:10]}/{slug}/" if slug else f"https://akitaonrails.com/en/{rel}/"
for d, _, files in os.walk(os.path.join(root, "content")):
    if "index.md" not in files: continue
    rel = os.path.relpath(d, os.path.join(root, "content"))
    if not re.match(r"\d{4}/\d{2}/\d{2}/", rel): continue
    txt = open(os.path.join(d, "index.md"), encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n(.*)", txt, re.S)
    fm = yaml.safe_load(m.group(1)); body = m.group(2)
    yt = re.findall(r'youtube\s+(?:id=)?"?([A-Za-z0-9_-]{11})', body)
    title = str(fm.get("title","")).strip()
    num = re.search(r"\[Akitando\]\s*#(\d+)", title)
    words = len(re.findall(r"\w+", re.sub(r"```.*?```", "", body, flags=re.S)))
    code_blocks = len(re.findall(r"^```", body, re.M)) // 2
    posts.append(dict(
        data=str(fm.get("date",""))[:10], titulo=title, slug=fm.get("slug",""),
        url=f"https://akitaonrails.com/{rel[:10]}/{fm['slug']}/" if fm.get("slug") else f"https://akitaonrails.com/{rel}/",
        url_en=en_url(d, rel),
        resumo=str(fm.get("description","") or "").strip(),
        tags=[str(t) for t in (fm.get("tags") or [])],
        akitando=int(num.group(1)) if num else None,
        youtube=yt[0] if yt else "", palavras=words, blocos_codigo=code_blocks,
        draft=bool(fm.get("draft", False))))
posts.sort(key=lambda p: p["data"])
json.dump(posts, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(posts), "posts;", sum(p["draft"] for p in posts), "drafts;", sum(1 for p in posts if p["akitando"]), "akitando;", sum(1 for p in posts if p["youtube"]), "com youtube")
c = collections.Counter(t for p in posts for t in p["tags"])
print(len(c), "tags"); print(c.most_common(200))
print("sem resumo:", sum(1 for p in posts if not p["resumo"]))
