"""Converte o novos/coleta.json (dicionário por chave, nota em texto) na lista "places" que o gerar_premium.py lê.
Uso: python3 novos/coleta_places.py saida.json [chave1,chave2,...]   (rode de dentro de _gerador/)
"""
import json, sys
d = json.load(open("novos/coleta.json", encoding="utf-8"))
so = set(sys.argv[2].split(",")) if len(sys.argv) > 2 else set(d)
out = []
for k, v in d.items():
    if k not in so: continue
    v = dict(v)
    v["rating"] = float(str(v.get("rating") or 0).replace(",", "."))
    v["rating_count"] = int(str(v.get("rating_count") or 0).replace(".", ""))
    out.append(v)
json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "negócios em", sys.argv[1])
