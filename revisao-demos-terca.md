# Revisão das demos de terça 08/12 (Revisor, 02/12/2026)

Linhas revisadas na aba Prospecção: 79, 80, 81, 83, 84, 87, 88, 89, 91, 94. Cada uma ganhou " | Revisado em 02/12/2026: ..." no fim da coluna J. Não mexi em K nem em P: nenhum texto precisou de correção.

**Prontos pra enviar:** 84 ForPets.

**Com problema (todos para o Dev, todos são ajustes rápidos na demo; K e P estão ok):**
- **79 JhonPet:** a demo e a links/ vendem banho e tosa (botões "Agendar banho e tosa", texto do WhatsApp, faixa "banho/tosa/hidratação", links/ "Serviços e valores: banho, tosa, pacotes"), mas o próprio Dev registrou que a loja não faz banho e tosa, e o K (corretamente) não cita agendamento. Trocar pra loja + delivery ("Pedir no WhatsApp") e tirar o card "Ofertas da semana" (promoções sem fonte).
- **87 Black Razor** e **88 Davi Benevides:** a links/, que vai no K, mostra o botão "Instagram @ a definir", que não leva a lugar nenhum. Esconder o botão quando não houver IG.
- **80 Chic & Pet, 81 Bob the Dog, 83 Puro Amor, 89 Mr. X, 91 Barba de Ferro, 94 Barbearia do Thi:** a agendar/ lista como serviço coisas que não são serviço: "Hora marcada" e "Na Rui Barbosa" (80), "Duas unidades" (81 e 94), "No Benfica" (83), "Sinuca" e "Lounge" (89), "Ambiente retrô" e "Desde 2019" (91), "Equipe" (94). Os mesmos cards na home mandam pro WhatsApp "queria agendar: Duas unidades" e afins. Causa: o filtro `fora` em `_gerador/agenda.py` (linha 97) não pega esses termos. Ajustar o filtro (ou marcar os cards de destaque como não marcáveis) e gerar de novo as agendar/ dessas 6.
  - Também em 80: o card "Clínica veterinária" diz "Clínica Veterinária da Aldeota, no mesmo endereço". Não tem fonte na J: confirmar ou tirar.
  - Também em 91: "Desde 2019" não tem fonte na J: confirmar ou tirar também da home.

Quando o Dev corrigir, essas 9 linhas não têm mais nenhum problema que eu tenha achado e podem ir na terça.

## O que conferi
- As 30 páginas (G, links/, agendar/) abrem com status 200, sem foto quebrada, com faixa de demonstração e rodapé. JhonPet/agendar/ dá 404 como previsto, e nada na demo dele aponta pra agendar/.
- Nome, telefone (wa.me e tel:), endereço, horário e Instagram de cada demo batem com A, D e J. Bob the Dog e Barbearia do Thi mostram as 2 unidades com os endereços certos.
- Google Maps (abriu em visão limitada, sem login): nota, telefone, endereço, horário de hoje e botão de site conferidos nas 10 (mais Bob Guararapes e Thi Passaré), e tudo bate com a J. Ganchos confirmados: jhonpet.com.br sem DNS (NXDOMAIN), bio.site/chicpet "Invalid Link", Puro Amor bitly.cx → linktr.ee/petpuramor, Black Razor api.whatsapp.com, Davi davibenevides.gendo.app, os demais → Instagram.
- **Não conferido:** número de avaliações (a visão limitada do Maps não mostra) e a "bio do IG sem link" do Barba de Ferro (não abri o Instagram).
- Duplicidade: nenhum nome ou telefone das 10 (nem o 98233-2929 de Bob Guararapes) aparece nas linhas 2–78.
- P sem link nas 10. K com os links do próprio negócio. Brinde certo: JhonPet só links/; os outros agendar/ + links/. Sem preço, desconto, app, loja ou anúncios. Todos são de Fortaleza. Terça é dia aberto pra todos (Davi e Barba de Ferro fecham só segunda).
- Obs. pro Lucas: Bob the Dog tem 2 telefones (Guararapes 98233-2929); mandar pro da coluna D (99409-1146). ForPets: horário do IG (até 18h) ainda difere do Maps (até 20h); a demo usa o do Maps.
