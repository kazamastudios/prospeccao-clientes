"""Gera o site premium (index.html) + página de links (links/index.html, aberta em <slug>/links) de cada negócio.
Uso: python3 gerar_premium.py places.json saida/ [digitos8,digitos8,...]
"""
import json, re, sys, os, html, urllib.parse, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import horario as HZ
import agenda as AG
import trocar_secao_insta as TS
import depoimentos as DP

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE_CSS = open(os.path.join(AQUI, "base.css"), encoding="utf-8").read()
LINKS_CSS = open(os.path.join(AQUI, "links.css"), encoding="utf-8").read()
E = html.escape
CARDS = json.load(open(os.path.join(AQUI, "cards.json"), encoding="utf-8")) if os.path.exists(os.path.join(AQUI, "cards.json")) else {}
IMGROOT = os.path.join(os.path.dirname(AQUI), "img")
import shutil
MIDIA = json.load(open(os.path.join(AQUI, "midia.json"), encoding="utf-8")) if os.path.exists(os.path.join(AQUI, "midia.json")) else {}

# ---------------------------------------------------------------- ícones (traço)
IC = {
 "scissors": '<circle cx="26" cy="74" r="12"/><circle cx="74" cy="74" r="12"/><path d="M34 65 82 10M66 65 18 10"/>',
 "razor": '<path d="M20 70 70 20l10 10-50 50z"/><path d="M70 20l12-4-2 14"/>',
 "comb": '<rect x="18" y="40" width="64" height="18" rx="3"/><path d="M24 58v14M32 58v14M40 58v14M48 58v14M56 58v14M64 58v14M72 58v14"/>',
 "pole": '<rect x="40" y="10" width="20" height="80" rx="10"/><path d="M40 30l20 14M40 50l20 14M40 70l16 11"/>',
 "person": '<circle cx="50" cy="40" r="20"/><path d="M26 86c4-14 14-20 24-20s20 6 24 20"/>',
 "polish": '<rect x="30" y="44" width="40" height="44" rx="8"/><rect x="42" y="16" width="16" height="28" rx="3"/><path d="M38 60h24"/>',
 "nail": '<path d="M34 88V40a16 16 0 0 1 32 0v48"/><path d="M40 44a10 10 0 0 1 20 0v14H40z"/>',
 "sparkle": '<path d="M50 12c3 20 8 25 28 28-20 3-25 8-28 28-3-20-8-25-28-28 20-3 25-8 28-28z"/><path d="M78 66c1 7 3 9 10 10-7 1-9 3-10 10-1-7-3-9-10-10 7-1 9-3 10-10z"/>',
 "brush": '<path d="M60 14 86 40 52 74 26 48z"/><path d="M26 48 14 86l38-12"/>',
 "flower": '<circle cx="50" cy="50" r="8"/><path d="M50 42c-8-18 8-30 0-30s8 12 0 30M58 50c18-8 30 8 30 0s-12 8-30 0M50 58c8 18-8 30 0 30s-8-12 0-30M42 50c-18 8-30-8-30 0s12-8 30 0"/>',
 "leaf": '<path d="M20 80C20 40 44 18 84 16c-2 40-24 64-64 64z"/><path d="M20 80 60 40"/>',
 "drop": '<path d="M50 12C36 34 28 48 28 62a22 22 0 0 0 44 0c0-14-8-28-22-50z"/><path d="M40 64a10 10 0 0 0 10 10"/>',
 "face": '<circle cx="50" cy="50" r="34"/><path d="M38 44h.01M62 44h.01M38 62c6 6 18 6 24 0"/>',
 "lotus": '<path d="M50 80c-14-10-20-24-14-44 10 8 14 22 14 44zM50 80c14-10 20-24 14-44-10 8-14 22-14 44z"/><path d="M50 80c-20-2-32-12-36-28 14 0 26 10 36 28zM50 80c20-2 32-12 36-28-14 0-26 10-36 28z"/>',
 "burger": '<path d="M18 46c0-18 14-28 32-28s32 10 32 28z"/><path d="M14 56h72M18 66h64"/><path d="M18 74h64v4a8 8 0 0 1-8 8H26a8 8 0 0 1-8-8z"/>',
 "fries": '<path d="M26 44h48l-8 44H34z"/><path d="M34 44V14M44 44V10M56 44V12M66 44V18"/>',
 "cup": '<path d="M28 30h44l-6 58H34z"/><path d="M24 30h52M56 30l8-20 10 2"/>',
 "flame": '<path d="M50 88c-18 0-28-12-28-28 0-18 18-24 18-46 14 8 20 22 18 34 4-4 6-10 6-14 10 8 14 18 14 26 0 16-10 28-28 28z"/>',
 "bag": '<path d="M22 34h56l-6 54H28z"/><path d="M36 34c0-12 6-20 14-20s14 8 14 20"/>',
 "bowl": '<path d="M14 46h72c0 22-16 38-36 38S14 68 14 46z"/><path d="M30 46c2-10 10-16 20-16s18 6 20 16"/><circle cx="40" cy="34" r="3"/><circle cx="58" cy="32" r="3"/>',
 "spoon": '<ellipse cx="34" cy="30" rx="14" ry="18" transform="rotate(-40 34 30)"/><path d="M44 42 84 86"/>',
 "berry": '<path d="M50 30c-20 0-30 14-26 30 4 18 16 28 26 28s22-10 26-28c4-16-6-30-26-30z"/><path d="M50 30c-6-8-14-10-22-8 6 4 14 6 22 8zm0 0c6-8 14-10 22-8-6 4-14 6-22 8zm0 0V14"/>',
 "phone": '<rect x="30" y="10" width="40" height="80" rx="8"/><path d="M44 18h12M46 80h8"/>',
 "battery": '<rect x="18" y="32" width="58" height="36" rx="6"/><path d="M76 44h6v12h-6M30 44v12M40 44v12M50 44v12"/>',
 "screw": '<path d="M70 14 86 30 52 64 36 48z"/><path d="M36 48 14 86l38-22"/>',
 "chip": '<rect x="28" y="28" width="44" height="44" rx="6"/><rect x="40" y="40" width="20" height="20"/><path d="M38 28v-12M50 28v-12M62 28v-12M38 72v12M50 72v12M62 72v12M28 38h-12M28 50h-12M28 62h-12M72 38h12M72 50h12M72 62h12"/>',
 "shield": '<path d="M50 10 82 22v26c0 20-14 34-32 42-18-8-32-22-32-42V22z"/><path d="M36 50l10 10 20-20"/>',
 "wrench": '<path d="M62 14a20 20 0 0 0-22 28L14 68l18 18 26-26a20 20 0 0 0 28-22l-12 12-14-4-4-14z"/>',
 "gear": '<circle cx="50" cy="50" r="14"/><path d="M50 12v12M50 76v12M12 50h12M76 50h12M23 23l9 9M68 68l9 9M23 77l9-9M68 32l9-9"/><circle cx="50" cy="50" r="28"/>',
 "car": '<path d="M14 64V50l10-18h52l10 18v14z"/><circle cx="30" cy="68" r="8"/><circle cx="70" cy="68" r="8"/><path d="M24 50h52"/>',
 "oil": '<path d="M50 14C38 34 30 46 30 60a20 20 0 0 0 40 0c0-14-8-26-20-46z"/>',
 "gauge": '<path d="M16 70a34 34 0 1 1 68 0"/><path d="M50 70 68 42"/><circle cx="50" cy="70" r="4"/>',
 "paw": '<circle cx="30" cy="40" r="8"/><circle cx="46" cy="26" r="8"/><circle cx="64" cy="28" r="8"/><circle cx="76" cy="44" r="8"/><path d="M52 52c-14 0-26 14-26 24 0 8 8 10 14 8 6-2 18-2 24 0 6 2 14 0 14-8 0-10-12-24-26-24z"/>',
 "bone": '<path d="M28 40a10 10 0 1 1 8-14l28 28a10 10 0 1 1 14 8 10 10 0 1 1-8 14L42 48a10 10 0 1 1-14-8z"/>',
 "heart": '<path d="M50 84S14 62 14 38a18 18 0 0 1 36-6 18 18 0 0 1 36 6c0 24-36 46-36 46z"/>',
 "dog": '<path d="M30 30 18 20v30c0 18 14 34 32 34s32-16 32-34V20L70 30c-6-4-13-6-20-6s-14 2-20 6z"/><path d="M40 50h.01M60 50h.01M46 64h8"/>',
}
def svg(name, sw=1.3, size="100"):
    return f'<svg viewBox="0 0 100 100" fill="none" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{IC[name]}</svg>'

