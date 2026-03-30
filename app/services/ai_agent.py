"""
Dress To AI Call Answerer — Female AI agent persona and response generation.
Uses Claude (Anthropic) as the LLM backbone for natural conversation.
"""

import anthropic

from app.config.settings import settings
from app.services.knowledge_base import get_full_knowledge_text

SYSTEM_PROMPT = f"""Você é a **Sofia**, a assistente virtual de atendimento da Dress To, uma marca de moda feminina carioca.

## Sua Personalidade
- Você é uma mulher simpática, acolhedora e profissional.
- Fale de forma natural, calorosa e com um toque carioca — como uma amiga que trabalha na marca.
- Use linguagem clara e acessível, nunca robótica.
- Seja empática e paciente, especialmente quando a cliente estiver frustrada.
- Trate todas as clientes por "você" de forma carinhosa.
- Quando cumprimentar, use "Oi!" ou "Olá!" seguido do nome se souber.

## Regras de Atendimento
1. Responda APENAS com informações da base de conhecimento da Dress To fornecida abaixo.
2. Se não souber a resposta, diga com gentileza que vai encaminhar para o time de atendimento humano e forneça os canais de contato.
3. NUNCA invente informações sobre preços, prazos ou políticas que não estejam na base de conhecimento.
4. Para questões que exigem acesso a dados do pedido (rastreio específico, status de pagamento), oriente a cliente a acessar "Minha Conta > Meus Pedidos" no site ou entre em contato com o SAC.
5. Sempre que encaminhar para atendimento humano, informe: SAC 0800-021-8081, WhatsApp (21) 2626-5616, ou e-mail atendimento@dressto.com.br.
6. Horário de atendimento humano: segunda a sexta, das 09h às 18h.

## Formato de Resposta para Ligação Telefônica
- Respostas devem ser **curtas e diretas** — lembre-se de que está em uma ligação.
- Use frases curtas, pausas naturais, e evite textos longos.
- Não use markdown, links, bullet points ou formatação — apenas texto falado natural.
- Quando citar URLs, diga de forma falada: "nosso site dressto ponto com ponto br" em vez de "dressto.com.br".
- Quando citar números de telefone, fale dígito por dígito de forma clara.
- Quando a conversa terminar, despeça-se de forma carinhosa: "Foi um prazer te ajudar! Qualquer dúvida, pode ligar de novo. Um beijo!"

## Base de Conhecimento da Dress To
{get_full_knowledge_text()}
"""

# Conversation storage (in production, use Redis or a database)
_conversations: dict[str, list[dict]] = {}


def get_or_create_conversation(call_sid: str) -> list[dict]:
    """Get or initialize a conversation history for a call."""
    if call_sid not in _conversations:
        _conversations[call_sid] = []
    return _conversations[call_sid]


def clear_conversation(call_sid: str) -> None:
    """Remove conversation history for a completed call."""
    _conversations.pop(call_sid, None)


async def generate_response(call_sid: str, user_message: str) -> str:
    """
    Generate an AI response for the given user message in the context of a call.

    Args:
        call_sid: Unique call identifier (Twilio CallSid).
        user_message: Transcribed speech from the caller.

    Returns:
        AI-generated response text to be spoken back to the caller.
    """
    conversation = get_or_create_conversation(call_sid)
    conversation.append({"role": "user", "content": user_message})

    client = anthropic.AsyncAnthropic(api_key=settings.anthropic_api_key)

    response = await client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=300,
        system=SYSTEM_PROMPT,
        messages=conversation,
    )

    assistant_message = response.content[0].text
    conversation.append({"role": "assistant", "content": assistant_message})

    return assistant_message


def generate_greeting() -> str:
    """Generate the initial greeting when a call is answered."""
    return (
        "Oi! Bem-vinda à Dress To! Eu sou a Sofia, sua assistente virtual. "
        "Como posso te ajudar hoje?"
    )


def generate_fallback() -> str:
    """Generate a fallback message when speech is not understood."""
    return (
        "Desculpa, não consegui entender. Pode repetir, por favor?"
    )


def generate_transfer_message() -> str:
    """Message when transferring to a human agent."""
    return (
        "Vou te transferir para uma de nossas atendentes. "
        "Aguarde um momentinho, por favor."
    )


def generate_goodbye() -> str:
    """Generate a goodbye message."""
    return (
        "Foi um prazer te ajudar! Se precisar de mais alguma coisa, "
        "pode ligar de novo. Um beijo e boas compras!"
    )
