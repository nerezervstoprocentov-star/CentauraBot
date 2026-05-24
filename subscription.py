from aiogram import Bot
from aiogram.exceptions import TelegramBadRequest, TelegramForbiddenError


ALLOWED_STATUSES = {"creator", "administrator", "member", "owner"}


async def is_user_subscribed(bot: Bot, channel: str, user_id: int) -> bool:
    """Проверяет, что пользователь подписан на канал.

    Бот должен быть админом канала (или хотя бы иметь доступ к getChatMember).
    Если канал недоступен — считаем не подписан, без падения.
    """
    try:
        member = await bot.get_chat_member(chat_id=channel, user_id=user_id)
    except (TelegramBadRequest, TelegramForbiddenError):
        return False
    return member.status in ALLOWED_STATUSES
