import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Config:
    bot_token: str
    channel_username: str
    channel_url: str
    admin_id: int


def load_config() -> Config:
    token = os.getenv("BOT_TOKEN", "").strip()
    if not token:
        raise RuntimeError("BOT_TOKEN не задан. Создай .env по образцу .env.example")

    channel_username = os.getenv("CHANNEL_USERNAME", "@centaura_channel").strip()
    if not channel_username.startswith("@"):
        channel_username = "@" + channel_username

    channel_url = os.getenv(
        "CHANNEL_URL",
        f"https://t.me/{channel_username.lstrip('@')}",
    ).strip()

    admin_raw = os.getenv("ADMIN_ID", "0").strip()
    try:
        admin_id = int(admin_raw)
    except ValueError:
        admin_id = 0

    return Config(
        bot_token=token,
        channel_username=channel_username,
        channel_url=channel_url,
        admin_id=admin_id,
    )
