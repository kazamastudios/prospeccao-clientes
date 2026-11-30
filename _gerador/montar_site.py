"""Junta todas as demos num site só, pronto para publicar.

Cada negócio vira uma pasta: <dominio>/<slug>/ (site) e <dominio>/<slug>/links/ (página de links).
A raiz mostra só uma página neutra da Kazama, sem listar os clientes.

Uso: python montar_site.py            -> cria ../dist
     depois publique a pasta dist (ver LEIA-ME.txt)
"""
import os, shutil

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
DIST = os.path.join(RAIZ, "dist")

PAGINA = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Kazama Studios · Demonstrações</title>
<style>
:root{--bg:#f6f4ef;--fg:#1c1b19;--dim:#6d6a63}
@media(prefers-color-scheme:dark){:root{--bg:#121110;--fg:#efece6;--dim:#9a968e}}
*{margin:0;box-sizing:border-box}
body{min-height:100vh;display:grid;place-items:center;padding:24px 16px;background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif;text-align:center}
h1{font-size:clamp(28px,6vw,44px);letter-spacing:-.02em;line-height:1.1}
p{color:var(--dim);margin-top:12px;max-width:34ch}
</style>
</head>
<body>
<main>
<h1>Kazama Studios</h1>
<p>{texto}</p>
</main>
</body>
</html>
"""

def main():
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    slugs = []
    for nome in sorted(os.listdir(RAIZ)):
        pasta = os.path.join(RAIZ, nome)
        if nome.startswith((".", "_")) or nome == "dist" or not os.path.isfile(os.path.join(pasta, "index.html")):
            continue
        shutil.copytree(pasta, os.path.join(DIST, nome), ignore=shutil.ignore_patterns(".*"))
        slugs.append(nome)
    open(os.path.join(DIST, "index.html"), "w", encoding="utf-8").write(
        PAGINA.replace("{texto}", "Ambiente de demonstração de sites. Abra o link que enviamos pra você."))
    open(os.path.join(DIST, "404.html"), "w", encoding="utf-8").write(
        PAGINA.replace("{texto}", "Página não encontrada. Confira o link que enviamos pra você."))
    # demos não devem aparecer no Google
    open(os.path.join(DIST, "robots.txt"), "w", encoding="utf-8").write("User-agent: *\nDisallow: /\n")
    open(os.path.join(DIST, "_headers"), "w", encoding="utf-8").write("/*\n  X-Robots-Tag: noindex, nofollow\n")
    print(f"{len(slugs)} demos em {DIST}:")
    for s in slugs:
        print(f"  /{s}/   /{s}/links/")

if __name__ == "__main__":
    main()
