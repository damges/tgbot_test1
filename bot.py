from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
import asyncio
import os

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Привет! Бот работает.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

    from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
import asyncio
import os

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

buy_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="💳 Купить доступ", callback_data="buy")]
    ]
)

paid_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="✅ Я оплатил", callback_data="paid")]
    ]
)
@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Добро пожаловать!",
        reply_markup=buy_keyboard
    )

@dp.callback_query(F.data == "buy")
async def buy_access(callback: CallbackQuery):
    await callback.message.answer(
        "Стоимость доступа: 100 грн\n\n"
        "Оплата на Monobank:\n"
        "4441 1111 1111 1111\n\n"
        "После оплаты нажмите кнопку ниже.",
        reply_markup=paid_keyboard
    )
    await callback.answer()

@dp.callback_query(F.data == "paid")
async def paid(callback: CallbackQuery):
    await callback.message.answer(
        "Отправьте скриншот оплаты одним сообщением."
    )
    await callback.answer()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())