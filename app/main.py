"""
Dress To AI Call Answerer — Main FastAPI Application

A female AI-powered call answering system for Dress To (dressto.com),
a fashion brand from Rio de Janeiro. The AI agent "Sofia" handles
incoming customer calls using Twilio voice webhooks and Claude AI.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.config.settings import settings
from app.routes import chat, health, voice

app = FastAPI(
    title="Dress To AI Call Answerer",
    description=(
        "Sofia — Assistente virtual de atendimento ao cliente da Dress To. "
        "Sistema de atendimento telefônico inteligente com IA."
    ),
    version="1.0.0",
)

# CORS for web chat widget
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://www.dressto.com.br",
        "https://dressto.com.br",
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static files (help page, etc.)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Routes
app.include_router(health.router)
app.include_router(voice.router)
app.include_router(chat.router)


@app.get("/")
async def root():
    return {
        "service": "Dress To AI Call Answerer",
        "agent": "Sofia",
        "version": "1.0.0",
        "docs": "/docs",
    }
