from __future__ import annotations

from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    api_keys: list[str]
    channels: list[str]
    proxy_url: str | None
    db_path: str


def _csv_env(name: str) -> list[str]:
    raw = os.getenv(name, "").strip()
    if not raw:
        return []
    return [item.strip() for item in raw.split(",") if item.strip()]


def load_settings() -> Settings:
    return Settings(
        api_keys=_csv_env("YT_API_KEYS"),
        channels=_csv_env("YT_CHANNELS"),
        proxy_url=os.getenv("YT_PROXY_URL") or None,
        db_path=os.getenv("YT_DB_PATH", "data/processed/youtube_scrape.db"),
    )
