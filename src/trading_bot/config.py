from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    ollama_base_url: str
    ollama_model: str
    sqlite_db_path: str
    request_timeout_seconds: int
    mcp_rate_limit_seconds: float


def load_settings(env_file: str | None = None) -> Settings:
    if env_file:
        load_dotenv(env_file)
    else:
        load_dotenv()

    project_root = Path(__file__).resolve().parents[2]
    default_db = project_root / "data" / "evolution.db"

    return Settings(
        ollama_base_url=os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434"),
        ollama_model=os.getenv("OLLAMA_MODEL", "gemma3"),
        sqlite_db_path=os.getenv("SQLITE_DB_PATH", str(default_db)),
        request_timeout_seconds=int(os.getenv("REQUEST_TIMEOUT_SECONDS", "20")),
        mcp_rate_limit_seconds=float(os.getenv("MCP_RATE_LIMIT_SECONDS", "0.5")),
    )
