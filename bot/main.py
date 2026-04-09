from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import Message
from .keyboard.function import keyboard
from aiogram.filters.callback_data import CallbackData
from aiogram.types import CallbackQuery
from dotenv import load_dotenv
import os
import asyncio
from loguru import logger
import logging
import datetime
from pathlib import Path
from .handlers import register
from .database.models import BaseModel
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

load_dotenv()
token = os.getenv("token")

async def init_models(engine):
    async with engine.begin() as connect:
        await connect.run_sync(BaseModel.metadata.create_all)

engine = create_async_engine(url="sqlite+aiosqlite:///db/hash_bot.db")
session_maker = async_sessionmaker(engine, expire_on_commit=False)
bot = Bot(token)

dp = Dispatcher()
time =  datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

register(dp)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
    logging.info("Bot is starting...")
    logger.add(LOG_DIR / "bot_info_{time}.log", level="INFO", rotation="10MB")
    logger.add(LOG_DIR / "bot_error_{time}.log", level="ERROR", retention="7 days")
    asyncio.run(dp.start_polling(bot))