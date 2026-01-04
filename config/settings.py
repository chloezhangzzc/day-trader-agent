"""
Application configuration settings
"""

import os
from dotenv import load_dotenv

load_dotenv(override=True)


class Settings:
    """Application settings"""
    
    # OpenAI
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    
    # Optional API Keys
    BRAVE_API_KEY = os.getenv("BRAVE_API_KEY")
    POLYGON_API_KEY = os.getenv("POLYGON_API_KEY")
    POLYGON_PLAN = os.getenv("POLYGON_PLAN", "free")
    
    # Multi-model support
    DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    GROK_API_KEY = os.getenv("GROK_API_KEY")
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    
    # Trading system settings
    RUN_EVERY_N_MINUTES = int(os.getenv("RUN_EVERY_N_MINUTES", "60"))
    RUN_EVEN_WHEN_MARKET_IS_CLOSED = (
        os.getenv("RUN_EVEN_WHEN_MARKET_IS_CLOSED", "false").strip().lower() == "true"
    )
    USE_MANY_MODELS = os.getenv("USE_MANY_MODELS", "false").strip().lower() == "true"
    
    # Default model
    DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "gpt-4o-mini")
    
    @classmethod
    def validate(cls):
        """Validate required settings"""
        if not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is required")
        return True

