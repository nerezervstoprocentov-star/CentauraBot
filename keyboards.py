"""Inline-клавиатуры бота."""
from __future__ import annotations

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from config import Config


def main_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🛰 О мессенджере", callback_data="about"),
                InlineKeyboardButton(text="✨ Возможности", callback_data="features"),
            ],
            [
                InlineKeyboardButton(text="🗺 Дорожная карта", callback_data="roadmap"),
                InlineKeyboardButton(text="📰 Обновления", callback_data="updates"),
            ],
            [
                InlineKeyboardButton(text="📡 Контакты", callback_data="contacts"),
            ],
        ]
    )


def back_to_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="⬅️ В меню", callback_data="menu")]
        ]
    )


def subscribe_keyboard(cfg: Config) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📰 Открыть канал", url=cfg.channel_url)],
            [InlineKeyboardButton(text="Я подписался ✅", callback_data="check_sub")],
            [InlineKeyboardButton(text="⬅️ В меню", callback_data="menu")],
        ]
    )


def contacts_keyboard(cfg: Config) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🌐 Сайт", url=cfg.website_url)],
            [InlineKeyboardButton(text="📰 Канал", url=cfg.channel_url)],
            [InlineKeyboardButton(text="🐙 GitHub", url=cfg.github_url)],
            [InlineKeyboardButton(text="💬 Поддержка", url=cfg.support_url)],
            [InlineKeyboardButton(text="⬅️ В меню", callback_data="menu")],
        ]
    )
