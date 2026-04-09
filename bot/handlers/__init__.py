from aiogram import Dispatcher
from .start import route as start_router

def register(dp: Dispatcher):
    dp.include_router(start_router)