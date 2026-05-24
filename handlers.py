from aiogram import Bot, F, Router
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import Command, CommandStart
from aiogram.types import CallbackQuery, Message

import texts
from config import Config
from keyboards import back_menu, main_menu, subscribe_gate, updates_view
from subscription import is_user_subscribed
from updates import render_updates

router = Router(name="centaura")


async def _send_menu(message: Message, config: Config) -> None:
    await message.answer(
        texts.WELCOME,
        reply_markup=main_menu(config.channel_url),
        disable_web_page_preview=True,
    )


@router.message(CommandStart())
async def cmd_start(message: Message, config: Config) -> None:
    await _send_menu(message, config)


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    await message.answer(texts.HELP, reply_markup=back_menu())


@router.message(Command("about"))
async def cmd_about(message: Message) -> None:
    await message.answer(texts.ABOUT, reply_markup=back_menu())


@router.message(Command("features"))
async def cmd_features(message: Message) -> None:
    await message.answer(texts.FEATURES, reply_markup=back_menu())


@router.message(Command("security"))
async def cmd_security(message: Message) -> None:
    await message.answer(texts.SECURITY, reply_markup=back_menu())


@router.message(Command("roadmap"))
async def cmd_roadmap(message: Message) -> None:
    await message.answer(texts.ROADMAP, reply_markup=back_menu())


@router.message(Command("updates"))
async def cmd_updates(message: Message, bot: Bot, config: Config) -> None:
    await _show_updates(
        target=message,
        bot=bot,
        config=config,
        user_id=message.from_user.id,
        edit=False,
    )


async def _edit_or_answer(
    callback: CallbackQuery, text: str, markup
) -> None:
    try:
        await callback.message.edit_text(
            text,
            reply_markup=markup,
            disable_web_page_preview=True,
        )
    except TelegramBadRequest:
        await callback.message.answer(
            text,
            reply_markup=markup,
            disable_web_page_preview=True,
        )


@router.callback_query(F.data == "menu:home")
async def cb_home(callback: CallbackQuery, config: Config) -> None:
    await _edit_or_answer(callback, texts.WELCOME, main_menu(config.channel_url))
    await callback.answer()


@router.callback_query(F.data == "menu:about")
async def cb_about(callback: CallbackQuery) -> None:
    await _edit_or_answer(callback, texts.ABOUT, back_menu())
    await callback.answer()


@router.callback_query(F.data == "menu:features")
async def cb_features(callback: CallbackQuery) -> None:
    await _edit_or_answer(callback, texts.FEATURES, back_menu())
    await callback.answer()


@router.callback_query(F.data == "menu:security")
async def cb_security(callback: CallbackQuery) -> None:
    await _edit_or_answer(callback, texts.SECURITY, back_menu())
    await callback.answer()


@router.callback_query(F.data == "menu:roadmap")
async def cb_roadmap(callback: CallbackQuery) -> None:
    await _edit_or_answer(callback, texts.ROADMAP, back_menu())
    await callback.answer()


@router.callback_query(F.data == "menu:contact")
async def cb_contact(callback: CallbackQuery, config: Config) -> None:
    text = texts.CONTACT.format(channel=config.channel_username)
    await _edit_or_answer(callback, text, back_menu())
    await callback.answer()


async def _show_updates(
    *,
    target,
    bot: Bot,
    config: Config,
    user_id: int,
    edit: bool,
) -> None:
    subscribed = await is_user_subscribed(bot, config.channel_username, user_id)
    if not subscribed:
        text = texts.UPDATES_LOCKED
        markup = subscribe_gate(config.channel_url)
    else:
        text = render_updates()
        markup = updates_view(config.channel_url)

    if edit:
        try:
            await target.message.edit_text(
                text,
                reply_markup=markup,
                disable_web_page_preview=True,
            )
        except TelegramBadRequest:
            await target.message.answer(
                text,
                reply_markup=markup,
                disable_web_page_preview=True,
            )
    else:
        await target.answer(
            text,
            reply_markup=markup,
            disable_web_page_preview=True,
        )


@router.callback_query(F.data == "menu:updates")
async def cb_updates(callback: CallbackQuery, bot: Bot, config: Config) -> None:
    await _show_updates(
        target=callback,
        bot=bot,
        config=config,
        user_id=callback.from_user.id,
        edit=True,
    )
    await callback.answer()


@router.callback_query(F.data == "check:sub")
async def cb_check_sub(callback: CallbackQuery, bot: Bot, config: Config) -> None:
    subscribed = await is_user_subscribed(
        bot, config.channel_username, callback.from_user.id
    )
    if subscribed:
        await _edit_or_answer(
            callback,
            render_updates(),
            updates_view(config.channel_url),
        )
        await callback.answer("✅ Подписка подтверждена!", show_alert=False)
    else:
        await callback.answer(
            "❌ Подписка не найдена. Подпишись и попробуй снова.",
            show_alert=True,
        )


@router.message()
async def fallback(message: Message, config: Config) -> None:
    await _send_menu(message, config)
