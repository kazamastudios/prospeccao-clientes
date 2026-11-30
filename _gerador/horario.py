"""Seção "Horário": status em destaque, dias com o mesmo horário agrupados e o dia de hoje marcado.
Usado pelo gerar_premium.py. Rodando direto, reescreve a seção nas demos já geradas:
    python horario.py  (na pasta _gerador)
"""
import html, json, os, re

DIAS = ["Domingo", "Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado"]
ORDEM = [1, 2, 3, 4, 5, 6, 0]

CSS = (".hz{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:clamp(30px,6vw,90px);align-items:center}"
       ".hz .status{display:grid;grid-template-columns:auto 1fr;column-gap:16px;row-gap:8px;align-items:center;padding:0;border:0;border-radius:0;margin:22px 0 0;font-size:inherit}"
       ".hz .status i{width:14px;height:14px}"
       ".hz .status span{font-family:var(--serif);font-size:clamp(40px,5.2vw,76px);line-height:1;letter-spacing:-.01em}"
       ".hz .status small{grid-column:2;font-size:17px;color:var(--bone-dim)}"
       ".hz-txt{margin-top:26px;font-size:15px;color:var(--bone-dim);max-width:46ch;line-height:1.55}"
       ".hz-card{border:1px solid rgba(var(--fgr),.12);border-radius:22px;padding:6px 26px;background:rgba(var(--fgr),.03)}"
       ".hz-card .hours li{align-items:center;gap:16px;padding:20px 0}.hz-card .hours li:last-child{border-bottom:0}"
       ".hz-card .hours li span:first-child{display:flex;align-items:center;gap:10px}"
       ".hz-card .hours li .hj{font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;padding:4px 9px;border-radius:999px;background:var(--brass);color:var(--onac)!important}"
       "@media(max-width:820px){.hz{grid-template-columns:1fr;gap:28px}.hz-card{padding:4px 18px}.hz-card .hours li{padding:16px 0;font-size:16px}}")

JS = ("<script>(function(){"
      "var st=document.getElementById('status'),s=st&&st.querySelector('span');"
      "if(s&&s.textContent.indexOf(' · ')>0){var p=s.textContent.split(' · ');s.textContent=p[0];var m=document.createElement('small');m.textContent=p.slice(1).join(' · ');st.appendChild(m);}"
      "var d=new Date(new Date().toLocaleString('en-US',{timeZone:'America/Fortaleza'})).getDay();"
      "document.querySelectorAll('#hours li[data-days]').forEach(function(li){if((','+li.dataset.days+',').indexOf(','+d+',')>-1){li.classList.add('today');"
      "var b=document.createElement('span');b.className='hj';b.textContent='hoje';li.firstChild.appendChild(b);}});"
      "})();</script>")

def _fh(x):
    x = x % 24 if x != 24 else 24
    h = int(x); m = round((x - h) * 60)
    if h == 24: return "0h"
    return f"{h}h" + (f"{m:02d}" if m else "")

def linha(iv):
    if not iv: return "Fechado"
    if iv == [[0, 24]]: return "24 horas"
    return " / ".join(f"{_fh(a)} – {_fh(b)}" for a, b in iv)

def grupos(H):
    """H: {dia(int): [[abre, fecha], ...]} -> [(rótulo, horário, [dias])] juntando dias seguidos iguais."""
    out = []
    for d in ORDEM:
        txt = linha(H.get(d, []))
        if out and out[-1][1] == txt: out[-1][2].append(d)
        else: out.append([None, txt, [d]])
    for g in out:
        ds = g[2]
        g[0] = DIAS[ds[0]] if len(ds) == 1 else (f"{DIAS[ds[0]]} e {DIAS[ds[1]].lower()}" if len(ds) == 2 else f"{DIAS[ds[0]]} a {DIAS[ds[-1]].lower()}")
        if len(ds) == 7: g[0] = "Todos os dias"
    return out

def linhas_html(H):
    if not H: return "<li><span>Horário</span><span>Consulte pelo WhatsApp</span></li>"
    return "".join(f'<li data-days="{",".join(map(str, ds))}"><span>{html.escape(r)}</span><span>{html.escape(t)}</span></li>' for r, t, ds in grupos(H))

def secao(H, tel_fmt, wa_href, wa_svg, cta, tel_href):
    E = html.escape
    return f"""<section id="horario">
  <div class="hz">
    <div class="hz-l">
      <div class="label">06 <b>Horário</b></div>
      <div class="status" id="status"><i></i><span>Verificando horário…</span></div>
      <p class="hz-txt">Quer confirmar um horário ou tirar uma dúvida? Fale com a gente pelo WhatsApp {E(tel_fmt)}.</p>
      <div class="cta-row">
        <a class="btn solid" href="{wa_href}" target="_blank" rel="noopener">{wa_svg}{cta}</a>
        <a class="btn line" href="{tel_href}">Ligar</a>
      </div>
    </div>
    <div class="hz-card rv"><ul class="hours" id="hours">{linhas_html(H)}</ul></div>
  </div>
</section>"""

if __name__ == "__main__":
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for d in sorted(os.listdir(raiz)):
        f = os.path.join(raiz, d, "index.html")
        if d.startswith((".", "_")) or d == "dist" or not os.path.exists(f): continue
        s = open(f, encoding="utf-8").read()
        if 'class="hz"' in s: print("já feito", d); continue
        sec = re.search(r'<section id="horario">.*?</section>', s, re.S).group(0)
        H = {int(k): v for k, v in json.loads(re.search(r"var H=(\{.*?\});", s).group(1)).items()}
        btn = re.search(r'<a class="btn solid" href="([^"]+)"[^>]*>(<svg.*?</svg>)([^<]*)</a>', sec, re.S)
        tel_fmt = re.search(r"WhatsApp ([^<]+?)</small>", sec).group(1)
        tel_href = re.search(r'href="(tel:[^"]+)"', sec).group(1)
        s = s.replace(sec, secao(H, html.unescape(tel_fmt), btn.group(1), btn.group(2), btn.group(3), tel_href))
        s = s.replace("</style>", CSS + "</style>", 1).replace("</body>", JS + "\n</body>", 1)
        open(f, "w", encoding="utf-8").write(s)
        print("ok", d, [(r, t) for r, t, _ in grupos(H)])
