from aiogram.utils.keyboard import InlineKeyboardBuilder

def lang_keywords():
    builder = InlineKeyboardBuilder()
    builder.button(text="🇺🇸EN", callback_data="lang_en")
    builder.button(text="🇷🇺RU", callback_data="lang_ru")
    builder.button(text="🇹🇲TM", callback_data="lang_tm")
    builder.button(text="🇺🇿UZ", callback_data="lang_uz")
    builder.adjust(1)
    return builder.as_markup()

