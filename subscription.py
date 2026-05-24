"""Проверка подписки пользователя на канал."""
from __future__ import annotations

import logging

from aiogram import Bot
from aiogram.exceptions import TelegramBadRequest, TelegramForbiddenError

log = logging.getLogger(__name__)

_SUBSCRIBED_STATUSES = {"creator", "administrator", "member"}


async def is_subscribed(bot: Bot, channel: str, user_id: int) -> bool:
    """Возвращает True, если пользователь состоит в канале.

    Бот должен быть админом канала, иначе Telegram вернёт ошибку.
    """
    try:
        member = await bot.get_chat_member(chat_id=channel, user_id=user_id)
    except (TelegramBadRequest, TelegramForbiddenError) as exc:
        log.warning("Не удалось проверить подписку %s на %s: %s", user_id, channel, exc)
        return False
    return member.status in _SUBSCRIBED_STATUSES
