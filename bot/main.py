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
from aiogram.types import Update
from fastapi import Request, FastAPI
from contextlib import asynccontextmanager

BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)


DB_DIR = BASE_DIR / "db"
DB_DIR.mkdir(exist_ok=True)

load_dotenv()
token = os.getenv("token")

WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "secrettoken")
WEBHOOK_PATH = "/webhook"

RENDER_EXTERNAL_URL = os.getenv("RENDER_EXTERNAL_URL")

async def init_models(engine):
    async with engine.begin() as connect:
        await connect.run_sync(BaseModel.metadata.create_all)

engine = create_async_engine(url=f"sqlite+aiosqlite:///{DB_DIR / 'hash_bot.db'}")
                             
session_maker = async_sessionmaker(engine, expire_on_commit=False)

bot = Bot(token)
dp = Dispatcher()

register(dp)

time =  datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

@asynccontextmanager
async def lifespan(app: FastAPI):
    logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
    logging.info("Bot is starting...")
    logger.add(LOG_DIR / f"bot_info_{time}.log", level="INFO", rotation="10MB")
    logger.add(LOG_DIR / f"bot_error_{time}.log", level="ERROR", retention="7 days")

    await init_models(engine)

    try: 
        if RENDER_EXTERNAL_URL:

            webhook_url = f"{RENDER_EXTERNAL_URL}{WEBHOOK_PATH}"
            await bot.set_webhook(webhook_url, secret_token=WEBHOOK_SECRET)
            logging.info(f"✅WebHook set: {webhook_url}")
        
        else:
            logging.warning("RENDER_EXTERNAL_URL is empty, skipped")

        yield

    finally:
        try:
            if RENDER_EXTERNAL_URL:
                await bot.delete_webhook()
        finally:
            await bot.delete_webhook()
            await bot.session.close()
            await engine.dispose()
            logging.info("BOT STOPPED")


app = FastAPI(lifespan=lifespan)

@app.post(WEBHOOK_PATH)
async def telegram_web(request: Request):
    secret_token = request.headers.get("X-Telegram-Bot-Api-Secret-Token")

    if secret_token != WEBHOOK_SECRET:
        return {"message": False, "error": "unauthorized"}
    
    data = await request.json()
    update = Update.model_validate(data)
    await dp.feed_update(bot,update)
    return {"message": True}


@app.get("/")
async def root():
    return {"Status": "runnning"}