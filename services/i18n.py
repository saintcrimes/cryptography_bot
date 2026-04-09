from bot.locales.__init__ import languages

user_lang = {}

def get_lang(user_id: int):
    return user_lang.get(user_id, "en")

def set_lang(user_id: int, lang: str):
    user_lang[user_id] = lang


def t(user_id: int, key: str):
    lang = get_lang(user_id)
    return languages[lang][key]