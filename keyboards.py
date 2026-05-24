from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def main_menu(channel_url: str) -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="📖 О мессенджере", callback_data="menu:about")
    kb.button(text="⚡ Фичи", callback_data="menu:features")
    kb.button(text="🔐 Безопасность", callback_data="menu:security")
    kb.button(text="🗺 Дорожная карта", callback_data="menu:roadmap")
    kb.button(text="📰 Обновления", callback_data="menu:updates")
    kb.button(text="💬 Контакты", callback_data="menu:contact")
    kb.button(text="📢 Подписаться на канал", url=channel_url)
    kb.adjust(2, 2, 2, 1)
    return kb.as_markup()


def back_menu() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="⬅️ Назад в меню", callback_data="menu:home")
    return kb.as_markup()


def subscribe_gate(channel_url: str) -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="📢 Подписаться на канал", url=channel_url)
    kb.button(text="✅ Я подписался — проверить", callback_data="check:sub")
    kb.button(text="⬅️ Назад в меню", callback_data="menu:home")
    kb.adjust(1, 1, 1)
    return kb.as_markup()


def updates_view(channel_url: str) -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="📢 Открыть канал", url=channel_url)
    kb.button(text="⬅️ Назад в меню", callback_data="menu:home")
    kb.adjust(1, 1)
    return kb.as_markup()
