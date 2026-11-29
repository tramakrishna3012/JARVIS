"""
Application Configuration
"""

from typing import List, Any
import json
import logging
import secrets
from pydantic import field_validator, model_validator
from pydantic_settings import BaseSettings
from functools import lru_cache

_PLACEHOLDER_JWT_SECRET = "your-super-secret-jwt-key-change-in-production"


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # Application
    APP_NAME: str = "JARVIS"
    DEBUG: bool = False
    
    # Database
    DATABASE_URL: str = "postgresql+asyncpg://localhost/jarvis"
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379"
    
    # Security
    JWT_SECRET: str = _PLACEHOLDER_JWT_SECRET
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # CORS - Include all Vercel deployment patterns
    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "https://jarvis.vercel.app",
        "https://jarvis-nine-rose.vercel.app",
        "https://*.vercel.app",
    ]
    
    # Google Gemini
    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-1.5-pro"
    
    # Email (SMTP)
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USER: str = ""
    SMTP_PASSWORD: str = ""
    
    # Email (IMAP)
    IMAP_HOST: str = "imap.gmail.com"
    IMAP_PORT: int = 993
    IMAP_USER: str = ""
    IMAP_PASSWORD: str = ""
    
    # LinkedIn OAuth
    LINKEDIN_CLIENT_ID: str = ""
    LINKEDIN_CLIENT_SECRET: str = ""
    LINKEDIN_REDIRECT_URI: str = ""
    
    # Job Matching
    MIN_SKILL_MATCH_THRESHOLD: float = 0.6
    
    @field_validator("CORS_ORIGINS", mode="before")
    @classmethod
    def parse_cors(cls, v: Any) -> List[str]:
        try:
            if isinstance(v, str):
                v = v.strip()
                # Try JSON parsing
                if v.startswith("[") and v.endswith("]"):
                    try:
                         # Handle common user error: single quotes
                        v_fixed = v.replace("'", '"') 
                        return json.loads(v_fixed)
                    except json.JSONDecodeError:
                        pass
                # Fallback to comma separation
                return [i.strip() for i in v.split(",") if i.strip()]
            elif isinstance(v, list):
                return v
        except Exception as e:
            print(f"CORS CONFIG ERROR: {e}. Fallback to wildcard.")
        
        # Absolute fallback to prevent crash
        return ["*"]

    @model_validator(mode="after")
    def ensure_jwt_secret(self) -> "Settings":
        # Never sign tokens with the public placeholder secret: anyone could forge them.
        # Without a configured secret, use a random per-process one (tokens reset on restart).
        if self.JWT_SECRET == _PLACEHOLDER_JWT_SECRET or len(self.JWT_SECRET) < 32:
            logging.getLogger(__name__).warning(
                "JWT_SECRET is missing or too short; using a random per-process secret. "
                "Set JWT_SECRET (32+ chars) in the environment so sessions survive restarts."
            )
            self.JWT_SECRET = secrets.token_urlsafe(48)
        return self

    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance"""
    return Settings()


settings = get_settings()
