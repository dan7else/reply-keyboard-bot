import asyncio
import os

from aiogram import Bot, Dispatcher, F, types, Router
from aiogram.filters.command import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from dotenv import load_dotenv
from router import router
load_dotenv("token-bot.env")
token = os.getenv("TOKEN")

dp = Dispatcher()
dp.include_router(router)

async def main():
    bot = Bot(token=token)

    print("Bot started")

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())