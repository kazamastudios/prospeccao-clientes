"""Prévia do app de agendamento: cria <demo>/agendar/index.html e liga os botões no site e na página de links.

Usa o visual da página de links (mesmas cores e fontes) e os dados que já estão no site
(serviços, horário de funcionamento e WhatsApp). O pedido de horário vai pronto pro WhatsApp.

    python agenda.py pasta1 pasta2 ...   (caminhos das demos)
O gerar_premium.py chama montar(pasta) para os nichos com hora marcada.
"""
import html, json, os, re, sys

NICHOS_AGENDA = {"barber", "nail", "estetica", "cilios", "pet", "vet"}

CAL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="m9 15 2 2 4-4"/></svg>'

CSS = """
.ag{width:100%;margin-top:28px;display:flex;flex-direction:column;gap:14px}
.ag-step{border:1px solid rgba(var(--fgr),.12);background:rgba(var(--fgr),.04);border-radius:20px;padding:18px}
.ag-step h2{font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--dim);margin-bottom:12px;display:flex;gap:8px;align-items:center}
.ag-step h2 b{display:inline-grid;place-items:center;width:22px;height:22px;border-radius:50%;background:var(--brass);color:var(--onac);font-size:12px;letter-spacing:0}
.ag-step.off{opacity:.45;pointer-events:none}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip-b{font:inherit;font-size:14px;color:inherit;background:rgba(var(--fgr),.06);border:1px solid rgba(var(--fgr),.16);border-radius:999px;padding:9px 14px;cursor:pointer;transition:background .25s,border-color .25s}
.chip-b:hover{border-color:rgba(var(--fgr),.35)}
.chip-b.on{background:var(--brass);border-color:var(--brass);color:var(--onac);font-weight:600}
.days{display:flex;gap:8px;overflow-x:auto;padding-bottom:4px;scrollbar-width:thin}
.day{flex:none;width:62px;padding:10px 0;text-align:center;font:inherit;color:inherit;background:rgba(var(--fgr),.06);border:1px solid rgba(var(--fgr),.16);border-radius:14px;cursor:pointer}
.day small{display:block;font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:var(--dim)}
.day b{display:block;font-size:18px;margin-top:2px}
.day.on{background:var(--brass);border-color:var(--brass);color:var(--onac)}.day.on small{color:var(--onac);opacity:.8}
.day:disabled{opacity:.35;cursor:not-allowed;text-decoration:line-through}
.times{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.times .chip-b{border-radius:12px;padding:10px 0;text-align:center}
.ag-empty{font-size:14px;color:var(--dim)}
.ag-step input,.ag-step textarea{width:100%;font:inherit;font-size:15px;color:inherit;background:rgba(var(--fgr),.06);border:1px solid rgba(var(--fgr),.18);border-radius:12px;padding:12px 14px;outline:none}
.ag-step input:focus,.ag-step textarea:focus{border-color:var(--brass)}
.ag-step textarea{margin-top:8px;min-height:70px;resize:vertical}
.ag-sum{font-size:14px;line-height:1.6;color:var(--dim);margin:2px 4px}
.ag-sum b{color:var(--bone)}
.ag-go{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;font:inherit;font-size:16px;font-weight:700;padding:16px;border-radius:18px;border:0;background:var(--brass);color:var(--onac);cursor:pointer;transition:filter .3s,opacity .3s}
.ag-go svg{width:20px;height:20px}
.ag-go:disabled{opacity:.4;cursor:not-allowed}
.ag-note{font-size:12.5px;line-height:1.5;color:var(--dim);text-align:center;margin-top:4px}
.ag-back{display:inline-block;margin-top:22px;font-size:13px;color:var(--dim);text-decoration:underline;text-underline-offset:3px}
"""