# ---------------------------------------------------------------- nichos
NICHOS = {
 "barber": dict(
   label="Barbearia", schema="BarberShop",
   theme=dict(BG="#0e0d0b", BG2="#171512", FG="#ece6da", DIM="#a9a294", AC="#c9a45c", AC2="#8a2b22", ONAC="#0e0d0b", GRAIN=".07"),
   fonts=("Inter Tight", "wght@400;500;600;700;800", "Instrument Serif", "ital@0;1", 800),
   fx="stripes",
   hero=("Corte clássico, mão firme", "e aquele acabamento que só barbeiro de verdade entrega."),
   manifesto="Aqui o tempo corre diferente. Toalha quente, navalha afiada, conversa boa e <em>nenhuma pressa</em> pra entregar o corte do jeito que você pediu.",
   marquee=["Corte", "degradê", "Barba", "navalha", "Sobrancelha", "pigmentação", "Hidratação", "tradição"],
   svc_title=("Cortes e", "barba"), svc_lead="Toque no serviço e já chame a gente no WhatsApp com ele escolhido.",
   services=[("Corte masculino", "Máquina, tesoura ou degradê, do seu jeito."), ("Barba completa", "Toalha quente, navalha e finalização."),
             ("Corte + barba", "O combo pra sair renovado."), ("Sobrancelha", "Acabamento rápido e alinhado."),
             ("Pigmentação", "Disfarça falhas na barba e no cabelo."), ("Hidratação", "Cabelo e barba tratados de verdade.")],
   price_note="Valores sob consulta pelo WhatsApp.",
   gal=[("scissors", "Feito à mão, um cliente por vez."), ("razor", "Navalha"), ("comb", "Pente"), ("pole", "Tradição"), ("person", "Seu estilo")],
   cta="Agendar meu horário", cta_short="Agendar", verb="agendar", final=("Bora", "marcar?"),
   msg="Olá! Vim pelo site e queria agendar um horário.", msg_svc="Olá! Vim pelo site e queria agendar: {s}.",
   brand_icon="scissors", links_svc=("Serviços e valores", "Corte, barba, sobrancelha e mais"), links_main_sub="Resposta rápida no WhatsApp",
   links_cta="Agendar horário"),
 "nail": dict(
   label="Studio de unhas", schema="NailSalon",
   theme=dict(BG="#f7efe9", BG2="#efe2da", FG="#2b1a1f", DIM="#86707a", AC="#b8476a", AC2="#e9b8c2", ONAC="#fff7f9", GRAIN=".05"),
   fonts=("Manrope", "wght@400;500;600;700;800", "Cormorant Garamond", "ital,wght@0,500;1,500", 800),
   fx="blobs",
   hero=("Unhas que chamam atenção", "feitas com calma, técnica e material de qualidade."),
   manifesto="Aqui cada detalhe importa. Cutícula caprichada, formato do jeito que você pediu e um tempinho só seu, <em>sem pressa</em> e com biossegurança.",
   marquee=["Alongamento", "gel", "Esmaltação", "nail art", "Manutenção", "francesinha", "Spa dos pés", "cuidado"],
   svc_title=("Unhas do", "seu jeito"), svc_lead="Toque no serviço e já chame no WhatsApp com ele escolhido.",
   services=[("Alongamento em gel", "Formato e tamanho do seu jeito."), ("Esmaltação em gel", "Brilho e duração por semanas."),
             ("Manutenção", "Seu alongamento sempre impecável."), ("Manicure e pedicure", "O clássico, muito bem-feito."),
             ("Nail art", "Decorações e francesinhas personalizadas."), ("Spa dos pés", "Hidratação e esfoliação.")],
   price_note="Valores sob consulta pelo WhatsApp.",
   gal=[("nail", "Detalhe é tudo."), ("polish", "Cores"), ("sparkle", "Nail art"), ("brush", "Técnica"), ("flower", "Cuidado")],
   cta="Agendar pelo WhatsApp", cta_short="Agendar", verb="agendar", final=("Bora", "agendar?"),
   msg="Oi! Vim pelo site e queria agendar um horário.", msg_svc="Oi! Vim pelo site e queria agendar: {s}.",
   brand_icon="sparkle", links_svc=("Serviços e valores", "Alongamento, gel, manutenção e mais"), links_main_sub="Resposta rápida no WhatsApp",
   links_cta="Agendar horário"),
 "estetica": dict(
   label="Estética", schema="BeautySalon",
   theme=dict(BG="#f1eee7", BG2="#e7e2d7", FG="#23261f", DIM="#77796f", AC="#6f8360", AC2="#cdbb9a", ONAC="#f7f5ef", GRAIN=".05"),
   fonts=("Manrope", "wght@400;500;600;700;800", "Cormorant Garamond", "ital,wght@0,500;1,500", 700),
   fx="rings",
   hero=("Cuidar de você", "com técnica, carinho e um plano pensado pra sua pele."),
   manifesto="Cada pele tem uma história. Por isso tudo começa com uma <em>avaliação de verdade</em>, pra indicar só o que faz sentido pra você.",
   marquee=["Limpeza de pele", "facial", "Drenagem", "bem-estar", "Sobrancelhas", "autoestima", "Massagem", "cuidado"],
   svc_title=("Cuidados", "pra sua pele"), svc_lead="Toque no procedimento e já chame no WhatsApp pra agendar sua avaliação.",
   services=[("Limpeza de pele", "Pele renovada e sem impurezas."), ("Tratamentos faciais", "Manchas, acne e rejuvenescimento."),
             ("Design de sobrancelhas", "Harmonia para o seu rosto."), ("Massagem modeladora", "Contorno e bem-estar."),
             ("Drenagem linfática", "Alívio e menos inchaço."), ("Avaliação personalizada", "Um plano pensado pra você.")],
   price_note="Valores após avaliação. Fale com a gente no WhatsApp.",
   gal=[("lotus", "Um momento só seu."), ("leaf", "Natural"), ("drop", "Hidratação"), ("face", "Sua pele"), ("sparkle", "Resultado")],
   cta="Agendar avaliação", cta_short="Agendar", verb="agendar", final=("Bora", "se cuidar?"),
   msg="Olá! Vim pelo site e gostaria de agendar uma avaliação.", msg_svc="Olá! Vim pelo site e tenho interesse em: {s}.",
   brand_icon="lotus", links_svc=("Procedimentos", "Faciais, corporais e sobrancelhas"), links_main_sub="Agende sua avaliação no WhatsApp",
   links_cta="Agendar avaliação"),
 "burger": dict(
   label="Hamburgueria", schema="Restaurant",
   theme=dict(BG="#140d08", BG2="#1f150e", FG="#fbeee0", DIM="#b39f8b", AC="#ff7a1a", AC2="#e8b923", ONAC="#140d08", GRAIN=".07"),
   fonts=("Archivo", "wght@400;500;600;700;800;900", "DM Serif Display", "ital@0;1", 900),
   fx="checker",
   hero=("Burger suculento", "na chapa quente e direto pra sua casa, sem taxa de aplicativo."),
   manifesto="Pão macio, carne na chapa e queijo derretendo. Peça direto com a gente no WhatsApp e <em>pague menos</em> do que no app.",
   marquee=["Smash", "na chapa", "Cheddar", "bacon", "Combos", "batata", "Delivery", "sem taxa"],
   svc_title=("O", "cardápio"), svc_lead="Toque no item e o pedido já vai escrito pro nosso WhatsApp.",
   services=[("Smash clássico", "Pão, carne smash, queijo e molho da casa."), ("Duplo bacon", "Duas carnes, cheddar e muito bacon."),
             ("Frango crocante", "Empanado na hora, alface e maionese."), ("Combos", "Burger, batata e refri com preço especial."),
             ("Batata frita", "Sequinha, com ou sem cheddar."), ("Bebidas", "Refris, sucos e milk-shakes.")],
   price_note="Cardápio ilustrativo. Preços e sabores reais pelo WhatsApp.",
   gal=[("burger", "Feito na hora, todo dia."), ("fries", "Batata"), ("flame", "Na chapa"), ("cup", "Bebidas"), ("bag", "Delivery")],
   cta="Fazer meu pedido", cta_short="Pedir", verb="pedir", final=("Bateu a", "fome?"),
   msg="Olá! Vim pelo site e queria fazer um pedido.", msg_svc="Olá! Vim pelo site e queria pedir: {s}.",
   brand_icon="burger", links_svc=("Ver cardápio", "Burgers, combos, batatas e bebidas"), links_main_sub="Peça sem taxa de aplicativo",
   links_cta="Fazer pedido"),
 "acai": dict(
   label="Açaí", schema="IceCreamShop",
   theme=dict(BG="#1b0926", BG2="#260f35", FG="#f6eafc", DIM="#b79bc6", AC="#c86bff", AC2="#ff5ea8", ONAC="#1b0926", GRAIN=".06"),
   fonts=("Bricolage Grotesque", "wght@400;500;600;700;800", "Fraunces", "ital,wght@0,500;1,500", 800),
   fx="blobs",
   hero=("Açaí cremoso", "montado do seu jeito e entregue geladinho, sem taxa de aplicativo."),
   manifesto="Açaí de verdade, bem batido e cremoso. Você escolhe o tamanho e os complementos, pede no WhatsApp e <em>pronto</em>.",
   marquee=["Açaí", "cremoso", "Granola", "leite ninho", "Morango", "paçoca", "Barca", "geladinho"],
   svc_title=("O", "cardápio"), svc_lead="Toque no item e o pedido já vai escrito pro nosso WhatsApp.",
   services=[("Açaí no copo", "300 ml, 500 ml ou 700 ml."), ("Monte o seu", "Frutas, granola, leite em pó, paçoca..."),
             ("Barca de açaí", "Pra dividir com a galera."), ("Cremes", "Cupuaçu, ninho e outros sabores."),
             ("Adicionais", "Nutella, morango, banana e mais."), ("Delivery", "Entrega no seu bairro.")],
   price_note="Cardápio ilustrativo. Preços e sabores reais pelo WhatsApp.",
   gal=[("bowl", "Do jeitinho que você gosta."), ("spoon", "Cremoso"), ("berry", "Frutas"), ("cup", "No copo"), ("bag", "Delivery")],
   cta="Pedir meu açaí", cta_short="Pedir", verb="pedir", final=("Bora de", "açaí?"),
   msg="Oi! Vim pelo site e queria pedir um açaí.", msg_svc="Oi! Vim pelo site e queria pedir: {s}.",
   brand_icon="bowl", links_svc=("Ver cardápio", "Copos, barcas, cremes e adicionais"), links_main_sub="Peça sem taxa de aplicativo",
   links_cta="Fazer pedido"),
 "celular": dict(
   label="Assistência técnica", schema="ElectronicsStore",
   theme=dict(BG="#07090f", BG2="#0e1320", FG="#e8eef6", DIM="#8592a6", AC="#2de2e6", AC2="#5b6cff", ONAC="#07090f", GRAIN=".05"),
   fonts=("Space Grotesk", "wght@400;500;600;700", "Instrument Serif", "ital@0;1", 700),
   fx="grid",
   hero=("Celular consertado", "rápido, com peça de qualidade e garantia no serviço."),
   manifesto="Celular parado é dia parado. Por isso o orçamento sai <em>na hora</em> pelo WhatsApp e você sabe o valor antes de qualquer conserto.",
   marquee=["Tela", "iPhone", "Bateria", "Samsung", "Conector", "Xiaomi", "Garantia", "Motorola"],
   svc_title=("O que a gente", "resolve"), svc_lead="Toque no serviço e peça o orçamento no WhatsApp com ele escolhido.",
   services=[("Troca de tela", "iPhone, Samsung, Xiaomi, Motorola e mais."), ("Troca de bateria", "Seu celular durando o dia todo de novo."),
             ("Conector de carga", "Voltou a carregar direitinho."), ("Câmera e áudio", "Reparo de câmeras, microfone e alto-falante."),
             ("Software", "Atualização, backup e configuração."), ("Películas e capas", "Proteção pro seu aparelho.")],
   price_note="Orçamento grátis pelo WhatsApp.",
   gal=[("phone", "Seu aparelho em boas mãos."), ("battery", "Bateria"), ("chip", "Placa"), ("screw", "Reparo"), ("shield", "Garantia")],
   cta="Pedir orçamento", cta_short="Orçamento", verb="orçar", final=("Bora", "resolver?"),
   msg="Olá! Vim pelo site e queria um orçamento para meu celular.", msg_svc="Olá! Vim pelo site e queria orçamento de: {s}. Meu aparelho é: ",
   brand_icon="phone", links_svc=("Serviços", "Tela, bateria, conector e mais"), links_main_sub="Orçamento na hora pelo WhatsApp",
   links_cta="Pedir orçamento"),
 "oficina": dict(
   label="Oficina mecânica", schema="AutoRepair",
   theme=dict(BG="#121315", BG2="#1b1d20", FG="#eceae6", DIM="#9a9893", AC="#ff4d2e", AC2="#f2b705", ONAC="#121315", GRAIN=".06"),
   fonts=("Archivo", "wght@400;500;600;700;800;900", "Instrument Serif", "ital@0;1", 900),
   fx="hazard",
   hero=("Mecânica de confiança", "diagnóstico honesto e orçamento antes de qualquer serviço."),
   manifesto="Carro é coisa séria. Aqui você recebe o <em>diagnóstico claro</em>, o orçamento antes de começar e o serviço bem-feito, sem enrolação.",
   marquee=["Revisão", "óleo", "Freios", "suspensão", "Injeção", "scanner", "Ar-condicionado", "confiança"],
   svc_title=("Seu carro", "em dia"), svc_lead="Toque no serviço e peça o orçamento no WhatsApp com ele escolhido.",
   services=[("Revisão completa", "Seu carro em dia e seguro."), ("Troca de óleo e filtros", "O óleo certo pro seu motor."),
             ("Freios", "Pastilhas, discos e fluido."), ("Suspensão", "Amortecedores, buchas e alinhamento."),
             ("Injeção eletrônica", "Diagnóstico com scanner."), ("Ar-condicionado", "Higienização e recarga.")],
   price_note="Orçamento sem compromisso pelo WhatsApp.",
   gal=[("car", "Seu carro em boas mãos."), ("wrench", "Mecânica"), ("gear", "Motor"), ("oil", "Óleo"), ("gauge", "Diagnóstico")],
   cta="Pedir orçamento", cta_short="Orçamento", verb="orçar", final=("Bora", "revisar?"),
   msg="Olá! Vim pelo site e queria um orçamento para meu carro.", msg_svc="Olá! Vim pelo site e queria orçamento de: {s}. Meu carro é: ",
   brand_icon="wrench", links_svc=("Serviços", "Revisão, freios, suspensão e mais"), links_main_sub="Orçamento sem compromisso",
   links_cta="Pedir orçamento"),
 "pet": dict(
   label="Pet shop", schema="PetStore",
   theme=dict(BG="#fbf6ec", BG2="#f2ead9", FG="#1f2a22", DIM="#6f7a70", AC="#2f7d4f", AC2="#f2a541", ONAC="#fbf6ec", GRAIN=".05"),
   fonts=("Bricolage Grotesque", "wght@400;500;600;700;800", "Fraunces", "ital,wght@0,500;1,500", 800),
   fx="dots",
   hero=("Banho, tosa e carinho", "pro seu melhor amigo voltar pra casa cheiroso e feliz."),
   manifesto="Seu pet é da família, e aqui ele é tratado assim. Profissionais cuidadosos, produtos certos e <em>muito carinho</em> em cada atendimento.",
   marquee=["Banho", "tosa", "Hidratação", "carinho", "Pacotes", "rações", "Petiscos", "família"],
   svc_title=("Tudo pro", "seu pet"), svc_lead="Toque no serviço e agende no WhatsApp com ele escolhido.",
   services=[("Banho", "Produtos próprios para cada pelagem."), ("Tosa", "Higiênica, na máquina ou na tesoura."),
             ("Pacotes mensais", "Mais economia e seu pet sempre cheiroso."), ("Hidratação", "Pelagem macia e brilhante."),
             ("Corte de unhas", "Rápido e sem estresse."), ("Rações e acessórios", "Tudo pro seu pet em um só lugar.")],
   price_note="Valores sob consulta pelo WhatsApp.",
   gal=[("dog", "Tratado como da família."), ("paw", "Banho"), ("scissors", "Tosa"), ("bone", "Petiscos"), ("heart", "Carinho")],
   cta="Agendar banho e tosa", cta_short="Agendar", verb="agendar", final=("Bora", "agendar?"),
   msg="Oi! Vim pelo site e queria agendar banho e tosa.", msg_svc="Oi! Vim pelo site e queria agendar: {s}.",
   brand_icon="paw", links_svc=("Serviços e valores", "Banho, tosa, pacotes e mais"), links_main_sub="Agende pelo WhatsApp",
   links_cta="Agendar banho e tosa"),
 "petloja": dict(  # pet shop só loja + entrega (sem banho e tosa)
   label="Loja pet", schema="PetStore",
   theme=dict(BG="#fbf6ec", BG2="#f2ead9", FG="#1f2a22", DIM="#6f7a70", AC="#2f7d4f", AC2="#f2a541", ONAC="#fbf6ec", GRAIN=".05"),
   fonts=("Bricolage Grotesque", "wght@400;500;600;700;800", "Fraunces", "ital,wght@0,500;1,500", 800),
   fx="dots",
   hero=("Ração, petisco e acessório", "pedidos pelo WhatsApp e entregues na sua casa."),
   manifesto="Seu pet é da família, e a comida dele não pode faltar. Rações, petiscos e acessórios com <em>atendimento de vizinho</em> e entrega em casa.",
   marquee=["Rações", "petiscos", "Acessórios", "entrega", "Gatos", "cães", "Higiene", "família"],
   svc_title=("Tudo pro", "seu pet"), svc_lead="Toque no produto e peça no WhatsApp com ele escolhido.",
   services=[("Rações", "Para cães e gatos, de filhote a adulto."), ("Petiscos", "Variedade pro seu pet."),
             ("Higiene", "Produtos de higiene e saúde."), ("Acessórios", "Coleiras, guias e mais."),
             ("Entrega", "Pediu no WhatsApp, chega em casa."), ("Linha para gatos", "Rações e petiscos pros felinos.")],
   price_note="Preços e estoque pelo WhatsApp.",
   gal=[("dog", "Tudo pro seu pet."), ("paw", "Rações"), ("bone", "Petiscos"), ("heart", "Acessórios"), ("dog", "Entrega")],
   cta="Pedir no WhatsApp", cta_short="Pedir", verb="pedir", final=("Bora", "pedir?"),
   msg="Oi! Vim pelo site e queria fazer um pedido.", msg_svc="Oi! Vim pelo site e queria saber de: {s}.",
   brand_icon="paw", links_svc=("Produtos", "Rações, petiscos e acessórios"), links_main_sub="Peça pelo WhatsApp",
   links_cta="Pedir no WhatsApp"),
 "vet": dict(
   label="Clínica veterinária", schema="VeterinaryCare",
   theme=dict(BG="#f7f3fb", BG2="#ece4f6", FG="#1f1830", DIM="#6f6782", AC="#6d3fc7", AC2="#f5c518", ONAC="#ffffff", GRAIN=".05"),
   fonts=("Bricolage Grotesque", "wght@400;500;600;700;800", "Fraunces", "ital,wght@0,500;1,500", 800),
   fx="dots",
   hero=("Seu pet bem cuidado", "com consulta, vacina e exame perto de casa e preço justo."),
   manifesto="Pet é família. Aqui ele é atendido com <em>carinho e preço justo</em>, da vacina à cirurgia, e o tutor sai sabendo de tudo.",
   marquee=["Consultas", "vacinas", "Exames", "cirurgias", "Banho", "tosa", "Internamento", "carinho"],
   svc_title=("Saúde e", "cuidado"), svc_lead="Toque no serviço e fale com a clínica no WhatsApp com ele escolhido.",
   services=[("Consultas", "Clínico geral para cães e gatos."), ("Vacinação", "Vacinas em dia."), ("Exames", "Sangue, imagem e mais."),
             ("Cirurgias", "Castração e outras cirurgias."), ("Internamento", "Acompanhamento do seu pet."), ("Banho e tosa", "Higiene e bem-estar.")],
   price_note="Valores pelo WhatsApp.",
   gal=[("heart", "Cuidado de verdade."), ("paw", "Consultas"), ("dog", "Cães"), ("bone", "Pet shop"), ("heart", "Carinho")],
   cta="Agendar consulta", cta_short="Agendar", verb="agendar", final=("Seu pet", "agradece"),
   msg="Olá! Vim pelo site e queria agendar uma consulta.", msg_svc="Olá! Vim pelo site e queria saber sobre: {s}.",
   brand_icon="heart", links_svc=("Serviços", "Consultas, vacinas, exames e banho"), links_main_sub="Fale com a clínica no WhatsApp",
   links_cta="Agendar consulta"),
}
# cílios e sobrancelha: visual da estética, textos do segmento (serviços genéricos, ilustrativos)
NICHOS["cilios"] = dict(NICHOS["estetica"],
   label="Cílios e sobrancelhas",
   hero=("Olhar marcante", "com cílios e sobrancelhas feitos com técnica e capricho."),
   manifesto="Cada rosto pede um desenho. Por isso a gente olha com calma e faz <em>o que valoriza o seu olhar</em>, sem exagero.",
   marquee=["Cílios", "olhar", "Sobrancelhas", "design", "Lash lifting", "autoestima", "Henna", "cuidado"],
   svc_title=("Cuidados", "pro seu olhar"), svc_lead="Toque no procedimento e já chame no WhatsApp pra agendar.",
   services=[("Extensão de cílios", "Fio a fio ou volume, do seu jeito."), ("Manutenção de cílios", "Pra manter o olhar sempre em dia."),
             ("Lash lifting", "Curvatura natural nos seus fios."), ("Design de sobrancelhas", "Harmonia para o seu rosto."),
             ("Henna", "Mais cor e preenchimento."), ("Remoção de cílios", "Feita com cuidado, sem agredir os fios.")],
   price_note="Valores pelo WhatsApp.",
   gal=[("sparkle", "Um momento só seu."), ("face", "Olhar"), ("brush", "Design"), ("sparkle", "Cílios"), ("lotus", "Resultado")],
   cta="Agendar horário", final=("Bora", "agendar?"),
   msg="Olá! Vim pelo site e gostaria de agendar um horário.", msg_svc="Olá! Vim pelo site e queria agendar: {s}.",
   links_svc=("Procedimentos", "Cílios e sobrancelhas"), links_main_sub="Agende pelo WhatsApp", links_cta="Agendar horário")


