"""Salva no coleta.json um negócio lido do Google Maps (fotos com o prefixo gps-cs-s abreviado)."""
import json, os, sys
f = "novos/coleta.json"; d = json.load(open(f, encoding="utf-8"))
novo = json.loads(sys.stdin.buffer.read().decode("utf-8"))
for k, v in novo.items():
    v["photos"] = [p if p.startswith("http") else "https://lh3.googleusercontent.com/gps-cs-s/" + p for p in v["photos"]]
    d[k] = v
tmp = f + ".tmp"
json.dump(d, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
os.replace(tmp, f)
print("salvo:", ", ".join(novo), "| total:", len(d))