JS = r"""
(function(){
var D=__DADOS__;
var NOMES=['dom','seg','ter','qua','qui','sex','sáb'];
var st={s:null,d:null,t:null};
function $(id){return document.getElementById(id)}
function agoraFor(){return new Date(new Date().toLocaleString('en-US',{timeZone:'America/Fortaleza'}))}
function fh(x){var h=Math.floor(x),m=Math.round((x-h)*60);return h+'h'+(m?String(m).padStart(2,'0'):'')}
// serviços
var sv=$('sv');D.servicos.forEach(function(n){var b=document.createElement('button');b.type='button';b.className='chip-b';b.textContent=n;
 b.onclick=function(){st.s=n;[].forEach.call(sv.children,function(x){x.classList.toggle('on',x===b)});$('st2').classList.remove('off');atualiza()};sv.appendChild(b)});
// dias
function horarios(dow){var iv=D.H[String(dow)]||[];var out=[];iv.forEach(function(r){var a=r[0],b=Math.min(r[1],24);if(a===0&&b===24){a=8;b=20}
 for(var x=Math.ceil(a*2)/2;x+D.passo<=b+1e-9;x+=D.passo)out.push(x)});return out}
var now=agoraFor(),dias=$('dias');
for(var i=0;i<14;i++){(function(i){var dt=new Date(now.getFullYear(),now.getMonth(),now.getDate()+i);var dow=dt.getDay();
 var hs=horarios(dow).filter(function(x){return i>0||x>now.getHours()+now.getMinutes()/60+0.5});
 var b=document.createElement('button');b.type='button';b.className='day';b.disabled=!hs.length;
 b.innerHTML='<small>'+(i===0?'hoje':i===1?'amanhã':NOMES[dow])+'</small><b>'+String(dt.getDate()).padStart(2,'0')+'</b><small>'+String(dt.getMonth()+1).padStart(2,'0')+'</small>';
 b.title=hs.length?'':'Fechado';
 b.onclick=function(){st.d={dt:dt,dow:dow,hs:hs};st.t=null;[].forEach.call(dias.children,function(x){x.classList.toggle('on',x===b)});mostraHoras();$('st3').classList.remove('off');atualiza()};
 dias.appendChild(b)})(i)}
function mostraHoras(){var g=$('horas');g.innerHTML='';if(!st.d.hs.length){g.innerHTML='<p class="ag-empty">Sem horários nesse dia.</p>';return}
 st.d.hs.forEach(function(x){var b=document.createElement('button');b.type='button';b.className='chip-b';b.textContent=fh(x);
 b.onclick=function(){st.t=x;[].forEach.call(g.children,function(y){y.classList.toggle('on',y===b)});$('st4').classList.remove('off');atualiza()};g.appendChild(b)})}
$('nome').addEventListener('input',atualiza);
function dataTxt(){var dt=st.d.dt;return NOMES[st.d.dow]+', '+String(dt.getDate()).padStart(2,'0')+'/'+String(dt.getMonth()+1).padStart(2,'0')}
function atualiza(){var ok=st.s&&st.d&&st.t!==null&&$('nome').value.trim().length>1;$('go').disabled=!ok;
 var p=[];if(st.s)p.push('<b>'+st.s+'</b>');if(st.d)p.push(dataTxt());if(st.t!==null)p.push('às <b>'+fh(st.t)+'</b>');$('sum').innerHTML=p.length?p.join(' · '):'Escolha o serviço, o dia e o horário.'}
$('go').onclick=function(){var obs=$('obs').value.trim();
 var msg='Olá! Vim pelo site e quero agendar:\n• Serviço: '+st.s+'\n• Dia: '+dataTxt()+'\n• Horário: '+fh(st.t)+'\n• Nome: '+$('nome').value.trim()+(obs?'\n• Obs.: '+obs:'')+'\n\nPode confirmar?';
 window.open('https://wa.me/'+D.wa+'?text='+encodeURIComponent(msg),'_blank','noopener')};
atualiza();
})();
"""

LINKS_JS = ("<script>(function(){var ul=document.getElementById('list');if(!ul||document.getElementById('lk-ag'))return;"
            "var li=document.createElement('li');li.id='lk-ag';li.style.animationDelay='.14s';"
            "li.innerHTML='<a class=\"lk\" href=\"../agendar/\"><span class=\"ic\">" + CAL.replace('"', '\\"') + "</span><span class=\"tx\"><b>Agendar online</b><small>Escolha o dia e o horário</small></span><span class=\"go\">→</span></a>';"
            "var f=ul.children[0];f&&f.nextSibling?ul.insertBefore(li,f.nextSibling):ul.appendChild(li);})();</script>")