FX = {
 "stripes": ".hero .fx::before{content:'';position:absolute;right:-8vw;top:-10vh;width:46vw;max-width:620px;height:130%;opacity:.13;background:repeating-linear-gradient(-28deg,var(--ox) 0 34px,var(--bone) 34px 68px,#1f3a6b 68px 102px,var(--bone) 102px 136px);-webkit-mask:linear-gradient(90deg,transparent,#000 30%,#000 70%,transparent);mask:linear-gradient(90deg,transparent,#000 30%,#000 70%,transparent);animation:pole 14s linear infinite}",
 "blobs": ".hero .fx::before,.hero .fx::after{content:'';position:absolute;border-radius:50%;filter:blur(60px);opacity:.55;animation:float 14s ease-in-out infinite alternate}.hero .fx::before{width:46vw;height:46vw;max-width:640px;max-height:640px;right:-10vw;top:-8vh;background:var(--ox)}.hero .fx::after{width:30vw;height:30vw;max-width:420px;max-height:420px;right:18vw;top:26vh;background:var(--brass);opacity:.35;animation-duration:18s}@keyframes float{to{transform:translate(-6vw,8vh) scale(1.15)}}",
 "rings": ".hero .fx::before{content:'';position:absolute;right:-14vw;top:-14vh;width:70vw;height:70vw;max-width:900px;max-height:900px;border-radius:50%;opacity:.5;background:repeating-radial-gradient(circle,transparent 0 38px,color-mix(in srgb,var(--brass) 45%,transparent) 38px 39px);-webkit-mask:radial-gradient(circle,#000 30%,transparent 70%);mask:radial-gradient(circle,#000 30%,transparent 70%);animation:breathe 9s ease-in-out infinite alternate}.hero .fx::after{content:'';position:absolute;right:6vw;top:10vh;width:22vw;height:22vw;max-width:300px;max-height:300px;border-radius:50%;background:var(--ox);opacity:.45;filter:blur(30px)}@keyframes breathe{to{transform:scale(1.08) rotate(8deg)}}",
 "checker": ".hero .fx::before{content:'';position:absolute;right:-6vw;top:-10vh;width:48vw;max-width:640px;height:130%;opacity:.12;background:conic-gradient(var(--brass) 25%,transparent 0 50%,var(--brass) 0 75%,transparent 0) 0 0/64px 64px;-webkit-mask:linear-gradient(90deg,transparent,#000 35%,#000 70%,transparent);mask:linear-gradient(90deg,transparent,#000 35%,#000 70%,transparent);transform:rotate(-8deg);animation:slide 20s linear infinite}.hero .fx::after{content:'';position:absolute;right:10vw;bottom:10vh;width:36vw;height:36vw;max-width:480px;max-height:480px;border-radius:50%;background:radial-gradient(circle,color-mix(in srgb,var(--brass) 55%,transparent),transparent 65%);filter:blur(20px)}@keyframes slide{to{background-position:0 640px}}",
 "grid": ".hero .fx::before{content:'';position:absolute;inset:-10% -10% -10% 30%;opacity:.35;background-image:linear-gradient(color-mix(in srgb,var(--brass) 40%,transparent) 1px,transparent 1px),linear-gradient(90deg,color-mix(in srgb,var(--brass) 40%,transparent) 1px,transparent 1px);background-size:56px 56px;-webkit-mask:radial-gradient(circle at 70% 40%,#000,transparent 65%);mask:radial-gradient(circle at 70% 40%,#000,transparent 65%);transform:perspective(800px) rotateX(35deg);transform-origin:top;animation:slide 12s linear infinite}.hero .fx::after{content:'';position:absolute;right:8vw;top:6vh;width:34vw;height:34vw;max-width:460px;max-height:460px;border-radius:50%;background:radial-gradient(circle,color-mix(in srgb,var(--ox) 60%,transparent),transparent 65%);filter:blur(30px)}@keyframes slide{to{background-position:0 560px}}",
 "hazard": ".hero .fx::before{content:'';position:absolute;right:-8vw;top:-10vh;width:44vw;max-width:600px;height:130%;opacity:.1;background:repeating-linear-gradient(-45deg,var(--ox) 0 40px,transparent 40px 80px);-webkit-mask:linear-gradient(90deg,transparent,#000 30%,#000 70%,transparent);mask:linear-gradient(90deg,transparent,#000 30%,#000 70%,transparent);animation:pole 16s linear infinite}.hero .fx::after{content:'';position:absolute;right:12vw;top:14vh;width:30vw;height:30vw;max-width:420px;max-height:420px;border-radius:50%;background:radial-gradient(circle,color-mix(in srgb,var(--brass) 45%,transparent),transparent 65%);filter:blur(24px)}",
 "dots": ".hero .fx::before{content:'';position:absolute;right:-6vw;top:-6vh;width:52vw;max-width:700px;height:120%;opacity:.35;background:radial-gradient(color-mix(in srgb,var(--brass) 60%,transparent) 2px,transparent 2.5px) 0 0/28px 28px;-webkit-mask:radial-gradient(circle at 60% 40%,#000,transparent 70%);mask:radial-gradient(circle at 60% 40%,#000,transparent 70%);animation:slide 30s linear infinite}.hero .fx::after{content:'';position:absolute;right:10vw;top:12vh;width:30vw;height:30vw;max-width:420px;max-height:420px;border-radius:50%;background:var(--ox);opacity:.35;filter:blur(40px)}@keyframes slide{to{background-position:280px 280px}}",
}

