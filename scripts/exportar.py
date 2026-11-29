import json, csv, sys, collections
p = json.load(open("catalogo.json", encoding="utf-8"))
cols = ["Nº","Data","Ano","Título","Situação","Área","Tipo","Resumo","Por que essa situação","Link","Link em inglês","Vídeo no YouTube","Tags","Palavras"]
with open("catalogo-akita.csv","w",newline="",encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in p:
        w.writerow([x["n"],x["data"],x["data"][:4],x["titulo"],x["situacao"],x["area"],x["tipo"],x["resumo"],x["motivo"],x["url"],x["url_en"],
                    f"https://www.youtube.com/watch?v={x['youtube']}" if x["youtube"] else "",", ".join(x["tags"]),x["palavras"]])
print("csv ok", len(p))
