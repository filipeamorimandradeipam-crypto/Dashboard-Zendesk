# Dress To — AI Call Answerer (Sofia)

Assistente virtual de atendimento telefônico com IA para a **Dress To**, marca de moda feminina do Rio de Janeiro.

## O que é

A **Sofia** é uma atendente virtual feminina que responde ligações telefônicas de clientes da Dress To. Ela usa IA (Claude/Anthropic) para entender perguntas faladas e responder de forma natural e acolhedora em português brasileiro.

### Funcionalidades

- **Atendimento por voz** — Recebe ligações via Twilio, transcreve a fala e responde com voz feminina brasileira (Amazon Polly Camila)
- **Chat por texto** — API REST para integração com widgets de chat web ou WhatsApp
- **Base de conhecimento completa** — Pedidos, pagamentos, entregas, trocas/devoluções e produtos
- **Transferência para humano** — Detecta quando a cliente pede atendente humano e transfere
- **Conversa contextual** — Mantém o histórico da ligação para respostas mais naturais

## Arquitetura

```
Ligação → Twilio → /voice/answer (saudação)
                  → /voice/gather (loop de conversa)
                      ↓
                  Transcrição de fala (Twilio)
                      ↓
                  Claude AI (resposta inteligente)
                      ↓
                  Amazon Polly Camila (voz feminina pt-BR)
                      ↓
                  Resposta falada para a cliente
```

## Setup

### 1. Instale as dependências

```bash
pip install -r requirements.txt
```

### 2. Configure as variáveis de ambiente

```bash
cp .env.example .env
# Edite o .env com suas credenciais
```

Variáveis necessárias:
- `TWILIO_ACCOUNT_SID` — SID da conta Twilio
- `TWILIO_AUTH_TOKEN` — Token de autenticação Twilio
- `TWILIO_PHONE_NUMBER` — Número Twilio (formato +55...)
- `ANTHROPIC_API_KEY` — Chave de API da Anthropic (Claude)
- `APP_BASE_URL` — URL pública do servidor (para webhooks Twilio)

### 3. Inicie o servidor

```bash
python run.py
```

O servidor inicia em `http://localhost:8000`. Documentação da API em `/docs`.

### 4. Configure o Twilio

No painel do Twilio, configure o número de telefone:
- **Voice webhook URL:** `https://seu-dominio.com/voice/answer` (POST)
- **Status callback URL:** `https://seu-dominio.com/voice/status` (POST)

Para desenvolvimento local, use [ngrok](https://ngrok.com):
```bash
ngrok http 8000
```

## Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| `GET` | `/` | Info do serviço |
| `GET` | `/health` | Health check |
| `POST` | `/voice/answer` | Webhook Twilio — atende ligação |
| `POST` | `/voice/gather` | Webhook Twilio — processa fala |
| `POST` | `/voice/status` | Webhook Twilio — status da ligação |
| `GET` | `/chat/greeting` | Saudação para chat |
| `POST` | `/chat/message` | Enviar mensagem de chat |

## Sobre a Sofia

A Sofia é a persona da IA:
- **Nome:** Sofia
- **Tom:** Simpática, acolhedora, profissional, com toque carioca
- **Voz:** Amazon Polly Camila (pt-BR feminina)
- **Conhecimento:** Base completa de FAQ da Dress To (pedidos, pagamentos, entregas, trocas, produtos)
- **Transferência:** Detecta pedidos por atendente humano e transfere para o SAC

## Contatos Dress To

- **SAC:** 0800-021-8081
- **WhatsApp:** (21) 2626-5616
- **E-mail:** atendimento@dressto.com.br
- **Horário:** Seg-Sex, 09h–18h
