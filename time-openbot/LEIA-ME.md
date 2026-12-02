# Time Kazama no OpenBot

## Como montar
Para cada agente, crie um agente novo no OpenBot com:
- **Nome:** o sugerido no arquivo (Coordenador, Prospector, Dev, Redator, Atendimento, Revisor).
- **Instruções:** o texto inteiro de `0-regras-do-time.md` + o texto do arquivo do agente.
- **Workspace / pasta:** D:\pclientes, pra todos lerem o repositório e o PASSAGEM-PROSPECCAO.md.
- **Provedor:** a sua assinatura do Claude (se o OpenBot aceitar), pra não ter custo extra.

| Agente | Arquivo | Precisa de |
|---|---|---|
| Coordenador | 6-coordenador.md | planilha, falar com os outros agentes |
| Prospector | 1-prospector.md | navegador (Google Maps, Instagram só leitura), planilha |
| Dev | 2-desenvolvedor.md | terminal, Python, wrangler, navegador pra conferir |
| Redator | 3-redator.md | planilha |
| Atendimento | 4-atendimento.md | planilha (opcional) |
| Revisor | 5-revisor.md | navegador, planilha |

## O fluxo
1. Você pede ao **Coordenador**: "quero 10 demos de barbearia em Fortaleza até quinta".
2. O Coordenador manda cada etapa pro agente certo e recebe o retorno de cada um: **Prospector** (acha os negócios) → **Dev** (faz as demos) → **Redator** (mensagens e dia) → **Revisor** (confere). Os agentes não passam tarefa direto uns pros outros.
3. O Coordenador te manda um resumo por dia: o que enviar hoje, quem respondeu, o que precisa de você e o andamento.
4. Você envia à mão pelo celular (botões das colunas Q e L).
5. Cliente respondeu → você cola no **Atendimento** e ele te dá a resposta. Fechamento ele avisa na hora.

Preço, desconto, envio, fechamento, Pix, GitHub e qualquer gasto continuam sendo decisão sua.

## Antes de usar
- Confira a licença do OpenBot. Alguns sites dizem que ele é "PolyForm Noncommercial", que não permite uso comercial. Se for isso, usar no trabalho da Kazama pode não estar liberado.
- O Google Sheets precisa estar acessível pros agentes (conector do Google ou o navegador logado na conta dona da planilha).
- Nenhum agente envia WhatsApp. Se algum tentar abrir o WhatsApp Web, pare ele.
