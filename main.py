import os, asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

TOKEN = os.getenv("BOT_TOKEN")
bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("Привет! Я бот-погода.")

@dp.message(Command("weather"))
async def weather(message: types.Message):
    city = message.get_args()
    if city == "Москва":
        await message.answer("В Москве +15, ясно")
    else:
        await message.answer("Используй /weather Город")

@dp.message_handler(content_types=types.ContentTypes.TEXT)
async def default(message: types.Message):
    await message.answer("Используй /weather Город")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())