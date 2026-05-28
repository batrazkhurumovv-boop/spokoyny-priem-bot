"""
Telegram-бот «Спокойный приём»
Модуль предсеансовой подготовки при дентальной тревожности.
"""

import asyncio
import logging
import os
import random
from contextlib import suppress

from aiogram import Bot, Dispatcher, F, Router
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import Command, CommandStart
from aiogram.types import (
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
)

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise SystemExit("Не задан BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

router = Router()

WELCOME = (
    "Привет 🌿\n\n"
    "Я — «Спокойный приём», помощник для тех, кто волнуется "
    "перед визитом к стоматологу."
)

ABOUT = (
    "ℹ️ <b>О боте</b>\n\n"
    "Бот помогает снизить дентальную тревожность "
    "через дыхательные техники и визуализацию."
)

def main_menu_kb():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🫁 Подышать", callback_data="breath")],
            [InlineKeyboardButton(text="🌅 Визуализация", callback_data="viz")],
            [InlineKeyboardButton(text="ℹ️ О боте", callback_data="about")],
        ]
    )

@router.message(CommandStart())
async def start(message: Message):
    await message.answer(WELCOME, reply_markup=main_menu_kb())

@router.message(Command("menu"))
async def menu(message: Message):
    await message.answer("Главное меню", reply_markup=main_menu_kb())

@router.message(Command("about"))
async def about(message: Message):
    await message.answer(ABOUT)

@router.callback_query(F.data == "breath")
async def breath(callback: CallbackQuery):
    await callback.message.edit_text(
        "🫁 Медленно вдохните...\n\n🌿🌿🌿"
    )
    await callback.answer()

@router.callback_query(F.data == "viz")
async def viz(callback: CallbackQuery):
    texts = [
        "🌅 Представьте безопасное место",
        "🌿 Услышьте звуки вокруг",
        "😌 Почувствуйте спокойствие"
    ]

    for text in texts:
        await callback.message.answer(text)
        await asyncio.sleep(3)

    await callback.answer()

@router.callback_query(F.data == "about")
async def about_callback(callback: CallbackQuery):
    await callback.message.edit_text(ABOUT)
    await callback.answer()

async def main():
    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )

    dp = Dispatcher()
    dp.include_router(router)

    me = await bot.get_me()
    print(f"Бот @{me.username} запущен")

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
