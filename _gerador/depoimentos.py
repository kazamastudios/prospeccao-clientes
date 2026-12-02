"""Mural de depoimentos na seção 03 "Em números": até 3 avaliações reais do Google.

Dados em _gerador/depoimentos.json, chave = últimos 8 dígitos do telefone:
    {"87989047": [{"nome": "Carlos M.", "texto": "texto exato da avaliação", "data": "há 2 meses", "estrelas": 5}, ...]}
- Só entram avaliações de 5 estrelas (se "estrelas" vier preenchido) e com texto.
- Nome sai como primeiro nome + inicial ("Carlos Mendes" -> "Carlos M.").
- Texto longo é cortado em ~200 caracteres, no fim de uma palavra, com "…". Nunca inventar texto.
- Sem depoimento cadastrado, o mural não aparece.

O gerar_premium.py usa mural() e MURAL_CSS. Para as demos já geradas:
    python _gerador/depoimentos.py            -> aplica em todas as demos da raiz
    python _gerador/depoimentos.py chic-pet   -> só nas pastas indicadas
Não precisa de img/ e pode rodar quantas vezes quiser (troca o mural, não duplica; tira se a chave sumir do json).
"""
import html, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
ARQ = os.path.join(AQUI, "depoimentos.json")
LIMITE = 200
INI, FIM = "<!--mural-->", "<!--/mural-->"

MURAL_CSS = (
    ".mural{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:34px}"
    ".mural.n1{grid-template-columns:minmax(0,640px)}.mural.n2{grid-template-columns:repeat(2,1fr)}"
    ".dep{margin:0;display:flex;flex-direction:column;gap:14px;padding:26px 24px;border-radius:20px;border:1px solid rgba(var(--fgr),.14);background:rgba(var(--fgr),.03)}"
    ".dep-st{color:var(--brass);font-size:16px;letter-spacing:3px;line-height:1}"
    ".dep blockquote{margin:0;font-family:var(--serif);font-size:clamp(19px,1.7vw,23px);line-height:1.3;letter-spacing:-.005em;flex:1}"
    ".dep figcaption{font-size:14px;color:var(--bone-dim)}.dep figcaption b{color:inherit;font-weight:700}"
    ".dep figcaption a{color:inherit;text-decoration:none;border-bottom:1px solid rgba(var(--fgr),.25)}.dep figcaption a:hover{color:var(--brass);border-color:var(--brass)}"
    "@media(max-width:820px){.mural,.mural.n2{grid-template-columns:1fr;gap:12px;margin-top:26px}.dep{padding:22px 20px}}"
)


def carregar():
    return json.load(open(ARQ, encoding="utf-8")) if os.path.exists(ARQ) else {}


def _nome(n):
    p = n.replace(".", " ").split()
    if not p: return ""
    return p[0].capitalize() + (f" {p[-1][0].upper()}." if len(p) > 1 else "")


def _trecho(t):
    t = re.sub(r"\s+", " ", t).strip()
    if len(t) <= LIMITE: return t
    cut = t[:LIMITE].rsplit(" ", 1)[0].rstrip(" ,;:.!?-–—")
    return cut + "…"


def validos(lista):
    out = []
    for d in lista or []:
        if d.get("estrelas") not in (None, 5, "5"): continue
        if not (d.get("texto") or "").strip() or not (d.get("nome") or "").strip(): continue
        out.append(d)
    return out[:3]


def mural(lista, maps_attr):
    """HTML do mural (já com os marcadores) ou "" se não houver depoimento. maps_attr já escapado."""
    deps = validos(lista)
    if not deps: return ""
    E = html.escape
    figs = "".join(
        f'<figure class="dep rv"><div class="dep-st" aria-label="5 estrelas">★★★★★</div>'
        f'<blockquote>“{E(_trecho(d["texto"]))}”</blockquote>'
        f'<figcaption><b>{E(_nome(d["nome"]))}</b>{(" · " + E(d["data"])) if d.get("data") else ""} · '
        f'<a href="{maps_attr}" target="_blank" rel="noopener">no Google</a></figcaption></figure>'
        for d in deps)
    return f'{INI}<div class="mural n{len(deps)}">{figs}</div>{FIM}'


# ---------------------------------------------------------------- aplicar nas demos já geradas
def _maps(pasta, s):
    lk = os.path.join(pasta, "links", "index.html")
    if os.path.exists(lk):
        m = re.search(r'"maps":\s*("(?:[^"\\]|\\.)*")', open(lk, encoding="utf-8").read())
        if m: return html.escape(json.loads(m.group(1)), quote=True)
    m = re.search(r'<p class="gl-rev rv"><a href="([^"]+)"', s)
    return m.group(1) if m else None


def aplicar(pasta, dados):
    """Devolve 'pôs', 'tirou', 'igual' ou um aviso."""
    f = os.path.join(pasta, "index.html")
    s = open(f, encoding="utf-8").read()
    m = re.search(r"https://wa\.me/(\d+)", s)
    if not m: return "sem WhatsApp"
    key = m.group(1)[-8:]
    novo = ""
    if validos(dados.get(key)):
        maps = _maps(pasta, s)
        if not maps: return "sem link do Maps"
        novo = mural(dados[key], maps)
    s2 = re.sub(re.escape(INI) + ".*?" + re.escape(FIM) + r"\n? *", "", s, flags=re.S)
    if novo:
        alvo = '<p class="gl-rev rv">'
        if alvo not in s2: return "sem a seção 03 nova (rode trocar_secao_insta.py antes)"
        s2 = s2.replace(alvo, novo + "\n  " + alvo, 1)
        if ".mural{" not in s2: s2 = s2.replace("</style>", MURAL_CSS + "</style>", 1)
    else:
        s2 = s2.replace(MURAL_CSS, "")
    if s2 == s: return "igual"
    open(f, "w", encoding="utf-8").write(s2)
    return "pôs" if novo else "tirou"


if __name__ == "__main__":
    dados = carregar()
    pastas = sys.argv[1:] or sorted(d for d in os.listdir(RAIZ)
                                    if not d.startswith(("_", ".")) and os.path.isfile(os.path.join(RAIZ, d, "index.html")))
    cont = {}
    for p in pastas:
        r = aplicar(os.path.join(RAIZ, p), dados)
        cont[r] = cont.get(r, 0) + 1
        if r not in ("igual",): print(f"{p}: {r}")
    print(cont)
