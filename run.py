"""
Entry point to run the Dress To AI Call Answerer server.

Usage:
    python run.py
"""

import uvicorn

from app.config.settings import settings

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=settings.app_port,
        reload=settings.app_env == "development",
    )
