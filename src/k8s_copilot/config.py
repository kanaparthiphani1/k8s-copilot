from functools import lru_cache
from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", frozen=True)

    qdrant_url: str = "http://localhost:6333"
    qdrant_api_key: SecretStr  # required: startup fails if missing
    qdrant_collection_alias: str = "k8s_docs"
    embedding_model: str = "BAAI/bge-small-en-v1.5"
    raw_data_dir: Path = Path("data/raw")
    sources_file: Path = Path("config/sources.yaml")
    runs_dir: Path = Path("data/runs")
    log_level: str = "INFO"


@lru_cache
def get_settings() -> Settings:
    return Settings()  # pyright: ignore[reportCallIssue]