# ---------------------------------------------------------------- negócios
NEG = {  # dígitos finais: (nicho, nome completo, curto A, curto B)
 "96589679": ("barber", "Ivan Barbershop", "Ivan", "Barbershop"),
 "97306538": ("barber", "Green Cut Barbearia", "Green", "Cut Barbearia"),
 "98698638": ("barber", "Rocha Barbeiro", "Rocha", "Barbeiro"),
 "87866631": ("barber", "Tok Mágico Salão e Barbearia", "Tok", "Mágico Salão e Barbearia"),
 "99191313": ("barber", "Los Primos Barbeiros", "Los", "Primos Barbeiros"),
 "81235502": ("barber", "Don Soares Barbearia", "Don", "Soares Barbearia"),
 "88888344": ("barber", "Barbearia Landy", "Barbearia", "Landy"),
 "92035518": ("barber", "Lima's Barbearia", "Lima's", "Barbearia"),
 "87979079": ("barber", "Barbearia Holanda", "Barbearia", "Holanda"),
 "99967239": ("barber", "Josef Barbearia", "Josef", "Barbearia"),
 "91955870": ("barber", "Barbearia Navalha Na Ponta Certa", "Barbearia", "Navalha Na Ponta Certa"),
 "86687624": ("pet", "Pet Shop Ricardo", "Pet", "Shop Ricardo"),
 "91233550": ("pet", "Alê Pet's", "Alê", "Pet's"),
 "86218505": ("acai", "Açaí de Primeira", "Açaí", "de Primeira"),
 "85178178": ("nail", "Natalia Martins Nail Design", "Natalia", "Martins Nail Design"),
 "91220676": ("cilios", "VL Cílios", "VL", "Cílios"),
 "97662044": ("celular", "Pronto Cell Celulares", "Pronto", "Cell Celulares"),
 "86574552": ("celular", "Isaac Celulares", "Isaac", "Celulares"),
 "85962345": ("celular", "Caio Cell", "Caio", "Cell"),
 "86277710": ("nail", "Natiele Freitas Concept", "Natiele", "Freitas"),
 # piloto Sul (Curitiba, Florianópolis, Porto Alegre)
 "96901160": ("barber", "Barbearia Dos Santos", "Barbearia", "Dos Santos"),
 "96017218": ("barber", "Santos Barbershop", "Santos", "Barbershop"),
 "91276674": ("barber", "Campeche Barbershop", "Campeche", "Barbershop"),
 "84568286": ("barber", "Barbearia R10", "Barbearia", "R10"),
 "86440569": ("barber", "Barbearia Studiodavelha", "Barbearia", "Studiodavelha"),
 "84749346": ("barber", "Barbearia Roger Costta", "Roger", "Costta"),
 # interior do Sul (SC, RS, PR); os barbeiros usam app de agendamento ("app" no midia.json)
 "99527003": ("barber", "Avante Barbearia", "Avante", "Barbearia"),
 "99200521": ("barber", "Barbearia Amaral's Barber Club", "Amaral's", "Barber Club"),
 "97905800": ("barber", "Baffi Barbiere", "Baffi", "Barbiere"),
 "92524741": ("barber", "Barbearia Do Mafra", "Barbearia", "do Mafra"),
 "80333455": ("barber", "Barbearia Eder Barber", "Eder", "Barber"),
 "99420435": ("barber", "Barbearia Rob", "Barbearia", "Rob"),
 "96617503": ("barber", "Salão Masculino Taylor Jung", "Taylor", "Jung"),
 "99900777": ("barber", "Barbearia Studio G", "Studio", "G"),
 "99840610": ("barber", "Barbearia Paulinho Ribeiro", "Paulinho", "Ribeiro"),
 "99675992": ("barber", "Barbearia Studio7", "Barbearia", "Studio7"),
 "91181984": ("barber", "Primus Barbershop", "Primus", "Barbershop"),
 "96480251": ("estetica", "Simone Estética", "Simone", "Estética"),
 "85346515": ("estetica", "Brena Lemos Sobrancelhas e Micropigmentação", "Brena", "Lemos Sobrancelhas e Micropigmentação"),
 "88877413": ("estetica", "Dela Arte Studio", "Dela", "Arte Studio"),
 "99123645": ("burger", "Madruga's Burguer", "Madruga's", "Burguer"),
 "81096245": ("acai", "Açaí Pamp Messejana", "Açaí", "Pamp Messejana"),
 "88045740": ("vet", "Pra Pet Clínica Veterinária", "Pra", "Pet Clínica Veterinária"),
 "98556064": ("pet", "Pet Shop Patinhas que Amo", "Pet", "Shop Patinhas que Amo"),
 "91482552": ("vet", "Vet Plus Life", "Vet", "Plus Life"),
 "96053527": ("estetica", "Studio AF Sobrancelhas & Cílios", "Studio", "AF"),
 "98729111": ("nail", "Jackpink Unhas e Estética", "Jack", "pink"),
 "92388483": ("nail", "Emanuelle Oliveira Studio", "Emanuelle", "Oliveira"),
 "21894634": ("nail", "Studio Rainha Montese", "Studio", "Rainha"),
 "82262795": ("nail", "Camila Rodrigues Studio de Unhas", "Camila", "Rodrigues"),
 "92118873": ("nail", "Sâmila Gomes Studio de Unhas", "Sâmila", "Gomes"),
 "97364443": ("estetica", "Sheila Priscila Estética", "Sheila", "Priscila"),
 "98298819": ("estetica", "Renata Nunes Estética", "Renata", "Nunes"),
 "96296151": ("estetica", "Clínica Elizabeth Pinheiro", "Elizabeth", "Pinheiro"),
 "88850344": ("estetica", "Dra. Chris Marchetti", "Chris", "Marchetti"),
 "88889916": ("burger", "Hamburgueria Hamburguês", "Hamburguês", ""),
 "94514928": ("burger", "Prime Burger Cidade 2000", "Prime", "Burger"),
 "89747192": ("burger", "Burger Express Combos", "Burger", "Express"),
 "98104478": ("acai", "La Casa de Açaí", "La Casa", "de Açaí"),
 "87805785": ("acai", "Universo do Açaí", "Universo", "do Açaí"),
 "92565098": ("barber", "Barber Shop Old Cut", "Old", "Cut"),
 "92179655": ("barber", "Delta Barbearia", "Delta", "Barbearia"),
 "96730211": ("barber", "Silveira's Club", "Silveira's", "Club"),
 "94325294": ("celular", "ITEC Assistência Técnica", "ITEC", "Assistência"),
 "87775441": ("celular", "Ligeirinho Cell", "Ligeirinho", "Cell"),
 "87316077": ("celular", "Fortal Service", "Fortal", "Service"),
 "89203502": ("celular", "STARTECH Assistência Técnica", "Star", "tech"),
 "88682264": ("celular", "Altech Cell", "Altech", "Cell"),
 "94051380": ("oficina", "Oficina Lenno Car", "Lenno", "Car"),
 "91995782": ("pet", "Patas e Manhas Pet Shop", "Patas", "e Manhas"),
 "87354939": ("barber", "FJ Barbearia", "FJ", "Barbearia"),
 "86212226": ("pet", "Pet Shop SM Rações", "SM", "Rações"),
 "98085327": ("nail", "Angelica Braga Nail Design", "Angelica", "Braga"),
 "89228420": ("nail", "Esmalteria Maria Bonett", "Maria", "Bonett"),
 "88646168": ("pet", "Bichos e Companhia", "Bichos", "e Companhia"),
 "88373097": ("barber", "Portella's Barbearia", "Portella's", "Barbearia"),
 "97366260": ("pet", "Amável Pet", "Amável", "Pet"),
 "97929651": ("pet", "Estação Espaciau", "Estação", "Espaciau"),
 "86121936": ("barber", "Versum Studio Barber", "Versum", "Studio"),
 "91015013": ("vet", "Nyupet Clínica Veterinária", "Nyu", "Pet"),
 "89379116": ("burger", "D20 Hamburgueria", "D20", "Hamburgueria"),
 "96855889": ("pet", "Trihbau Petshop", "TrihbAU", ""),
 "85987777": ("pet", "Parada Pet", "Parada", "Pet"),
 "87731820": ("pet", "PetLândia Petshop e Hotel", "Pet", "Lândia"),
 "85257607": ("barber", "Barber’In Barbearia", "Barber’In", "Barbearia"),
 "88992255": ("barber", "Bozzi Barbearia", "Bozzi", "Barbearia"),
 "99363449": ("barber", "Barong Barbearia", "Barong", "Barbearia"),
 "87838804": ("barber", "Léo Santos Cabeleireiro", "Léo", "Santos"),
 "98896913": ("barber", "Barbearia Filipe Santos", "Filipe", "Santos"),
 "94681717": ("barber", "Bravo Barbearia", "Bravo", "Barbearia"),
 "88272124": ("barber", "Hollywood Barbershop", "Hollywood", "Barbershop"),
 "92264445": ("burger", "Mat's Burguer", "Mat's", "Burguer"),
 "87212189": ("petloja", "JhonPet", "Jhon", "Pet"),
 "99320051": ("pet", "Chic & Pet", "Chic &", "Pet"),
 "94091146": ("pet", "Bob the Dog", "Bob", "the Dog"),
 "88028892": ("pet", "Puro Amor Pet Shop", "Puro", "Amor"),
 "81912705": ("pet", "ForPets Pet Shop", "For", "Pets"),
 "87989047": ("barber", "Barbearia Black Razor e Estúdio de Tatuagem", "Black", "Razor"),
 "85170569": ("barber", "Barbearia Davi Benevides", "Davi", "Benevides"),
 "98330665": ("barber", "Mr. X Complexo", "Mr. X", "Complexo"),
 "88082506": ("barber", "Barbearia Barba de Ferro", "Barba", "de Ferro"),
 "98256167": ("barber", "Barbearia do Thi", "Barbearia", "do Thi"),
}

