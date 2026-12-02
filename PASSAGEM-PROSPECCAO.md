# Passagem: prospecção da Kazama Studios

Atualizado em 01/12/2026 (terça, à noite). Leia isto antes de mexer em qualquer coisa da prospecção.

## O negócio
- Lucas (Kazama Studios, Fortaleza-CE, site kazamastudios.com.br) monta sites de demonstração pra negócios locais que não têm site (ou têm site quebrado), manda pelo WhatsApp e vende.
- **Preço: R$297, pagamento único**, já com hospedagem. Sem mensalidade obrigatória.
- **Brindes, sem custo:** página de links pra bio do Instagram (tipo Linktree) pra todos; **agendamento online** pra quem trabalha com hora marcada (barbearia, unhas, estética, pet, clínica veterinária). O agendamento deve sempre ser destacado como brinde, nunca como opcional.
- **Opcionais, só se perguntarem:** domínio próprio (fica no nome do cliente) e manutenção mensal de R$80.
- Pagamento por Pix: à vista ou 2x (metade agora, metade quando aprovar o site). **Não dar desconto** além disso.
- Entrega em até 24h depois de receber fotos e lista de serviços com preços.

## Planilha (fonte única da verdade)
- Google Sheets "Prospecção de clientes": https://docs.google.com/spreadsheets/d/1daDcfvD-WhVSaw4HSvbPGaDGIpZzI3TY88FDpLXvZGA/edit
- ID: `1daDcfvD-WhVSaw4HSvbPGaDGIpZzI3TY88FDpLXvZGA`. Locale pt-BR: fórmulas usam `;` como separador.
- **Não usar** a planilha antiga artefato do Claude ("Prospecção Fortaleza – Kazama Digital"): está parada.
- Abas: **Prospecção** (sheetId 0), **Roteiro** (101), **Nichos** (102), **Mensagens curtas** (103).

### Colunas da aba Prospecção
| Col | Conteúdo |
|---|---|
| A–D | Negócio, Segmento, Bairro (e cidade fora de Fortaleza), WhatsApp |
| E | Data do 1º contato (Lucas preenche ao enviar) |
| F | Status: Novo, Mensagem enviada, Respondeu, Proposta, Fechado, Sem interesse, Descartado |
| G | Link da demo |
| H | Valor da proposta (R$ 297,00) |
| I | Próximo follow-up |
| J | Observações (Instagram, gancho, horários, alertas) |
| K | Mensagem completa (com links), enviada **depois** que o cliente responde |
| L | Botão "Abrir conversa" com a mensagem K (fórmula HYPERLINK wa.me) |
| M | Resultado do contato: Respondeu, Respondeu no Instagram, Resposta automática, Robô / menu, Sem resposta, Sem WhatsApp |
| N | Melhor horário (ARRAYFORMULA pelo segmento: barbearia/celular 9h–11h, unhas/estética 8h–10h, pet/vet/comida 14h–16h, sempre ter a qui) |
| O | Enviar em (dia e período planejados) |
| P | Abertura curta: 1ª mensagem, **sem link** |
| Q | Botão "Abrir conversa" com a abertura P (ARRAYFORMULA) |

### Agenda de envios (coluna O)
- **Qua 02/12** – manhã: FJ Barbearia, Portella's, Old Cut, Versum, Maria Bonett (até 10h). Tarde: Nyupet (primeira, o Lucas é cliente), SM Rações, La Casa de Açaí, Bichos e Companhia, Parada Pet. Começar com só 3 e, se der tudo certo, seguir.
- **Qui 03/12** – studios de unhas, Barber'In, Altech, Bozzi, Barong (manhã); Hamburguês, Burger Express, Amável, Estação Espaciau, TrihbAU (tarde).
- **Sex 04/12** – Léo Santos, Filipe Santos, Bravo, Hollywood (manhã); Universo do Açaí, D20, PetLândia, Mat's, Prime Burger (tarde; confirmar qual número da Prime é o WhatsApp).
- Hamburguês só abre de quarta a domingo; D20 fecha terça. Fim de semana não prospectar.
- Descartados: Prumar, Bravus, Cantinho Barba Café. Studio AF ainda sem demo (baixa prioridade).

## WhatsApp: regras importantes
- Número comercial novo (WhatsApp Business "Kazama Studios"), ativado em 01/12/2026.
- **Na 1ª tentativa de envio pelo WhatsApp Web via Claude in Chrome, a sessão caiu e o WhatsApp bloqueou o Web pra esse número.** Hoje só envia pelo celular.
- **Nada de envio automatizado** (nem Web, nem ADB/depuração USB). O Lucas envia à mão pelo celular, usando os botões das colunas Q e L. O Claude é **copiloto**: o Lucas cola a resposta do cliente e o Claude devolve a resposta pronta.
- Esquentar o número: poucos envios por dia (3, depois 10, subindo aos poucos), 3 a 5 min entre envios, variar uma palavra em cada mensagem, saudação automática desligada.
- Envio em 2 passos: abertura curta sem link (P) → se responder, mensagem completa com links (K).
- Automação de verdade, se um dia valer a pena, só pela API oficial do WhatsApp (paga).

## Como responder os clientes
- Roteiro completo na aba **Roteiro**: primeira mensagem, robô/menu (2b), atendente achou que é cliente (2c), "vou passar pro dono" (2d), objeções, preço, manutenção, desconto, fechamento, e a seção "Conversa humanizada" (itens 12 a 18).
- Jeito de escrever: mensagens curtas em 1 a 3 balões, responder só o que perguntaram, usar o nome, terminar com pergunta simples, emoji leve, nunca insistir depois de um não. Se perguntarem se é robô/IA, nunca negar e nunca inventar outro nome.
- Copiloto pronto pro app do Claude no celular: pasta `copiloto/` do repositório (`1-instrucoes-do-projeto.md` vai nas instruções do Projeto, `2-clientes.md` como conhecimento, `LEIA-ME.md` explica). Quando entrar cliente novo, atualizar o `2-clientes.md`.

## Demos e publicação
- Repositório: D:\pclientes → github.com/kazamastudios/prospeccao-clientes (branch main). Commits terminam com a linha Co-Authored-By do Claude.
- Todas as demos num só projeto do Cloudflare Pages `kazama-sites`: `https://kazama-sites.pages.dev/<pasta>/`, `/<pasta>/links/`, `/<pasta>/agendar/` (só nichos com hora marcada). Páginas com noindex.
- Gerador: `_gerador/gerar_premium.py` (dados dos negócios, nichos, cards em `cards.json`, mídia em `midia.json`), `horario.py`, `agenda.py` (NICHOS_AGENDA: barber, nail, estetica, pet, vet), `montar_site.py` (monta `dist/`). Coleta de dados do Google Maps em `_gerador/novos/` (`salvar.py` → `coleta.json`). Imagens em `D:\pclientes\img` (fora do git). Veja o `LEIA-ME.txt` na raiz do repositório.
- Deploy: `wrangler pages deploy dist --project-name kazama-sites --branch main --commit-dirty=true`.
- Rodapé das demos: crédito pequeno "feito por Kazama Studios" com link pro kazamastudios.com.br.
- Fluxo pra cliente novo: buscar no Google Maps (nota alta, bastante avaliação, sem site ou site quebrado), conferir o Instagram (o Lucas permite usar o Instagram dele no Chrome só pra ler os perfis), gerar a demo, publicar, conferir o link e adicionar a linha na planilha com mensagem K, abertura P e dia em O.
