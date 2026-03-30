"""
Twilio Voice webhook routes for the Dress To AI Call Answerer.

Flow:
1. /voice/answer    — Twilio calls this when a new call comes in → greets + gathers speech
2. /voice/gather    — Twilio calls this with transcribed speech → AI responds + gathers again
3. /voice/status    — Twilio calls this on call status changes → cleanup
"""

from fastapi import APIRouter, Form, Response
from twilio.twiml.voice_response import Gather, VoiceResponse

from app.config.settings import settings
from app.services.ai_agent import (
    clear_conversation,
    generate_fallback,
    generate_goodbye,
    generate_greeting,
    generate_response,
    generate_transfer_message,
)

router = APIRouter(prefix="/voice", tags=["voice"])

# Twilio voice settings for Brazilian Portuguese female voice
VOICE_CONFIG = {
    "voice": "Polly.Camila",  # Amazon Polly Brazilian Portuguese female voice
    "language": "pt-BR",
}

GATHER_CONFIG = {
    "input": "speech",
    "language": "pt-BR",
    "speechTimeout": "auto",
    "speechModel": "phone_call",
}


def _build_gather_response(text: str, action_url: str = "/voice/gather") -> str:
    """Build a TwiML response that speaks text and gathers next speech input."""
    response = VoiceResponse()
    gather = Gather(
        action=action_url,
        **GATHER_CONFIG,
    )
    gather.say(text, **VOICE_CONFIG)
    response.append(gather)

    # If caller doesn't say anything, prompt them
    response.say(
        "Ainda está aí? Se precisar de algo, é só falar.",
        **VOICE_CONFIG,
    )
    # Give another chance
    gather2 = Gather(
        action=action_url,
        **GATHER_CONFIG,
    )
    gather2.say(
        "Se quiser encerrar, pode desligar a qualquer momento.",
        **VOICE_CONFIG,
    )
    response.append(gather2)

    # Final goodbye if still no input
    response.say(generate_goodbye(), **VOICE_CONFIG)
    response.hangup()

    return str(response)


@router.post("/answer")
async def answer_call(
    CallSid: str = Form(""),
    From: str = Form(""),
    To: str = Form(""),
):
    """
    Entry point — Twilio calls this when an incoming call is received.
    Greets the caller and starts listening for speech.
    """
    greeting = generate_greeting()
    twiml = _build_gather_response(greeting)
    return Response(content=twiml, media_type="application/xml")


@router.post("/gather")
async def gather_speech(
    CallSid: str = Form(""),
    SpeechResult: str = Form(""),
    Confidence: float = Form(0.0),
):
    """
    Called by Twilio after speech is captured and transcribed.
    Sends the transcription to the AI agent and speaks back the response.
    """
    response = VoiceResponse()

    # No speech detected
    if not SpeechResult or not SpeechResult.strip():
        twiml = _build_gather_response(generate_fallback())
        return Response(content=twiml, media_type="application/xml")

    user_text = SpeechResult.strip().lower()

    # Check for transfer keywords
    transfer_keywords = ["atendente", "humano", "pessoa", "transferir", "operador", "operadora"]
    if any(kw in user_text for kw in transfer_keywords):
        response.say(generate_transfer_message(), **VOICE_CONFIG)
        response.dial(settings.dressto_sac_phone)
        return Response(content=str(response), media_type="application/xml")

    # Check for goodbye keywords
    goodbye_keywords = ["tchau", "obrigada", "obrigado", "encerrar", "até logo", "bye"]
    if any(kw in user_text for kw in goodbye_keywords):
        response.say(generate_goodbye(), **VOICE_CONFIG)
        response.hangup()
        clear_conversation(CallSid)
        return Response(content=str(response), media_type="application/xml")

    # Generate AI response
    ai_response = await generate_response(CallSid, SpeechResult.strip())

    twiml = _build_gather_response(ai_response)
    return Response(content=twiml, media_type="application/xml")


@router.post("/status")
async def call_status(
    CallSid: str = Form(""),
    CallStatus: str = Form(""),
):
    """
    Called by Twilio on call status changes (ringing, in-progress, completed, etc.).
    Used for cleanup.
    """
    if CallStatus in ("completed", "failed", "busy", "no-answer", "canceled"):
        clear_conversation(CallSid)

    return Response(content="<Response/>", media_type="application/xml")
