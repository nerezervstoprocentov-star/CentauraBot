import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import BotCommand

from config import Config, load_config
from handlers import router


async def setup_bot_commands(bot: Bot) -> None:
    commands = [
        BotCommand(command="start", description="🚀 Главное меню"),
        BotCommand(command="about", description="📖 О мессенджере"),
        BotCommand(command="features", description="⚡ Фичи Centaura"),
        BotCommand(command="security", description="🔐 Криптография"),
        BotCommand(command="roadmap", description="🗺 Дорожная карта"),
        BotCommand(command="updates", description="📰 Обновления"),
        BotCommand(command="help", description="ℹ️ Помощь"),
    ]
    await bot.set_my_commands(commands)


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )

    config = load_config()

    bot = Bot(
        token=config.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher()
    dp["config"] = config
    dp.include_router(router)

    await setup_bot_commands(bot)

    logging.info("Centaura bot started")
    try:
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await bot.session.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logging.info("Centaura bot stopped")