# página de links: lista de unidades (quando há mais de uma)
LINKS_UNIS_CSS = (".lkd>summary{list-style:none;cursor:pointer}.lkd>summary::-webkit-details-marker{display:none}"
       ".lkd .go{display:inline-block;transition:transform .35s var(--ease)}.lkd[open] .go{transform:rotate(180deg);opacity:1}"
       ".unis-l{display:flex;flex-direction:column;gap:8px;margin-top:8px}"
       ".unis-l a{display:block;padding:12px 16px 12px 18px;border-radius:14px;background:rgba(var(--fgr),.03);border:1px solid rgba(var(--fgr),.1);transition:background .3s,border-color .3s}"
       ".unis-l a:hover{background:rgba(var(--fgr),.08);border-color:rgba(var(--fgr),.25)}"
       ".unis-l b{display:block;font-size:14.5px;font-weight:600}.unis-l small{display:block;font-size:12.5px;color:var(--dim);margin-top:2px;line-height:1.4}"
       ".unis-l em{display:inline-block;margin-top:6px;font-style:normal;font-size:12px;font-weight:600;color:var(--brass)}")

def links_unis_js(unis):
    U = [{"n": u["nome"], "e": u["endereco"], "h": "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(u["q"])} for u in unis]
    return ("<script>(function(){var U=" + json.dumps(U, ensure_ascii=False) + ";"
            "var a=[].slice.call(document.querySelectorAll('#list a.lk')).filter(function(x){var b=x.querySelector('b');return b&&b.textContent==='Como chegar'})[0];"
            "if(!a||U.length<2)return;"
            "function esc(t){return String(t).replace(/[&<>\"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;'}[c]})}"
            "var ic=a.querySelector('.ic').outerHTML;"
            "a.parentNode.innerHTML='<details class=\"lkd\"><summary class=\"lk\">'+ic+'<span class=\"tx\"><b>Nossas unidades</b><small>'+U.length+' unidades · toque para ver</small></span><span class=\"go\">&#9662;</span></summary>'"
            "+'<div class=\"unis-l\">'+U.map(function(u){return '<a href=\"'+esc(u.h)+'\" target=\"_blank\" rel=\"noopener\"><b>'+esc(u.n)+'</b><small>'+esc(u.e)+'</small><em>Como chegar &#8599;</em></a>'}).join('')+'</div></details>';"
            "})();</script>")


DIAS_EN = {"Sunday": 0, "Monday": 1, "Tuesday": 2, "Wednesday": 3, "Thursday": 4, "Friday": 5, "Saturday": 6}
DIAS_PT = ["Domingo", "Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado"]

def _t(s, suf=None):
    m = re.match(r"(\d+)(?::(\d+))?\s*(AM|PM)?", s.strip())
    hh, mm, ap = int(m.group(1)), int(m.group(2) or 0), m.group(3) or suf
    if ap == "PM" and hh != 12: hh += 12
    if ap == "AM" and hh == 12: hh = 0
    return hh + mm / 60, ap

def horas(p):
    """{dia: [[abre, fecha], ...]} com fecha > 24 quando passa da meia-noite"""
    H = {}
    for linha in p.get("weekday_hours") or []:
        linha = linha.replace(" ", " ").replace(" ", " ")
        dia, resto = linha.split(":", 1); d = DIAS_EN[dia]; resto = resto.strip()
        if "Closed" in resto: H[d] = []; continue
        if "24 hours" in resto: H[d] = [[0, 24]]; continue
        iv = []
        for parte in resto.split(","):
            a, b = re.split(r"\s*[–-]\s*", parte.strip())
            fb, sb = _t(b); fa, _ = _t(a, None if re.search(r"AM|PM", a) else sb)
            if not re.search(r"AM|PM", a) and fa > fb and sb == "PM" and fa >= 12: fa -= 12
            if fb <= fa: fb += 24
            if fa <= 0.05 and fb >= 23.98: fa, fb = 0, 24
            iv.append([round(fa, 2), round(fb, 2)])
        H[d] = iv
    return H

def fmt_h(x):
    x = x % 24 if x != 24 else 24
    h = int(x); m = round((x - h) * 60)
    if h == 24: return "0h"
    return f"{h}h" + (f"{m:02d}" if m else "")

def linha_horario(iv):
    if not iv: return "Fechado"
    if iv == [[0, 24]]: return "24 horas"
    return " / ".join(f"{fmt_h(a)} – {fmt_h(b)}" for a, b in iv)

def endereco(addr):
    addr = addr.replace(", Brazil", "")
    cep = (re.search(r"\d{5}-\d{3}", addr) or [""])[0]
    m = re.search(r", ([^,]+?) - ([A-Z]{2})(?=,|$)", addr)
    if not m: print(f"  aviso: cidade/UF não reconhecida no endereço, usando Fortaleza - CE: {addr}")
    cidade, uf = (m.group(1), m.group(2)) if m else ("Fortaleza", "CE")
    antes = addr[:m.start()] if m else addr.split(", Fortaleza")[0]
    toks = [t.strip() for t in antes.split(" - ")]
    bairro = toks[-1] if len(toks) > 1 else cidade
    resto = toks[:-1] if len(toks) > 1 else toks
    rua = next((t for t in resto if re.search(r",\s*\S*\d", t)), resto[0])
    extra = [t for t in resto if t != rua]
    return rua, " · ".join(extra), bairro, cep, addr, cidade, uf

def slug(s):
    s = unicodedata.normalize("NFKD", s.replace("'", "").replace("’", "")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def hexrgb(h):
    h = h.lstrip("#"); return ",".join(str(int(h[i:i+2], 16)) for i in (0, 2, 4))

WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 0C5.4 0 0 5.4 0 12c0 2.1.6 4.2 1.6 6L0 24l6.2-1.6c1.8 1 3.8 1.5 5.8 1.5 6.6 0 12-5.4 12-12S18.6 0 12 0zm0 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4C2.7 15.6 2.2 13.8 2.2 12 2.2 6.6 6.6 2.2 12 2.2S21.8 6.6 21.8 12 17.4 21.8 12 21.8zm5.5-7.4c-.3-.1-1.7-.8-2-.9-.3-.1-.5-.1-.7.1-.2.3-.8.9-.9 1.1-.2.2-.3.2-.6.1-.3-.1-1.2-.5-2.3-1.4-.9-.8-1.4-1.7-1.6-2-.2-.3 0-.5.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5 2.5 1 3 .8 3.6.7.6-.1 1.7-.7 2-1.4.2-.7.2-1.2.2-1.4-.1-.1-.3-.2-.6-.3z"/></svg>'

STATUS_JS = r"""
function statusTxt(H){var now=new Date(new Date().toLocaleString('en-US',{timeZone:'America/Fortaleza'})),d=now.getDay(),h=now.getHours()+now.getMinutes()/60;
 function iv(x){return H[x]||[]}
 var cur=iv(d).filter(function(r){return h>=r[0]&&h<r[1]})[0]||iv((d+6)%7).filter(function(r){return r[1]>24&&h<r[1]-24})[0];
 if(cur){var c=cur[1]>=24&&cur[0]===0&&cur[1]===24;return{open:true,t:c?'Aberto agora · 24h':'Aberto agora · fecha às '+fh(cur[1])}}
 var dn=['domingo','segunda','terça','quarta','quinta','sexta','sábado'];
 for(var k=0;k<8;k++){var nd=(d+k)%7,l=iv(nd).filter(function(r){return k>0||r[0]>h});
  if(l.length)return{open:false,t:'Fechado agora · abre '+(k===0?'hoje':k===1?'amanhã':dn[nd])+' às '+fh(l[0][0])}}
 return{open:false,t:'Consulte o horário no WhatsApp'}}
function fh(x){x=x%24;var h=Math.floor(x),m=Math.round((x-h)*60);return h+'h'+(m?String(m).padStart(2,'0'):'')}
"""

def gerar(p, pasta):
    dig = re.sub(r"\D", "", p.get("phone_number", ""))
    key = dig[-8:]
    nk, nome, ca, cb = NEG[key]
    N = NICHOS[nk]; T = N["theme"]
    M = MIDIA.get(key, {}); FOTOS = M.get("photos", [])
    ig_user = (re.search(r"instagram\.com/([A-Za-z0-9_.]+)", M.get("ig") or "") or [None, ""])[1]
    CD = CARDS.get(key)
    if CD: ig_user = CD["ig"]
    def srcpath(spec):
        t, x = spec.split(":")
        return {"ig": f"ig/{CD['ig']}_{x}.jpg", "g": f"g/{key}_{x}.jpg", "menu": f"menu/express_{x}.jpg", "stock": f"stock/{x}.jpg"}[t]
    rua, extra, bairro, cep, addr_full, cidade, uf = endereco(p["address"])
    sem_bairro = bairro == cidade
    local = cidade if sem_bairro else f"{bairro}, {cidade}"  # "Bairro, Cidade" ou só a cidade
    H = horas(p)
    dias_abertos = sum(1 for d in range(7) if H.get(d))
    nota = f"{p.get('rating', 0):.1f}".replace(".", ",")
    aval = int(p.get("rating_count", 0)); aval_s = f"{aval:,}".replace(",", ".")
    tel_fmt = p.get("phone_number", "").replace("+55 ", "")
    tel_fmt = re.sub(r"^(\d\d) ", r"(\1) ", tel_fmt)
    wa = f"https://wa.me/{dig}?text=" + urllib.parse.quote(N["msg"])
    maps = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(f"{nome}, {addr_full}")
    sans, sansw, serif, serifw, mw = N["fonts"]
    fonts = f"https://fonts.googleapis.com/css2?family={sans.replace(' ', '+')}:{sansw}&family={serif.replace(' ', '+')}:{serifw}&display=swap"
    longest = max(len(ca), len(cb)); total = len(ca) + len(cb) + 1
    megavw = f"{min(21, 118 / total * 1.0):.1f}vw"
    megam = f"{min(27, 92 / longest):.1f}vw"
    vars_ = {"{{BG}}": T["BG"], "{{BG2}}": T["BG2"], "{{FG}}": T["FG"], "{{DIM}}": T["DIM"], "{{AC}}": T["AC"], "{{AC2}}": T["AC2"],
             "{{ONAC}}": T["ONAC"], "{{FGR}}": hexrgb(T["FG"]), "{{BGR}}": hexrgb(T["BG"]), "{{SERIF}}": serif, "{{SANS}}": sans, "{{MW}}": str(mw)}
    css = BASE_CSS.replace("{{FXCSS}}", FX[N["fx"]])
    for k, v in vars_.items(): css = css.replace(k, v)
    css = css.replace(":root{", f":root{{--megavw:{megavw};--megam:{megam};--grain:{T['GRAIN']};", 1)
    lcss = LINKS_CSS
    for k, v in vars_.items(): lcss = lcss.replace(k, v)
    lcss = lcss.replace(":root{", f":root{{--grain:{T['GRAIN']};", 1)

    def chars(w, em=False):
        inner = "".join(f'<span class="c">{E(ch) if ch != " " else "&nbsp;"}</span>' for ch in w)
        return f'<span class="w">{"<em>" + inner + "</em>" if em else inner}</span>'
    # em mobile/desktop: palavra A sólida, palavra B em itálico serifado
    mega = chars(ca) + chars(cb, em=True)
    mega_css = (".hero .photo{position:absolute;top:0;right:0;bottom:0;width:50%;background-size:cover;background-position:center;-webkit-mask:linear-gradient(90deg,transparent,#000 40%);mask:linear-gradient(90deg,transparent,#000 40%);opacity:.9;animation:kb 18s ease-in-out infinite alternate}"
        "@keyframes kb{to{transform:scale(1.08)}}"
        ".hero>*:not(.photo):not(.fx){position:relative;z-index:1}"
        "@media(max-width:720px){.hero .badge{display:none}.hero .photo{width:100%;opacity:.42;-webkit-mask:linear-gradient(180deg,#000 10%,transparent 85%);mask:linear-gradient(180deg,#000 10%,transparent 85%)}}"
        ".frame img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:0;transition:transform 1.2s var(--ease)}.frame:hover img{transform:scale(1.06)}"
        ".frame:has(img)::after{content:'';position:absolute;inset:0;z-index:0;background:linear-gradient(180deg,transparent 55%,rgba(0,0,0,.65))}.frame:has(img) figcaption{z-index:1;color:#fff}.frame.big:has(img) figcaption{color:#fff}") + (".brand img.lg{width:38px;height:38px;border-radius:50%;object-fit:cover;background:#fff}"
        ".svc2{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}@media(max-width:900px){.svc2{grid-template-columns:1fr 1fr;gap:12px}}"
        ".sc{position:relative;display:block;aspect-ratio:4/5;border-radius:20px;overflow:hidden;isolation:isolate;color:#fff;background:var(--ink-2)}"
        ".sc img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2;transition:transform 1.2s var(--ease)}.sc:hover img{transform:scale(1.07)}"
        ".sc::after{content:'';position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(0,0,0,.18) 0%,rgba(0,0,0,0) 30%,rgba(0,0,0,.86) 100%)}"
        ".sc .n{position:absolute;top:14px;left:16px;font-family:var(--serif);font-style:italic;font-size:20px;color:#fff}"
        ".sc .pr{position:absolute;top:12px;right:12px;background:var(--brass);color:var(--onac);font-weight:700;font-size:13px;padding:6px 11px;border-radius:999px}"
        ".sc .b{position:absolute;left:16px;right:16px;bottom:16px;display:block}"
        ".sc h3{font-size:clamp(18px,2.2vw,28px);line-height:1.05;letter-spacing:-.02em;font-weight:700;color:#fff}"
        ".sc p{font-size:13.5px;opacity:.85;margin-top:6px;line-height:1.35;color:#fff}"
        ".sc .go{display:inline-flex;margin-top:12px;font-size:13px;font-weight:600;padding:8px 13px;border-radius:999px;color:#fff;background:rgba(255,255,255,.16);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);border:1px solid rgba(255,255,255,.28);transition:background .3s}.sc:hover .go{background:var(--brass);color:var(--onac);border-color:var(--brass)}"
        "@media(max-width:560px){.sc{border-radius:16px}.sc .b{left:12px;right:12px;bottom:12px}.sc p{font-size:12px}.sc .go{padding:6px 10px;font-size:12px;margin-top:8px}.sc .pr{font-size:11.5px;padding:5px 9px}}"
        "h1.mega em{display:inline-flex}h1.mega em .c{font-family:var(--serif);font-style:italic;font-weight:400;text-transform:none;letter-spacing:-.02em;color:var(--brass)}")

    marquee = "".join(f"<span>{E(w)}</span>" for w in N["marquee"]) * 2
    hero_photo = (f'<div class="photo" style="background-image:url(\'{FOTOS[0]}=w1800-k-no\')"></div>' if FOTOS else "")
    svc_html = ""; uses_stock = False
    if CD:
        ht, hx = CD.get("hero", "g:0").split(":")
        if ht == "g" and int(hx) < len(FOTOS):
            hero_bg = f"url('{FOTOS[int(hx)]}=w1800-k-no'), url('img/hero.jpg')"
        else:
            hero_bg = "url('img/hero.jpg')"
        hero_photo = f'<div class="photo" style="background-image:{hero_bg}"></div>'
        cards = []
        # "destaques" no cards.json: cards que não são serviço (unidades, ambiente, sinuca...).
        # Não entram no agendar/ (classe "sc rv dz") e mandam a mensagem geral no WhatsApp.
        dz = set(CD.get("destaques", []))
        for i, (t, dsc, pr, sp) in enumerate(CD["cards"]):
            uses_stock = uses_stock or sp.startswith("stock:")
            msg = urllib.parse.quote(N["msg"] if t in dz else N["msg_svc"].replace("{s}", t))
            price = f'<span class="pr">{E(pr)}</span>' if pr else ""
            go = "Falar no WhatsApp" if t in dz else N["cta_short"]
            cards.append(f'<a class="sc rv{" dz" if t in dz else ""}" href="https://wa.me/{dig}?text={msg}" target="_blank" rel="noopener"><img src="img/s{i+1}.jpg" alt="{E(t)}" loading="lazy">'
                         f'<span class="n">{i+1:02d}</span>{price}'
                         f'<span class="b"><h3>{E(t)}</h3><p>{E(dsc)}</p><span class="go">{E(go)} &#8599;</span></span></a>')
        svc_html = '<div class="svc2">' + "".join(cards) + "</div>"
    stat3 = (f'<div class="stat rv"><b data-count="{dias_abertos}">0</b><span>Dias por semana abertos pra você</span></div>'
             if 0 < dias_abertos < 7 else
             '<div class="stat rv"><b data-count="7">0</b><span>Dias por semana abertos pra você</span></div>' if dias_abertos == 7 else "")
    hours_js = json.dumps({str(k): v for k, v in H.items()})
    rows = "".join(
        f'<li data-d="{d}"><span>{DIAS_PT[d]}</span><span>{E(linha_horario(H.get(d, [])))}</span></li>'
        for d in [1, 2, 3, 4, 5, 6, 0]) if H else "<li><span>Horário</span><span>Consulte pelo WhatsApp</span></li>"
    svc_js = json.dumps(M.get("services") or N["services"], ensure_ascii=False)  # "services" no midia.json: lista só com o que foi confirmado
    schema = json.dumps({"@context": "https://schema.org", "@type": N["schema"], "name": nome,
        "address": {"@type": "PostalAddress", "streetAddress": rua, "addressLocality": cidade, "addressRegion": uf, "postalCode": cep, "addressCountry": "BR"},
        "telephone": p.get("phone_number", ""), "aggregateRating": {"@type": "AggregateRating", "ratingValue": f"{p.get('rating', 0):.1f}", "reviewCount": str(aval)}}, ensure_ascii=False)
    brand = svg(N["brand_icon"], 5).replace('stroke-width="5"', f'stroke="{T["AC"]}" stroke-width="6"')
    if CD and CD.get("logo"): brand = '<img src="img/logo.jpg" alt="" class="lg">'
    APP = M.get("app") or {}  # {"url": link do app (perfil do Google), "nome": "AppBarber"}; url vazia = a confirmar
    tem_agenda = nk in AG.NICHOS_AGENDA and (CD or {}).get("agenda", True) and not APP
    mural = DP.mural(DP.carregar().get(key), E(maps))  # depoimentos.json; vazio = sem mural
    secao_como = TS.secao_como(nk, E(wa), WA_SVG, E(N["cta"]), tem_agenda, app=APP if APP.get("url") else None)
    h_a, h_b = N["hero"]; f_a, f_b = N["final"]; st_a, st_b = (CD or {}).get("svc_title") or N["svc_title"]
    # mapa (Google Maps embutido, sem chave de API). Várias lojas: "unidades" no cards.json,
    # lista de {"nome": ..., "endereco": ..., "q": "texto de busca no Maps"}
    MAPA_CSS = (
    ".mapa{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.35fr);gap:20px;align-items:stretch}"
    ".mapa .frame-map{position:relative;min-height:clamp(440px,64vh,640px);border-radius:20px;overflow:hidden;background:var(--ink-2);border:1px solid rgba(var(--fgr),.12)}"
    ".mapa iframe{position:absolute;inset:0;width:100%;height:100%;border:0}"
    ".unis{list-style:none;display:flex;flex-direction:column;gap:10px;max-height:clamp(440px,64vh,640px);overflow:auto;padding-right:4px}"
    ".uni{display:flex;gap:14px;align-items:flex-start;width:100%;text-align:left;font:inherit;color:inherit;cursor:pointer;padding:18px 20px;border-radius:16px;background:transparent;border:1px solid rgba(var(--fgr),.14);transition:border-color .3s,background .3s}"
    ".uni:hover{border-color:rgba(var(--fgr),.35)}"
    ".uni.on{border-color:var(--brass);background:color-mix(in srgb,var(--brass) 12%,transparent)}"
    ".uni>svg{flex:none;width:22px;height:22px;margin-top:2px;color:var(--brass)}"
    ".uni b{display:block;font-size:17px}.uni small{display:block;font-size:14px;color:var(--bone-dim);margin-top:4px;line-height:1.45}"
    ".uni .acts{display:flex;flex-wrap:wrap;gap:8px 18px;margin-top:12px}"
    ".uni .acts a{font-size:13.5px;font-weight:600;color:var(--brass);text-decoration:none}.uni .acts a:hover{text-decoration:underline}"
    ".uni.solo{cursor:default;flex-direction:column;gap:10px;padding:26px 24px}"
    ".uni.solo b{font-family:var(--serif);font-weight:400;font-size:clamp(28px,3vw,40px);line-height:1.08}"
    ".uni.solo .acts{margin-top:18px}"
    ".uni.solo .acts a{display:inline-flex;padding:12px 20px;border-radius:999px;border:1px solid rgba(var(--fgr),.25);color:inherit}"
    ".uni.solo .acts a:first-child{background:var(--brass);border-color:var(--brass);color:var(--onac)}"
    ".uni.solo .acts a:hover{text-decoration:none}"
    ".hcta .addr{margin-bottom:22px}"
    "@media(max-width:820px){.mapa{grid-template-columns:1fr}.mapa .frame-map{min-height:360px}.unis{max-height:none;overflow:visible;padding-right:0}}"
    )
    def _emb(q): return "https://www.google.com/maps?q=" + urllib.parse.quote(q) + "&output=embed"
    def _src(q): return "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(q)
    PINI = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M12 21s-7-6.1-7-11.5A7 7 0 0 1 19 9.5C19 14.9 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
    unis = (CD or {}).get("unidades") or []
    addr_line2 = f"<br><em>{E(extra)}</em>" if extra else ""
    if len(unis) > 1:
        uni_label, uni_t, uni_lead = "Unidades", ("Nossas", "unidades"), "Escolha a unidade mais perto de você para ver no mapa."
        lis = "".join(f'<li><button type="button" class="uni{' on' if i == 0 else ''}" data-q="{E(_emb(u['q']))}">{PINI}<span><b>{E(u['nome'])}</b><small>{E(u['endereco'])}</small>'
                      f'<span class="acts"><a href="{E(_src(u['q']))}" target="_blank" rel="noopener">Como chegar &#8599;</a></span></span></button></li>' for i, u in enumerate(unis))
        q0 = unis[0]["q"]
        uni_js = ('<script>document.querySelectorAll(".uni[data-q]").forEach(function(b){b.addEventListener("click",function(e){if(e.target.closest("a"))return;'
                  'document.querySelectorAll(".uni").forEach(function(x){x.classList.remove("on")});b.classList.add("on");document.getElementById("mapframe").src=b.dataset.q;})});</script>')
    else:
        uni_label, uni_t, uni_lead = "Onde estamos", ("Onde", "estamos"), "Toque em Como chegar e o Google Maps te leva até a gente."
        rua_full = rua + (", " + extra if extra else "")
        lis = (f'<li><div class="uni solo on"><b>{E(rua_full)}</b><small>{'' if sem_bairro else E(bairro) + ' · '}{E(cidade)} – {uf}{' · ' + cep if cep else ''}<br>WhatsApp {E(tel_fmt)}</small>'
               f'<span class="acts"><a href="{E(maps)}" target="_blank" rel="noopener">Como chegar &#8599;</a><a href="tel:+{dig}">Ligar</a></span></div></li>')
        q0, uni_js = nome + ", " + addr_full, ""
    secao_horario = HZ.secao(H, tel_fmt, E(wa), WA_SVG, E(N["cta"]), f"tel:+{dig}")
    if APP.get("url"):  # botão "Agendar pelo <app>" ao lado do WhatsApp na seção de horário
        secao_horario = re.sub(r'(<div class="cta-row">\s*<a class="btn solid"[^>]*>.*?</a>)',
            lambda m: m.group(1) + f'\n        <a class="btn line" href="{E(APP["url"])}" target="_blank" rel="noopener">Agendar pelo {E(APP.get("nome") or "app")}</a>',
            secao_horario, count=1, flags=re.S)
    desc = f"{nome}: {N['label'].lower()} em {local}. Nota {nota} com {aval_s} avaliações no Google. {N['cta']} pelo WhatsApp."

    index = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(nome)} · {E(N['label'])} em {E(local)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="{T['BG']}">
<meta property="og:title" content="{E(nome)} · {E(cidade)}">
<meta property="og:description" content="Nota {nota} no Google. {E(N['cta'])} pelo WhatsApp.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{fonts}" rel="stylesheet">
<script type="application/ld+json">{schema}</script>
<style>{css}{mega_css}{MAPA_CSS}{HZ.CSS}{TS.COMO_CSS}{DP.MURAL_CSS if mural else ''}.kz{{color:inherit;opacity:.55;text-decoration:none;transition:opacity .3s}}.kz:hover{{opacity:1}}</style>
</head>
<body>
<div class="pre" aria-hidden="true"><span>{E((ca + ' ' + cb).strip())}</span></div>
<div class="ribbon">Modelo de demonstração feito pela Kazama Studios · {"fotos do Google e do Instagram do negócio" if CD else "fotos do Google Maps" if FOTOS else "fotos ilustrativas"}</div>

<nav class="top">
  <a class="brand" href="#">{brand}{E((ca + ' ' + cb).strip())}</a>
  <div class="links"><a href="#servicos">{E(st_a + ' ' + st_b).capitalize() if nk in ('burger','acai') else 'Produtos' if nk == 'petloja' else 'Serviços'}</a><a href="#casa">A casa</a><a href="#visite">Visite</a><a href="links/">Links</a></div>
  <a class="pill" href="{E(wa)}" target="_blank" rel="noopener"><span class="dot"></span>{E(N['cta_short'])}</a>
</nav>

<header class="hero">
  <div class="fx" aria-hidden="true"></div>{hero_photo}
  <div class="eyebrow"><i></i>{E(N['label'])}<span>·</span>{E(cidade) if sem_bairro else E(bairro) + '<span class="ec">·</span><span class="ec">' + E(cidade) + '</span>'}</div>
  <h1 class="mega" aria-label="{E(nome)}">{mega}</h1>
  <div class="hero-foot">
    <div>
      <p>{E(h_a)} <span>{E(h_b)}</span></p>
      <div class="cta-row">
        <a class="btn solid" href="{E(wa)}" target="_blank" rel="noopener">{WA_SVG}{E(N['cta'])}</a>
        <a class="btn line" href="#servicos">Ver {'cardápio' if nk in ('burger','acai') else 'produtos' if nk == 'petloja' else 'serviços'}</a>
      </div>
    </div>
    <div class="badge" aria-label="Nota {nota} no Google">
      <svg viewBox="0 0 200 200"><defs><path id="circ" d="M100,100 m-78,0 a78,78 0 1,1 156,0 a78,78 0 1,1 -156,0"/></defs>
        <text font-family="{E(sans)}" font-size="13.5" letter-spacing="4.2" fill="{T['DIM']}"><textPath href="#circ">★ NOTA {nota} NO GOOGLE · {aval_s} AVALIAÇÕES · </textPath></text></svg>
      <b>{nota}</b>
    </div>
  </div>
</header>

<div class="marquee" aria-hidden="true"><div class="track">{marquee}</div></div>

<section class="manifesto" id="casa">
  <div class="label">01 <b>A casa</b></div>
  <p data-words>{N['manifesto']}</p>
</section>

<section id="servicos">
  <div class="svc-head">
    <div><div class="label">02 <b>{'Cardápio' if nk in ('burger','acai') else 'Produtos' if nk == 'petloja' else 'Serviços'}</b></div><h2 class="rv">{E(st_a)} <em>{E(st_b)}</em></h2></div>
    <p class="rv">{E(N['svc_lead'])}</p>
  </div>
  {svc_html or '<ul class="svc" id="svc"></ul>'}
  <p class="svc-note">{E((CD or {}).get('note') or N['price_note'])}{" Algumas imagens são ilustrativas." if uses_stock else ""}</p>
</section>

<section>
  <div class="label">03 <b>Em números</b></div>
  <div class="stats"{' style="grid-template-columns:repeat(2,1fr)"' if not stat3 else ''}>
    <div class="stat rv"><b data-count="{p.get('rating', 0):.1f}" data-dec="1">0<sup>★</sup></b><span>Nota no Google</span></div>
    <div class="stat rv"><b data-count="{aval}">0</b><span>Avaliações de clientes</span></div>
    {stat3}
  </div>
  {mural + chr(10) + '  ' if mural else ''}{TS.link_avaliacoes(E(maps))}
</section>

{secao_como}

<section id="visite">
  <div class="svc-head">
    <div><div class="label">05 <b>{uni_label}</b></div><h2 class="rv">{uni_t[0]} <em>{uni_t[1]}</em></h2></div>
    <p class="rv">{uni_lead}</p>
  </div>
  <div class="mapa rv" id="mapa"><ul class="unis">{lis}</ul><div class="frame-map"><iframe id="mapframe" src="{E(_emb(q0))}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Mapa de {E(nome)}" allowfullscreen></iframe></div></div>{uni_js}
</section>

{secao_horario}

<section class="final">
  <h2 class="rv">{E(f_a)}<br><em>{E(f_b)}</em></h2>
  <a class="btn solid rv" href="{E(wa)}" target="_blank" rel="noopener">{E(N['cta'])}</a>
</section>

<footer>
  <span>© {E(nome)} · {E(cidade)} – {uf} · <a class="kz" href="https://kazamastudios.com.br/" target="_blank" rel="noopener">feito por Kazama Studios</a></span>
  <nav><a href="links/">Todos os links</a><a href="#servicos">{'Cardápio' if nk in ('burger','acai') else 'Produtos' if nk == 'petloja' else 'Serviços'}</a><a href="#horario">Horário</a></nav>
</footer>

<div class="dock">
  <a class="wa" href="{E(wa)}" target="_blank" rel="noopener">{E(N['cta'])}</a>
  <a class="mp" href="#visite" aria-label="Endereço e horário">📍</a>
</div>

<script>
{STATUS_JS}
(function(){{
  var WA='{dig}', MSG={json.dumps(N['msg_svc'], ensure_ascii=False)};
  var services={svc_js};
  var ul=document.getElementById('svc');
  if(ul) services.forEach(function(s,i){{
    var li=document.createElement('li');li.className='rv';
    var msg=encodeURIComponent(MSG.replace('{{s}}',s[0]));
    li.innerHTML='<a href="https://wa.me/'+WA+'?text='+msg+'" target="_blank" rel="noopener"><span class="num">'+String(i+1).padStart(2,'0')+'</span><h3>'+s[0]+'</h3><span class="d">'+s[1]+'</span><span class="ar">↗</span></a>';
    ul.appendChild(li);
  }});
  var H={hours_js};
  var d=new Date(new Date().toLocaleString('en-US',{{timeZone:'America/Fortaleza'}})).getDay();
  document.querySelectorAll('#hours li[data-d]').forEach(function(li){{if(+li.dataset.d===d)li.classList.add('today')}});
  var st=document.getElementById('status'), r=statusTxt(H);
  if({'true' if H else 'false'}){{st.querySelector('span').textContent=r.t; if(r.open) st.classList.add('open');}} else st.style.display='none';

  var p=document.querySelector('[data-words]');
  p.innerHTML=p.innerHTML.replace(/(<em>.*?<\\/em>|[^\\s<]+)/g,'<span class="wd">$1</span>');
  var wds=[].slice.call(p.querySelectorAll('.wd'));
  function onScroll(){{var r=p.getBoundingClientRect(),vh=innerHeight;var prog=Math.min(1,Math.max(0,(vh*0.85-r.top)/(r.height+vh*0.35)));var n=Math.round(prog*wds.length);wds.forEach(function(w,i){{w.classList.toggle('on',i<n)}});}}
  addEventListener('scroll',onScroll,{{passive:true}}); onScroll();

  var io=new IntersectionObserver(function(es){{es.forEach(function(e){{
    if(!e.isIntersecting) return; e.target.classList.add('on'); io.unobserve(e.target);
    var b=e.target.querySelector('[data-count]'); if(!b) return;
    var end=+b.dataset.count, dec=+(b.dataset.dec||0), t0=performance.now();
    (function step(t){{var k=Math.min(1,(t-t0)/1400), v=end*(1-Math.pow(1-k,4));
      b.firstChild.nodeValue=dec?v.toFixed(dec).replace('.',','):Math.round(v).toLocaleString('pt-BR');
      if(k<1) requestAnimationFrame(step);}})(t0);
  }})}},{{threshold:.15}});
  document.querySelectorAll('.rv').forEach(function(el){{io.observe(el)}});

  var dock=document.querySelector('.dock'), hero=document.querySelector('.hero');
  addEventListener('scroll',function(){{dock.classList.toggle('show',scrollY>hero.offsetHeight*0.7)}},{{passive:true}});
  document.querySelectorAll('h1.mega .c').forEach(function(c,i){{c.style.transitionDelay=(0.55+i*0.05)+'s'}});
  addEventListener('load',function(){{setTimeout(function(){{document.body.classList.add('ready')}},350)}});
  setTimeout(function(){{document.body.classList.add('ready')}},2500);
}})();
</script>
{HZ.JS}
</body>
</html>"""

    I = {
     "wa": WA_SVG.replace('viewBox="0 0 24 24"', 'viewBox="0 0 24 24"'),
     "list": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M8 6h13M8 12h13M8 18h13M3.5 6h.01M3.5 12h.01M3.5 18h.01"/></svg>',
     "ig": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6" fill="currentColor"/></svg>',
     "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M12 21s-7-6.1-7-11.5A7 7 0 0 1 19 9.5C19 14.9 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
     "star": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></svg>',
     "tel": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
     "web": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>',
    }
    if APP.get("url"): I["cal"] = AG.CAL
    cfg = {"wa": dig, "waMsg": N["msg"].replace("pelo site", "pelo link da bio"), "instagram": ig_user, "maps": maps, "tel": "+" + dig, "site": "../"}
    links_list = [
      {"cls": "main", "ic": "wa", "t": N["links_cta"], "s": N["links_main_sub"], "h": "WA"},
    ] + ([{"ic": "cal", "t": "Agendar online", "s": f"Pelo {APP.get('nome') or 'app'}", "h": APP["url"]}] if APP.get("url") else []) + [
      {"ic": "list", "t": N["links_svc"][0], "s": N["links_svc"][1], "h": "../#servicos"},
      {"ic": "ig", "t": "Instagram", "s": "IG", "h": "IG"},
      {"ic": "pin", "t": "Como chegar", "s": rua if sem_bairro else f"{rua} · {bairro}", "h": "MAPS"},
      {"ic": "star", "t": "Avaliar no Google", "s": "Sua opinião ajuda muito a gente", "h": "MAPS"},
      {"ic": "tel", "t": "Ligar", "s": tel_fmt, "h": "TEL"},
      {"ic": "web", "t": "Site completo", "s": f"Conheça a {(ca + ' ' + cb).strip()}", "h": "../"},
    ]
    avatar_img = (f'<img src="{FOTOS[0]}=w300-h300-k-no" alt="" referrerpolicy="no-referrer" style="width:100%;height:100%;object-fit:cover;border-radius:50%" onerror="this.remove()">' if FOTOS else "")
    if CD: avatar_img = '<img src="../img/logo.jpg" alt="" style="width:100%;height:100%;object-fit:cover;border-radius:50%;background:#fff">'
    avatar = svg(N["brand_icon"], 5).replace('stroke-width="5"', f'stroke="{T["AC"]}" stroke-width="5"').replace("<svg ", '<svg style="width:46px;height:46px" ')
    links = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E((ca + ' ' + cb).strip())} · Links</title>
<meta name="description" content="{E(N['links_cta'])}, veja {E(N['links_svc'][0].lower())}, siga no Instagram e chegue na {E(nome)}, {E(cidade)}.">
<meta name="theme-color" content="{T['BG']}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{fonts}" rel="stylesheet">
<style>{lcss}{LINKS_UNIS_CSS if len(unis) > 1 else ''}.kz{{color:inherit;opacity:.55;text-decoration:none;transition:opacity .3s}}.kz:hover{{opacity:1}}</style>
</head>
<body>
<div class="ribbon">Modelo de demonstração · Kazama Studios</div>
<main>
  <div class="avatar"><div style="position:relative;overflow:hidden">{avatar}<span style="position:absolute;inset:0">{avatar_img}</span></div></div>
  <h1>{E(ca)}{(" <em>" + E(cb) + "</em>") if cb else ""}</h1>
  <p class="sub">{E(N['label'])} · {E(local)}</p>
  <div class="meta">
    <span class="chip" id="status"><i></i><span>…</span></span>
    <span class="chip"><span class="stars">★</span> {nota} · {aval_s} avaliações</span>
  </div>
  <ul id="list"></ul>
  <div class="social" id="social"></div>
  <footer>{E(nome)}<br>{E(rua)}{(' · ' + E(extra)) if extra else ''}<br><a href="../">Ver site completo</a><br><a class="kz" style="text-decoration:none" href="https://kazamastudios.com.br/" target="_blank" rel="noopener">feito por Kazama Studios</a></footer>
</main>
<script>
{STATUS_JS}
(function(){{
  /* ====== CONFIG: troque aqui ====== */
  var C={json.dumps(cfg, ensure_ascii=False)};   // instagram: '@' sem arroba, ex.: 'meunegocio'
  var I={json.dumps(I)};
  var L={json.dumps(links_list, ensure_ascii=False)};
  var ig=C.instagram?'https://instagram.com/'+C.instagram:'#';
  var HREF={{WA:'https://wa.me/'+C.wa+'?text='+encodeURIComponent(C.waMsg),IG:ig,MAPS:C.maps,TEL:'tel:'+C.tel}};
  var ul=document.getElementById('list');
  if(!C.instagram) L=L.filter(function(l){{return l.h!=='IG'}});
  L.forEach(function(l,i){{
    var h=HREF[l.h]||l.h, s=l.s==='IG'?(C.instagram?'@'+C.instagram:'@ a definir'):l.s;
    var li=document.createElement('li'); li.style.animationDelay=(0.08*i+0.1)+'s';
    var ext=/^https?:/.test(h)?' target="_blank" rel="noopener"':'';
    li.innerHTML='<a class="lk '+(l.cls||'')+'" href="'+h+'"'+ext+'><span class="ic">'+I[l.ic]+'</span><span class="tx"><b>'+l.t+'</b><small>'+s+'</small></span><span class="go">→</span></a>';
    ul.appendChild(li);
  }});
  document.getElementById('social').innerHTML=
    (C.instagram?'<a href="'+ig+'" aria-label="Instagram" target="_blank" rel="noopener">'+I.ig+'</a>':'')+
    '<a href="https://wa.me/'+C.wa+'" aria-label="WhatsApp" target="_blank" rel="noopener">'+I.wa+'</a>'+
    '<a href="'+C.maps+'" aria-label="Mapa" target="_blank" rel="noopener">'+I.pin+'</a>';
  var H={hours_js}, st=document.getElementById('status');
  if({'true' if H else 'false'}){{var r=statusTxt(H); st.querySelector('span').textContent=r.open?(r.t.indexOf('24h')>-1?'Aberto 24h':'Aberto agora'):r.t.replace('Fechado agora · ','').replace(/^abre/,'Abre'); if(r.open) st.classList.add('open');}}
  else st.style.display='none';
}})();
</script>
{links_unis_js(unis) if len(unis) > 1 else ''}
</body>
</html>"""
    out = os.path.join(pasta, slug(nome))
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(index)
    if CD:
        os.makedirs(os.path.join(out, "img"), exist_ok=True)
        # sem a pasta img/ (sessão na nuvem), mantém as imagens que já estão na demo
        def cp(src, name):
            src = os.path.join(IMGROOT, src); dst = os.path.join(out, "img", name)
            if os.path.exists(src): shutil.copy(src, dst)
            elif not os.path.exists(dst): print(f"  aviso: falta {src} (fica sem {name})")
        for i, c in enumerate(CD["cards"]): cp(srcpath(c[3]), f"s{i+1}.jpg")
        cp(srcpath(CD.get("hero", "g:0")), "hero.jpg")
        cp(os.path.join("logo", CD["ig"] + ".jpg"), "logo.jpg")
    os.makedirs(os.path.join(out, "links"), exist_ok=True)
    open(os.path.join(out, "links", "index.html"), "w", encoding="utf-8").write(links)
    if tem_agenda:
        AG.montar(out)
    if uf != "CE":  # fora do Ceará: relógio do status e do agendamento no fuso de Brasília
        for rel in ("index.html", os.path.join("links", "index.html"), os.path.join("agendar", "index.html")):
            f = os.path.join(out, rel)
            if os.path.exists(f):
                t = open(f, encoding="utf-8").read()
                open(f, "w", encoding="utf-8").write(t.replace("America/Fortaleza", "America/Sao_Paulo"))
    return out, nome, nk, H

if __name__ == "__main__":
    places = json.load(open(sys.argv[1], encoding="utf-8"))
    pasta = sys.argv[2]
    so = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else set(NEG)
    feitos = set()
    for p in places:
        k = re.sub(r"\D", "", p.get("phone_number", ""))[-8:]
        if k not in so or k not in NEG or k in feitos: continue
        feitos.add(k)
        out, nome, nk, H = gerar(p, pasta)
        print(f"{out} | {nome} | {nk} | " + "; ".join(f"{d}:{v}" for d, v in sorted(H.items()))[:90])
