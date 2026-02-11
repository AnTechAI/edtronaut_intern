"""Application configuration loaded from environment variables."""

import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Central settings for the AI Co-Worker Engine."""

    # LLM — Google Gemini via OpenAI-compatible endpoint
    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY", "")

    @property
    def LLM_API_KEY(self) -> str:
        return self.GOOGLE_API_KEY

    LLM_BASE_URL: str = "https://generativelanguage.googleapis.com/v1beta/openai/"
    LLM_MODEL: str = os.getenv("LLM_MODEL", "gemini-2.0-flash")
    LLM_FAST_MODEL: str = os.getenv("LLM_FAST_MODEL", "gemini-2.0-flash")

    # Embeddings — local sentence-transformers model
    EMBEDDING_MODEL: str = os.getenv("EMBEDDING_MODEL", "Qwen/Qwen3-Embedding-8B")

    # RAG
    KNOWLEDGE_BASE_DIR: str = os.getenv("KNOWLEDGE_BASE_DIR", "knowledge_base")
    RAG_TOP_K: int = int(os.getenv("RAG_TOP_K", "3"))
    RAG_CHUNK_SIZE: int = int(os.getenv("RAG_CHUNK_SIZE", "500"))
    RAG_CHUNK_OVERLAP: int = int(os.getenv("RAG_CHUNK_OVERLAP", "100"))

    # State
    MAX_RECENT_MESSAGES: int = int(os.getenv("MAX_RECENT_MESSAGES", "20"))

    # Director
    STUCK_TURN_THRESHOLD: int = int(os.getenv("STUCK_TURN_THRESHOLD", "5"))
    HINT_COOLDOWN_TURNS: int = int(os.getenv("HINT_COOLDOWN_TURNS", "3"))


settings = Settings()
