# Time Kazama nas sessões do Claude Code (nuvem + PC)

Este arquivo vale por cima dos outros quando o time roda em sessões do Claude Code.

## Quem roda onde
| Sessão | Onde | Por quê |
|---|---|---|
| **Coordenador (PC)** | PC do Lucas | Visão geral, atendimento, confere tudo que volta. |
| **Coordenador (nuvem)** | Nuvem | O mesmo papel, pro Lucas usar pelo celular. |
| **Prospector** | Nuvem | Google Maps e busca na web, sem login. |
| **Prospector (PC)** | PC do Lucas | Só pro piloto do Instagram, que precisa de login. Abrir quando a tarefa chegar. |
| **Dev (molde)** | Nuvem | Monta as demos com fotos do Google por URL. Não publica. |
| **Redator** | Nuvem | Só planilha. |
| **Revisor** | Nuvem | Planilha e navegador sem login. |
| **Mídia** | PC do Lucas | Logo e posts do Instagram, fotos baixadas, publicação no Cloudflare. |

### Modelo de cada sessão
| Sessão | Modelo | Esforço | Motivo |
|---|---|---|---|
| Coordenador (PC) | Opus | médio | decide, confere tudo e faz o atendimento de venda |
| Coordenador (nuvem) | Sonnet | médio | distribui tarefas e faz atendimento pelo celular |
| Prospector | Sonnet | médio | navega e julga o gancho; não pode inventar dado |
| Dev (molde) | Opus | médio | código e layout do site |
| Redator | Haiku | alto | segue modelo pronto; o Revisor confere |
| Revisor | Opus | médio | última barreira antes do cliente |
| Mídia | Sonnet | médio | tarefa mecânica: baixar, gerar, publicar |

A nuvem não tem a pasta `img/`, o login do Cloudflare nem o Instagram logado. Por isso a publicação e as imagens ficam com a Mídia.

## Quadro do time: aba "Time" da planilha
As sessões da nuvem não conseguem avisar umas às outras. Toda passagem de tarefa fica registrada na aba **Time**:

| Data | Para | Tarefa | Linhas | Status | Resultado / pendência | Atualizado por |
|---|---|---|---|---|---|---|

- Status: A fazer, Fazendo, Feito, Travado.
- O Coordenador (PC ou nuvem) escreve a tarefa como "A fazer". O agente, quando é chamado, procura as linhas com o nome dele e Status "A fazer", muda pra "Fazendo" e, no fim, pra "Feito" com o resultado em 1 ou 2 linhas.
- Não apague linhas do quadro. Tarefa cancelada vira "Feito" com "cancelada" no resultado.
- Um agente só age quando alguém abre a sessão dele e pede: "pega tua tarefa na aba Time".

## Fluxo de uma demo
1. **Prospector** (nuvem): coloca os negócios na Prospecção com G = "Demo a fazer" e entrega o **pacote mastigado** de cada um (dados, serviços, fotos, @ do Instagram e depoimentos), como está em `1-prospector.md`. O Dev não pesquisa nada.
2. **Coordenador**: escolhe os melhores e cria a tarefa do Dev no quadro.
3. **Dev (molde)** (nuvem): gera as pastas das demos usando as fotos do Google por URL (o modo que não precisa de `img/`), faz commit numa branch `demos/<assunto>` e dá push dessa branch. Não mexe no `main` e não publica. Em G escreve "Molde pronto (branch demos/...)" e anota em J o que falta de imagem (logo, posts do Instagram).
4. **Mídia** (PC): junta a branch no `main`, pega a logo e os posts do Instagram e baixa as fotos pra `img/`, gera de novo com as imagens locais, monta o `dist/`, publica, confere e coloca o link em G.
5. **Redator** (nuvem): K, O e P.
6. **Revisor** (nuvem): confere e marca "Revisado em [data]" em J.
7. **Lucas**: envia à mão pelo celular.

## Git
- Nuvem: cada sessão trabalha numa branch própria e dá push só dela. Nunca no `main`, nunca PR sem o Lucas pedir.
- PC: só a Mídia e o Coordenador (PC) juntam as branches no `main`. O push do `main` é sempre decisão do Lucas.
- O repositório é público: nada de dado pessoal, chave Pix, token ou credencial em arquivo.
