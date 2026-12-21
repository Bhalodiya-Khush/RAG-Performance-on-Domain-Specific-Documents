"""Application configuration loaded with Pydantic Settings."""
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


PROJECT_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    """Environment-backed application settings."""

    app_name: str = "RAG Performance on Domain-Specific Documents"
    app_env: str = "development"
    backend_host: str = "127.0.0.1"
    backend_port: int = 8000
    frontend_url: str = "http://localhost:5173"
    google_api_key: str = ""
    gemini_model: str = ""
    hf_token: str = ""
    llama_model_id: str = ""
    mongodb_uri: str = "mongodb://localhost:27017"
    mongodb_database: str = "rag_performance"
    chroma_persist_directory: str = "./storage/chromadb"
    upload_directory: str = "./data/uploads"
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    reranker_model: str = "cross-encoder/ms-marco-MiniLM-L-6-v2"
    chunk_size: int = 500
    chunk_overlap: int = 50
    retrieval_top_k: int = 10
    rerank_top_k: int = 5
    legal_adapter_path: str = "./fine_tuning/adapters/legal"
    medical_adapter_path: str = "./fine_tuning/adapters/medical"
    technology_adapter_path: str = "./fine_tuning/adapters/technology"
    max_upload_size_mb: int = 20
    log_level: str = "INFO"

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    def resolve_path(self, configured_path: str) -> Path:
        """Resolve project-relative storage paths."""
        path = Path(configured_path)
        return path if path.is_absolute() else (PROJECT_ROOT / path).resolve()


settings = Settings()
