"""Точка входа для CentauraBot."""
from __future__ import annotations

import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import BotCommand

from config import Config, load_config
from handlers import router


async def _set_commands(bot: Bot) -> None:
    await bot.set_my_commands(
        [
            BotCommand(command="start", description="Запустить бота"),
            BotCommand(command="menu", description="Главное меню"),
            BotCommand(command="about", description="О мессенджере Centaura"),
            BotCommand(command="features", description="Возможности"),
            BotCommand(command="roadmap", description="Дорожная карта"),
            BotCommand(command="updates", description="Последние обновления"),
            BotCommand(command="contacts", description="Контакты и ссылки"),
            BotCommand(command="help", description="Справка"),
        ]
    )


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)-7s | %(name)s | %(message)s",
    )

    cfg: Config = load_config()

    bot = Bot(
        token=cfg.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher()
    dp.include_router(router)

    await _set_commands(bot)

    logging.info("CentauraBot запущен. Поехали 🚀")
    try:
        await dp.start_polling(bot, cfg=cfg)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logging.info("Остановлено пользователем.")
