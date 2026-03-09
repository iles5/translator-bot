import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from googletrans import Translator
import os
import logging

# Настройка логирования
logging.basicConfig(level=logging.INFO)

# Токен из переменных окружения
BOT_TOKEN = os.environ.get('BOT_TOKEN')
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не найден в переменных окружения!")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
translator = Translator()

@dp.message(Command("start"))
async def start_command(message: types.Message):
    await message.answer(
        "👋 Привет! Я бот-переводчик.\n"
        "Отправь мне любой текст, и я переведу его:\n"
        "• Русский → Английский\n"
        "• English → Russian\n"
        "• Другие языки → Русский\n\n"
        "Просто напиши сообщение!"
    )

@dp.message(Command("help"))
async def help_command(message: types.Message):
    await message.answer(
        "📋 Помощь:\n\n"
        "Просто отправь мне любой текст!\n"
        "Я сам определю язык и переведу."
    )

@dp.message()
async def translate_message(message: types.Message):
    try:
        # Игнорируем команды
        if message.text.startswith('/'):
            return
            
        # Определяем язык исходного текста
        detected = translator.detect(message.text)
        
        if detected.lang == 'ru':
            # Переводим с русского на английский
            result = translator.translate(message.text, src='ru', dest='en')
            await message.answer(f"🇬🇧 *Английский:*\n{result.text}", parse_mode='Markdown')
        elif detected.lang == 'en':
            # Переводим с английского на русский
            result = translator.translate(message.text, src='en', dest='ru')
            await message.answer(f"🇷🇺 *Русский:*\n{result.text}", parse_mode='Markdown')
        else:
            # Если язык другой, переводим на русский
            result = translator.translate(message.text, dest='ru')
            await message.answer(f"🇷🇺 *Перевод:*\n{result.text}", parse_mode='Markdown')
            
    except Exception as e:
        await message.answer(f"❌ Ошибка: {str(e)}")

async def main():
    logging.info("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
