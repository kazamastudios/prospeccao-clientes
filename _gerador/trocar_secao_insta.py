"""Troca a seção 04 (No Instagram / O ambiente) pela seção "04 Como funciona" (sem imagem).

Também põe o link "Ver as avaliações no Google" na seção 03 e acerta a faixa do topo.
O gerar_premium.py usa as mesmas funções daqui (secao_como, link_avaliacoes, COMO_CSS).

Uso: python _gerador/trocar_secao_insta.py          -> aplica em todas as demos da raiz
     python _gerador/trocar_secao_insta.py jhonpet  -> só nas pastas indicadas
Não precisa de img/ e pode rodar quantas vezes quiser (não duplica nada).
"""
import html, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)

HORA_MARCADA = ("barber", "nail", "estetica", "cilios", "pet", "vet")
LABEL_NICHO = {"Barbearia": "barber", "Studio de unhas": "nail", "Estética": "estetica", "Cílios e sobrancelhas": "cilios", "Hamburgueria": "burger",
               "Açaí": "acai", "Assistência técnica": "celular", "Oficina mecânica": "oficina",
               "Pet shop": "pet", "Loja pet": "petloja", "Clínica veterinária": "vet"}

COMO_CSS = (
    ".passos{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid rgba(var(--fgr),.14)}"
    ".passo{padding:34px 28px 34px 0;border-right:1px solid rgba(var(--fgr),.14)}.passo+.passo{padding-left:28px}.passo:last-child{border-right:0}"
    ".passo .n{display:block;font-family:var(--serif);font-style:italic;font-weight:400;font-size:clamp(40px,5vw,64px);line-height:1;color:var(--brass)}"
    ".passo h3{font-size:clamp(19px,2vw,24px);line-height:1.15;letter-spacing:-.01em;font-weight:700;margin-top:18px}"
    ".passo p{color:var(--bone-dim);font-size:15px;line-height:1.45;margin-top:8px;max-width:30ch}"
    ".como-cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:36px}"
    "@media(max-width:720px){.passos{grid-template-columns:1fr}"
    ".passo,.passo+.passo{display:grid;grid-template-columns:52px 1fr;column-gap:14px;padding:24px 0;border-right:0;border-bottom:1px solid rgba(var(--fgr),.14)}"
    ".passo:last-child{border-bottom:0}.passo .n{grid-row:span 2;font-size:42px}.passo h3{margin-top:4px}.passo p{margin-top:4px}"
    ".como-cta .btn{width:100%;justify-content:center}}"
    ".gl-rev{margin-top:22px;font-size:14px}"
    ".gl-rev a{color:var(--bone-dim);text-decoration:none;border-bottom:1px solid rgba(var(--fgr),.25);padding-bottom:2px;transition:color .3s,border-color .3s}"
    ".gl-rev a:hover{color:var(--brass);border-color:var(--brass)}"
)


def _passos(nk, agendar):
    if nk in HORA_MARCADA:
        titulo, lead = ("Marcar", "é rapidinho"), "Três passos e o seu horário está pedido."
        if agendar:
            return titulo, lead, [
                ("Escolha o serviço", "Veja os serviços aqui em cima e escolha o que você quer."),
                ("Escolha o dia e o horário", "No agendamento online, direto pelo celular."),
                ("Confirme no WhatsApp", "O pedido chega pronto no WhatsApp e a confirmação é feita por lá."),
            ]
        return titulo, lead, [
            ("Escolha o serviço", "Veja os serviços aqui em cima e escolha o que você quer."),
            ("Chame no WhatsApp", "Mande o serviço e o dia que fica melhor pra você."),
            ("Confirme o horário", "A confirmação do horário é feita por lá mesmo."),
        ]
    if nk == "petloja":
        return ("Pedir", "é rapidinho"), "Da loja pra sua casa em três passos.", [
            ("Escolha os produtos", "Veja aqui em cima o que tem na loja."),
            ("Chame no WhatsApp", "Toque no botão e mande o seu pedido."),
            ("Receba em casa", "A entrega você combina direto no WhatsApp."),
        ]
    if nk in ("burger", "acai"):
        return ("Pedir", "é rapidinho"), "Do cardápio pro WhatsApp em três passos.", [
            ("Escolha no cardápio", "Veja o cardápio aqui em cima e escolha o seu."),
            ("Chame no WhatsApp", "Toque no botão e mande o seu pedido."),
            ("Combine tudo por lá", "Os detalhes do pedido você acerta direto no WhatsApp."),
        ]
    # celular, oficina
    return ("Orçamento", "sem complicação"), "Três passos pra saber quanto fica.", [
        ("Conte o problema", "Diga o que está acontecendo, do seu jeito."),
        ("Mande no WhatsApp", "Toque no botão e mande a mensagem. Se puder, mande uma foto."),
        ("Receba o orçamento", "A resposta com o orçamento chega por lá mesmo."),
    ]


