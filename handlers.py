"""Обработчики команд и callback-кнопок бота."""
from __future__ import annotations

import logging

from aiogram import Bot, F, Router
from aiogram.enums import ParseMode
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import Command, CommandStart
from aiogram.types import CallbackQuery, Message

import texts
from config import Config
from keyboards import (
    back_to_menu,
    contacts_keyboard,
    main_menu,
    subscribe_keyboard,
)
from subscription import is_subscribed

log = logging.getLogger(__name__)

router = Router(name="centaura")


def _format_contacts(cfg: Config) -> str:
    return texts.CONTACTS.format(
        website=cfg.website_url,
        channel=cfg.channel_url,
        github=cfg.github_url,
        support=cfg.support_url,
    )


async def _safe_edit(message: Message, text: str, **kwargs) -> None:
    """edit_text игнорирует ошибку 'message is not modified'."""
    try:
        await message.edit_text(text, **kwargs)
    except TelegramBadRequest as exc:
        if "message is not modified" in str(exc).lower():
            return
        raise


# ---------------------------------------------------------------------------
# /start, /menu, /help
# ---------------------------------------------------------------------------

@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(
        texts.WELCOME,
        reply_markup=main_menu(),
        parse_mode=ParseMode.HTML,
        disable_web_page_preview=True,
    )


@router.message(Command("menu"))
async def cmd_menu(message: Message) -> None:
    await message.answer(
        texts.MENU_HINT,
        reply_markup=main_menu(),
        parse_mode=ParseMode.HTML,
    )


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    await message.answer(
        "<b>Команды:</b>\n"
        "/start — приветствие и меню\n"
        "/menu — открыть меню\n"
        "/about — о мессенджере\n"
        "/features — возможности\n"
        "/roadmap — дорожная карта\n"
        "/updates — последние обновления (нужна подписка)\n"
        "/contacts — контакты и ссылки",
        reply_markup=main_menu(),
        parse_mode=ParseMode.HTML,
    )


@router.message(Command("about"))
async def cmd_about(message: Message) -> None:
    await message.answer(
        texts.ABOUT,
        reply_markup=back_to_menu(),
        parse_mode=ParseMode.HTML,
        disable_web_page_preview=True,
    )


@router.message(Command("features"))
async def cmd_features(message: Message) -> None:
    await message.answer(
        texts.FEATURES,
        reply_markup=back_to_menu(),
        parse_mode=ParseMode.HTML,
    )


@router.message(Command("roadmap"))
async def cmd_roadmap(message: Message) -> None:
    await message.answer(
        texts.ROADMAP,
        reply_markup=back_to_menu(),
        parse_mode=ParseMode.HTML,
    )


@router.message(Command("contacts"))
async def cmd_contacts(message: Message, cfg: Config) -> None:
    await message.answer(
        _format_contacts(cfg),
        reply_markup=contacts_keyboard(cfg),
        parse_mode=ParseMode.HTML,
        disable_web_page_preview=True,
    )


@router.message(Command("updates"))
async def cmd_updates(message: Message, bot: Bot, cfg: Config) -> None:
    await _send_updates(message, bot, cfg)


# ---------------------------------------------------------------------------
# Меню (callback-кнопки)
# ---------------------------------------------------------------------------

@router.callback_query(F.data == "menu")
async def cb_menu(call: CallbackQuery) -> None:
    await _safe_edit(
        call.message,
        texts.MENU_HINT,
        reply_markup=main_menu(),
        parse_mode=ParseMode.HTML,
    )
    await call.answer()


@router.callback_query(F.data == "about")
async def cb_about(call: CallbackQuery) -> None:
    await _safe_edit(
        call.message,
        texts.ABOUT,
        reply_markup=back_to_menu(),
        parse_mode=ParseMode.HTML,
        disable_web_page_preview=True,
    )
    await call.answer()


@router.callback_query(F.data == "features")
async def cb_features(call: CallbackQuery) -> None:
    await _safe_edit(
        call.message,
        texts.FEATURES,
        reply_markup=back_to_menu(),
        parse_mode=ParseMode.HTML,
    )
    await call.answer()


@router.callback_query(F.data == "roadmap")
async def cb_roadmap(call: CallbackQuery) -> None:
    await _safe_edit(
        call.message,
        texts.ROADMAP,
        reply_markup=back_to_menu(),
        parse_mode=ParseMode.HTML,
    )
    await call.answer()


@router.callback_query(F.data == "contacts")
async def cb_contacts(call: CallbackQuery, cfg: Config) -> None:
    await _safe_edit(
        call.message,
        _format_contacts(cfg),
        reply_markup=contacts_keyboard(cfg),
        parse_mode=ParseMode.HTML,
        disable_web_page_preview=True,
    )
    await call.answer()


# ---------------------------------------------------------------------------
# Обновления (требуют подписки на канал)
# ---------------------------------------------------------------------------

async def _send_updates(message: Message, bot: Bot, cfg: Config) -> None:
    user_id = message.chat.id
    if not await is_subscribed(bot, cfg.channel_username, user_id):
        await message.answer(
            texts.SUBSCRIBE_REQUIRED.format(channel=cfg.channel_url),
            reply_markup=subscribe_keyboard(cfg),
            parse_mode=ParseMode.HTML,
            disable_web_page_preview=True,
        )
        return

    await message.answer(
        texts.UPDATES_HEADER.format(channel=cfg.channel_url)
        + "\n"
        + texts.UPDATES_PLACEHOLDER,
        reply_markup=back_to_menu(),
        parse_mode=ParseMode.HTML,
        disable_web_page_preview=True,
    )


@router.callback_query(F.data == "updates")
async def cb_updates(call: CallbackQuery, bot: Bot, cfg: Config) -> None:
    if not await is_subscribed(bot, cfg.channel_username, call.from_user.id):
        await _safe_edit(
            call.message,
            texts.SUBSCRIBE_REQUIRED.format(channel=cfg.channel_url),
            reply_markup=subscribe_keyboard(cfg),
            parse_mode=ParseMode.HTML,
            disable_web_page_preview=True,
        )
        await call.answer()
        return

    await _safe_edit(
        call.message,
        texts.UPDATES_HEADER.format(channel=cfg.channel_url)
        + "\n"
        + texts.UPDATES_PLACEHOLDER,
        reply_markup=back_to_menu(),
        parse_mode=ParseMode.HTML,
        disable_web_page_preview=True,
    )
    await call.answer()


@router.callback_query(F.data == "check_sub")
async def cb_check_sub(call: CallbackQuery, bot: Bot, cfg: Config) -> None:
    if await is_subscribed(bot, cfg.channel_username, call.from_user.id):
        await _safe_edit(
            call.message,
            texts.SUBSCRIBE_OK,
            reply_markup=main_menu(),
            parse_mode=ParseMode.HTML,
        )
        await call.answer("Спасибо за подписку! 💜", show_alert=False)
    else:
        await call.answer(
            "Пока не вижу подписки. Подпишись и попробуй ещё раз.",
            show_alert=True,
        )


# ---------------------------------------------------------------------------
# Fallback
# ---------------------------------------------------------------------------

@router.message()
async def fallback(message: Message) -> None:
    await message.answer(
        texts.UNKNOWN,
        reply_markup=main_menu(),
        parse_mode=ParseMode.HTML,
    )