def _dados(pasta):
    s = open(os.path.join(pasta, "index.html"), encoding="utf-8").read()
    H = json.loads(re.search(r"var H=(\{.*?\});", s).group(1))
    wa = re.search(r"https://wa\.me/(\d+)", s).group(1)
    nome = html.unescape(re.search(r'<h1 class="mega" aria-label="([^"]+)"', s).group(1))
    servicos = [html.unescape(re.sub(r"<[^>]+>", "", t)) for t in re.findall(r'<a class="sc rv"[^>]*>.*?<h3>(.*?)</h3>', s, re.S)]
    if not servicos:
        m = re.search(r"var services=(\[.*?\]);", s)
        servicos = [x[0] for x in json.loads(m.group(1))] if m else []
    # serviços que não são marcáveis (entrega, rações, ambiente...) ficam de fora
    # (cards marcados como destaque no cards.json têm a classe "sc rv dz" e já não entram acima)
    fora = re.compile(r"ração|rações|entrega|táxi|acessório|aberto|espaço com|curso|delivery|unidade|desde \d|sinuca|lounge|"
                      r"ambiente|equipe|hora marcada|fliperama|^n[ao] |^o espaço|bar e café|grupo vip", re.I)
    servicos = [x for x in servicos if not fora.search(x)] or servicos
    return s, H, wa, nome, servicos

def montar(pasta, passo=0.5):
    s, H, wa, nome, servicos = _dados(pasta)
    lk_path = os.path.join(pasta, "links", "index.html")
    lk = open(lk_path, encoding="utf-8").read()
    head = re.search(r'(<link rel="preconnect".*?)<style>', lk, re.S).group(1)
    css = re.search(r"<style>(.*?)</style>", lk, re.S).group(1)
    avatar = re.search(r'<div class="avatar">.*?</div></div>', lk, re.S).group(0)
    h1 = re.search(r"<h1>.*?</h1>", lk, re.S).group(0)
    theme = re.search(r'<meta name="theme-color" content="([^"]+)">', lk).group(1)
    E = html.escape
    dados = json.dumps({"servicos": servicos, "H": H, "wa": wa, "passo": passo}, ensure_ascii=False)
    pagina = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Agendar horário · {E(nome)}</title>
<meta name="description" content="Escolha o serviço, o dia e o horário e agende na {E(nome)} pelo WhatsApp.">
<meta name="theme-color" content="{theme}">
{head}<style>{css}{CSS}</style>
</head>
<body>
<div class="ribbon">Modelo de demonstração · Kazama Studios</div>
<main>
  {avatar}
  {h1}
  <p class="sub">Agende seu horário em poucos toques</p>
  <div class="ag">
    <section class="ag-step" id="st1"><h2><b>1</b>Serviço</h2><div class="chips" id="sv"></div></section>
    <section class="ag-step off" id="st2"><h2><b>2</b>Dia</h2><div class="days" id="dias"></div></section>
    <section class="ag-step off" id="st3"><h2><b>3</b>Horário</h2><div class="times" id="horas"></div></section>
    <section class="ag-step off" id="st4"><h2><b>4</b>Seu nome</h2><input id="nome" type="text" autocomplete="name" placeholder="Como podemos te chamar?"><textarea id="obs" placeholder="Observação (opcional)"></textarea></section>
    <p class="ag-sum" id="sum"></p>
    <button class="ag-go" id="go" type="button" disabled>{CAL}Confirmar pelo WhatsApp</button>
    <p class="ag-note">O pedido chega pronto no WhatsApp e a confirmação do horário é feita por lá.</p>
  </div>
  <a class="ag-back" href="../">Voltar para o site</a>
</main>
<script>{JS.replace("__DADOS__", dados)}</script>
</body>
</html>"""
    os.makedirs(os.path.join(pasta, "agendar"), exist_ok=True)
    open(os.path.join(pasta, "agendar", "index.html"), "w", encoding="utf-8").write(pagina)
    # botão no site (seção de horário) e item na página de links
    hz = re.search(r'<section id="horario">.*?</section>', s, re.S)
    if hz and 'href="agendar/"' not in hz.group(0):
        s2 = re.sub(r'(<section id="horario">.*?<div class="cta-row">\s*<a class="btn solid"[^>]*>.*?</a>)', lambda m: m.group(1) + '\n        <a class="btn line" href="agendar/">Agendar online</a>', s, count=1, flags=re.S)
        if s2 != s: open(os.path.join(pasta, "index.html"), "w", encoding="utf-8").write(s2)
    if "lk-ag" not in lk:
        open(lk_path, "w", encoding="utf-8").write(lk.replace("</body>", LINKS_JS + "\n</body>", 1))
    return servicos

if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(p, montar(p))
