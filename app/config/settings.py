from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Twilio
    twilio_account_sid: str = ""
    twilio_auth_token: str = ""
    twilio_phone_number: str = ""

    # Anthropic (Claude AI)
    anthropic_api_key: str = ""

    # App
    app_base_url: str = "http://localhost:8000"
    app_port: int = 8000
    app_env: str = "development"

    # TTS
    tts_provider: str = "google"
    tts_language: str = "pt-BR"
    tts_voice_name: str = "pt-BR-Standard-A"

    # Dress To
    dressto_sac_phone: str = "08000218081"
    dressto_whatsapp: str = "552126265616"

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
