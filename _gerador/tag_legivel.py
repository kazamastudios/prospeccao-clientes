"""Deixa legível a tag do topo (.eyebrow, ex.: "BARBEARIA · MESSEJANA · FORTALEZA") sobre a foto do hero.

Pílula com fundo da cor da página (82%) e desfoque, texto na cor principal, peso 600, 13-14px.
Contraste do texto >= 4,5:1 sobre qualquer foto, no tema claro e no escuro. A linha decorativa continua.
O base.css já vem com o estilo novo; este script aplica nas demos já geradas.

Uso: python _gerador/tag_legivel.py           -> todas as demos da raiz
     python _gerador/tag_legivel.py jhonpet   -> só as pastas indicadas
No celular (até 560px) a cidade some da tag (todas são de Fortaleza), pra caber numa linha:
o último "· cidade" ganha class="ec".
Não precisa de img/ e pode rodar quantas vezes quiser.
"""
import os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)

ANTIGO = (".eyebrow{font-size:12px;letter-spacing:.22em;text-transform:uppercase;color:var(--bone-dim);display:flex;gap:14px;align-items:center;flex-wrap:wrap}\n"
          ".eyebrow i{width:36px;height:1px;background:var(--brass);display:inline-block}")
NOVO = (".eyebrow{align-self:flex-start;display:inline-flex;gap:12px;align-items:center;flex-wrap:wrap;max-width:100%;font-size:13px;font-weight:600;letter-spacing:.16em;line-height:1.35;text-transform:uppercase;color:var(--bone);"
        "padding:9px 16px;border-radius:999px;background:var(--ink);background:color-mix(in srgb,var(--ink) 82%,transparent);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border:1px solid rgba(var(--fgr),.14)}\n"
        ".eyebrow i{width:28px;height:2px;border-radius:2px;background:var(--brass);display:inline-block}.eyebrow span{color:var(--brass)}\n"
        "@media(min-width:900px){.eyebrow{font-size:14px}}@media(max-width:560px){.eyebrow{gap:8px;letter-spacing:.1em;padding:8px 13px;border-radius:16px}.eyebrow i{width:18px}.eyebrow .ec{display:none}}")

MARCA = re.compile(r'(<div class="eyebrow"><i></i>[^<]*<span>·</span>[^<]*)<span>·</span>([^<]*)</div>')


def aplicar(pasta):
    f = os.path.join(pasta, "index.html")
    s = open(f, encoding="utf-8").read()
    s2 = s.replace(ANTIGO, NOVO, 1)
    if NOVO not in s2: return "estilo antigo não encontrado"
    s2 = MARCA.sub(r'\1<span class="ec">·</span><span class="ec">\2</span></div>', s2, count=1)
    if s2 == s: return "igual"
    open(f, "w", encoding="utf-8").write(s2)
    return "alterada"


if __name__ == "__main__":
    pastas = sys.argv[1:] or sorted(d for d in os.listdir(RAIZ)
                                    if not d.startswith(("_", ".")) and os.path.isfile(os.path.join(RAIZ, d, "index.html")))
    cont = {}
    for p in pastas:
        r = aplicar(os.path.join(RAIZ, p))
        cont[r] = cont.get(r, 0) + 1
        if r not in ("igual", "alterada"): print(f"{p}: {r}")
    print(cont)
