import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart, Command

# Вставте сюди токен вашого бота
BOT_TOKEN = ("8303838414:AAH95IiY_gYvLQjsdyKeAV5ZMCVf85e6yqQ")


# Ініціалізація диспетчера (обробника подій)
dp = Dispatcher()


# Обробник команди /start
@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(
        f"Привіт, {message.from_user.first_name}! 👋\n"
        f"Я простий бот, написаний на aiogram 3. Напиши мені щось!"
    )


# Обробник коман8303838414:AAH95IiY_gYvLQjsdyKeAV5ZMCVf85e6yqQди /help
@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer("Я ехо-бот. Просто надішли мені текст, і я поверну його тобі.")


# Обробник усіх інших текстових повідомлень (Ехо)
@dp.message()
async def echo_message(message: types.Message):
    # Відправляємо користувачу те, що він написав
    await message.answer(message.text)


async def main():
    # Ініціалізація бота
    bot = Bot(token=BOT_TOKEN)

    # Запуск постійного опитування сервера Telegram (polling)
    print("Бот запущений і готовий до роботи!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    # Налаштування логування для відстеження помилок і подій
    logging.basicConfig(level=logging.INFO)

    # Запуск асинхронної функції
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бота зупинено.")
        # файл bot.py
        import telebot

        # заміни на свій токен
        TOKEN = ("8303838414:AAH95IiY_gYvLQjsdyKeAV5ZMCVf85e6yqQ")

        bot = telebot.TeleBot(TOKEN)


        @bot.message_handler(commands=['start', 'hello'])
        def send_welcome(message):
            bot.reply_to(message, "Привіт! Я простий бот.\nНапиши /help щоб побачити команди")


        @bot.message_handler(commands=['help'])
        def send_help(message):
            help_text = (
                "Команди:\n"
                "/start – почати\n"
                "/help – це повідомлення\n"
                "Просто напиши будь-яке повідомлення – я повторю!"
            )
            bot.reply_to(message, help_text)


        @bot.message_handler(func=lambda message: True)
        def echo_all(message):
            bot.reply_to(message, f"Ти написав: {message.text}")


        # запускаємо бота
        print("Бот запущений...")
        bot.infinity_polling()