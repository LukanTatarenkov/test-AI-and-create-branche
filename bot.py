import asyncio
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart

# 🔑 ВСТАВ СВІЙ ТОКЕН
TOKEN = "YOUR_BOT_TOKEN_HERE"

# Логи
logging.basicConfig(level=logging.INFO)

# Створюємо бота і диспетчер
bot = Bot(token=TOKEN)
dp = Dispatcher()

# Клавіатура
keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="👋 Привіт")],
        [KeyboardButton(text="ℹ️ Інформація")]
    ],
    resize_keyboard=True
)

# Команда /start
@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        "Вітаю! Я твій перший бот на aiogram 🚀",
        reply_markup=keyboard
    )

# Обробка кнопки "Привіт"
@dp.message(F.text == "👋 Привіт")
async def hello_handler(message: Message):
    await message.answer("Привіт! Радий тебе бачити 😊")

# Обробка кнопки "Інформація"
@dp.message(F.text == "ℹ️ Інформація")
async def info_handler(message: Message):
    await message.answer("Я створений на бібліотеці aiogram 3.x")

# Обробка будь-якого тексту
@dp.message()
async def echo_handler(message: Message):
    await message.answer(f"Ти написав: {message.text}")

# Запуск бота
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())