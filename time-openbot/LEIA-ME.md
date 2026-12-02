# Time Kazama no OpenBot

## Como montar
Para cada agente, crie um agente novo no OpenBot com:
- **Nome:** o sugerido no arquivo (Prospector, Dev, Redator, Atendimento, Revisor).
- **Instruções:** o texto inteiro de `0-regras-do-time.md` + o texto do arquivo do agente.
- **Workspace / pasta:** D:\pclientes, pra todos lerem o repositório e o PASSAGEM-PROSPECCAO.md.
- **Provedor:** a sua assinatura do Claude (se o OpenBot aceitar), pra não ter custo extra.

| Agente | Arquivo | Precisa de |
|---|---|---|
| Prospector | 1-prospector.md | navegador (Google Maps, Instagram só leitura), planilha |
| Dev | 2-desenvolvedor.md | terminal, Python, wrangler, navegador pra conferir |
| Redator | 3-redator.md | planilha |
| Atendimento | 4-atendimento.md | planilha (opcional) |
| Revisor | 5-revisor.md | navegador, planilha |

## O fluxo
1. Você pede ao **Prospector**: "acha 10 barbearias em Fortaleza sem site".
2. Prospector → **Dev**: linhas com "Demo a fazer".
3. Dev → **Redator**: demos publicadas.
4. Redator → **Revisor**: mensagens e dias prontos.
5. Revisor → você: lista do que está pronto pra enviar.
6. Você envia à mão pelo celular (botões das colunas Q e L).
7. Cliente respondeu → você cola no **Atendimento** e ele te dá a resposta.

## Antes de usar
- Confira a licença do OpenBot. Alguns sites dizem que ele é "PolyForm Noncommercial", que não permite uso comercial. Se for isso, usar no trabalho da Kazama pode não estar liberado.
- O Google Sheets precisa estar acessível pros agentes (conector do Google ou o navegador logado na conta dona da planilha).
- Nenhum agente envia WhatsApp. Se algum tentar abrir o WhatsApp Web, pare ele.
