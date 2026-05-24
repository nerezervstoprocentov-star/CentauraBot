"""Конфигурация бота. Загружает значения из переменных окружения / .env файла."""
from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Config:
    bot_token: str
    channel_username: str
    channel_url: str
    website_url: str
    github_url: str
    support_url: str


def _require(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Не задана переменная окружения {name}. "
            f"Создай .env по образцу .env.example."
        )
    return value


def load_config() -> Config:
    return Config(
        bot_token=_require("BOT_TOKEN"),
        channel_username=_require("CHANNEL_USERNAME"),
        channel_url=os.getenv("CHANNEL_URL", "https://t.me/centaura_news"),
        website_url=os.getenv("WEBSITE_URL", "https://centaura.app"),
        github_url=os.getenv("GITHUB_URL", "https://github.com/centaura"),
        support_url=os.getenv("SUPPORT_URL", "https://t.me/centaura_support"),
    )