def secao_como(nk, wa_href, wa_svg, cta, agendar, app=None):
    """HTML da seção 04. wa_href já escapado pra atributo; cta já escapado.
    app = {"url", "nome"}: o negócio já usa um app de agendamento; os passos e o botão levam pra ele."""
    (ta, tb), lead, passos = _passos(nk, agendar)
    if app and nk in HORA_MARCADA:
        nm = html.escape(app.get("nome") or "app")
        passos = [("Escolha o serviço", "Veja os serviços aqui em cima e escolha o que você quer."),
                  (f"Agende pelo {nm}", "Dia e horário direto na agenda que a casa já usa."),
                  ("Dúvidas no WhatsApp", "Qualquer coisa, é só chamar no WhatsApp.")]
    lis = "".join(f'<li class="passo rv"><span class="n">{i}</span><h3>{h}</h3><p>{p}</p></li>'
                  for i, (h, p) in enumerate(passos, 1))
    wa = f'<a class="btn {{c}}" href="{wa_href}" target="_blank" rel="noopener">{wa_svg}{{t}}</a>'
    if app and nk in HORA_MARCADA:
        btns = (f'<a class="btn solid" href="{html.escape(app["url"], quote=True)}" target="_blank" rel="noopener">Agendar pelo {html.escape(app.get("nome") or "app")}</a>'
                + wa.format(c="line", t="Falar no WhatsApp"))
    elif nk in HORA_MARCADA and agendar:
        btns = '<a class="btn solid" href="agendar/">Agendar online</a>' + wa.format(c="line", t="Falar no WhatsApp")
    else:
        btns = wa.format(c="solid", t=cta)
    return f"""<section id="como">
  <div class="svc-head">
    <div><div class="label">04 <b>Como funciona</b></div><h2 class="rv">{ta} <em>{tb}</em></h2></div>
    <p class="rv">{lead}</p>
  </div>
  <ol class="passos">{lis}</ol>
  <div class="como-cta rv">{btns}</div>
</section>"""


def link_avaliacoes(maps_attr):
    return f'<p class="gl-rev rv"><a href="{maps_attr}" target="_blank" rel="noopener">Ver as avaliações no Google &#8599;</a></p>'


RIBBON_ANT, RIBBON_NOVO = "fotos do Instagram e Google do negócio", "fotos do Google e do Instagram do negócio"
IG_CSS = re.compile(r"\.igh\{.*?\.igfollow\{width:100%;text-align:center\}\}", re.S)


def nicho_da_pagina(s):
    t = re.search(r"<title>(.*?)</title>", s, re.S)
    if t:
        resto = html.unescape(t.group(1)).split(" · ", 1)[-1]
        lab = resto.split(" em ", 1)[0].strip()
        if lab in LABEL_NICHO: return LABEL_NICHO[lab]
    m = re.search(r'class="eyebrow"><i></i>([^<]+)<', s)
    if m and html.unescape(m.group(1)).strip() in LABEL_NICHO: return LABEL_NICHO[html.unescape(m.group(1)).strip()]
    return None


def maps_da_pasta(pasta, s):
    lk = os.path.join(pasta, "links", "index.html")
    if os.path.exists(lk):
        m = re.search(r'"maps":\s*("(?:[^"\\]|\\.)*")', open(lk, encoding="utf-8").read())
        if m: return html.escape(json.loads(m.group(1)), quote=True)
    m = re.search(r'<a href="(https://www\.google\.com/maps/search/[^"]+)"[^>]*>Como chegar', s)
    return m.group(1) if m else None


def trocar(pasta):
    """Devolve (alterou, aviso)."""
    f = os.path.join(pasta, "index.html")
    s = orig = open(f, encoding="utf-8").read()
    nk = nicho_da_pagina(s)
    if not nk: return False, "nicho não identificado"
    agendar = os.path.exists(os.path.join(pasta, "agendar", "index.html"))
    avisos = []
    # 1) seção 04
    if '<section id="insta">' in s:
        m = re.search(r'<a class="btn solid" href="([^"]+)" target="_blank" rel="noopener">(<svg.*?</svg>)([^<]*)</a>', s, re.S)
        if not m: return False, "botão de WhatsApp não encontrado"
        nova = secao_como(nk, m.group(1), m.group(2), m.group(3), agendar)
        s = re.sub(r'<section id="insta">.*?</section>', lambda _: nova, s, count=1, flags=re.S)
    elif '<section id="como">' not in s:
        avisos.append("sem seção 04")
    # 2) CSS
    s = IG_CSS.sub("", s, count=1)
    if ".passos{" not in s:
        s = s.replace("</style>", COMO_CSS + "</style>", 1)
    # 3) link das avaliações na seção 03
    if 'class="gl-rev' not in s:
        maps = maps_da_pasta(pasta, s)
        i = s.find("03 <b>Em números</b>")
        if maps and i >= 0:
            j = s.find("</section>", i)
            s = s[:j] + "  " + link_avaliacoes(maps) + "\n" + s[j:]
        else:
            avisos.append("link do Maps não encontrado")
    # 4) faixa do topo
    s = s.replace(RIBBON_ANT, RIBBON_NOVO)
    # 5) título antigo da seção 04: "é" também no itálico
    for v in ("Marcar", "Pedir"):
        s = s.replace(f'{v} é <em>rapidinho</em>', f'{v} <em>é rapidinho</em>')
    if s != orig:
        open(f, "w", encoding="utf-8", newline="").write(s)
    return s != orig, "; ".join(avisos)


def pastas_demo():
    for n in sorted(os.listdir(RAIZ)):
        p = os.path.join(RAIZ, n)
        if n.startswith((".", "_")) or not os.path.isdir(p): continue
        if os.path.exists(os.path.join(p, "index.html")) and os.path.isdir(os.path.join(p, "links")):
            yield p


if __name__ == "__main__":
    alvo = [os.path.join(RAIZ, a.strip("/\\")) for a in sys.argv[1:]] or list(pastas_demo())
    n = 0
    for p in alvo:
        ok, aviso = trocar(p)
        n += ok
        print(f"{'alterada' if ok else 'igual   '}  {os.path.basename(p)}  {nicho_da_pagina(open(os.path.join(p, 'index.html'), encoding='utf-8').read())}{'  agendar/' if os.path.isdir(os.path.join(p, 'agendar')) else ''}{'  AVISO: ' + aviso if aviso else ''}")
    print(f"\n{n} de {len(alvo)} demos alteradas.")
