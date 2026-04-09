from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.filters.callback_data import CallbackData
from services.i18n import t
from aiogram.types import Message

class SelectHash(CallbackData, prefix="Select hash"):
    hash_type: str


class Back(CallbackData, prefix = "Back"):
    back: str

def keyboard(user_id: int):
    build = InlineKeyboardBuilder()
    text_encode = t(user_id, "encode")
    text_decode = t(user_id, "decode")
    build.button(text = "🌀Sha256", callback_data=SelectHash(hash_type="sha256"))
    build.button(text = "🔐Sha512", callback_data=SelectHash(hash_type="sha512"))
    build.button(text=text_encode, callback_data=SelectHash(hash_type="encode"))
    build.button(text=text_decode, callback_data=SelectHash(hash_type="decode"))
    build.adjust(2)
    return build.as_markup()

def back_keyboard(user_id: int):
    build = InlineKeyboardBuilder()
    text = t(user_id, "back")
    build.button(text=text, callback_data=Back(back="main"))
    return build.as_markup()