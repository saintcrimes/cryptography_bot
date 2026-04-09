from aiogram.types import CallbackQuery
from bot.keyboard.function import keyboard
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from aiogram.fsm.state import State, StatesGroup
from bot.keyboard.function import SelectHash
from hash_generator.script import hash_generator_256, hash_generator_512, encode_base64, decode_base64, is_base64
from bot.keyboard.function import back_keyboard
from bot.keyboard.function import Back
from services.i18n import t
from bot.keyboard.languages import lang_keywords
from services.i18n import set_lang, t, get_lang


user_lang = {}

async def answer(message: Message, key: str, **kwargs):
    # lang = user_lang.get(message.from_user.id, "en")
    text = t(message.from_user.id, key)
    await message.answer(text, **kwargs)

route = Router()

class Userstate(StatesGroup):
    sha256 = State()
    sha512 = State()
    encode = State()
    decode = State()

@route.message(Command("lang"))
async def choose_language(message: Message):
    await message.answer("🌐Select langugae", reply_markup=lang_keywords())

@route.callback_query(F.data.startswith("lang_"))
async def set_language_handler(query: CallbackQuery):
    lang = query.data.split("_")[1]

    set_lang(query.from_user.id, lang)

    await query.answer()

    # After selecting language → show main menu
    await query.message.edit_text(
        text=t(query.from_user.id, "language_selected"),
        reply_markup=keyboard(query.from_user.id)
    )


async def function_hash(message: Message, state: FSMContext):
    await state.clear()
    text = t(message.from_user.id, "start")
    await message.answer(text,reply_markup=keyboard(message.from_user.id))

async def function_edited(query: CallbackQuery, state: FSMContext):
    await state.clear()
    text = t(query.from_user.id, "hash_type")
    await query.message.edit_text(text, reply_markup=keyboard(query.from_user.id))

@route.message(Command("start"))
async def start(message: Message, state: FSMContext):
    await function_hash(message, state)

async def hash_answer(query: CallbackQuery, state: FSMContext):
    await state.clear()
    text = t(query.from_user.id, "enter_password")
    await query.message.edit_text(text,  reply_markup=back_keyboard(query.from_user.id))

@route.callback_query(SelectHash.filter(F.hash_type =="sha256"))
async def process_password_hash_256(query: CallbackQuery, state: FSMContext):
    await hash_answer(query, state)
    await state.set_state(Userstate.sha256)

@route.callback_query(SelectHash.filter(F.hash_type =="sha512"))
async def process_password_hash_512(query: CallbackQuery, state: FSMContext):
    await hash_answer(query, state)
    await state.set_state(Userstate.sha512)

@route.callback_query(SelectHash.filter(F.hash_type=="encode"))
async def proccess_encode(query: CallbackQuery, state: FSMContext):
    await hash_answer(query, state)
    await state.set_state(Userstate.encode)

@route.callback_query(SelectHash.filter(F.hash_type=="decode"))
async def process_decode(query: CallbackQuery, state: FSMContext):
    await hash_answer(query, state)
    await state.set_state(Userstate.decode)


@route.callback_query(Back.filter(F.back == "main"))
async def process_back(query: CallbackQuery, state: FSMContext):
    await function_edited(query, state)

@route.message(Userstate.encode)
async def process_encoding(message: Message):
    text = message.text
    
    result = encode_base64(text)
    await message.answer(f"✅ENCODED: <code> {result} </code>", parse_mode="HTML", reply_markup=back_keyboard(message.from_user.id))
@route.message(Userstate.decode)
async def process_decode(message: Message):
    text = message.text
    
    if is_base64(text):
        result = decode_base64(text)
        await message.answer(f"✅DECODED: <code> {result} </code>", parse_mode="HTML", reply_markup=back_keyboard(message.from_user.id))
    if not is_base64(text):
        msg = t(message.from_user.id, "incorrect")
        await message.answer(text=msg, reply_markup=back_keyboard(message.from_user.id))


@route.message(Userstate.sha256)
async def process_password_hashing_256(msg: Message):
    password = msg.text
    result = hash_generator_256(password)
    await msg.answer(f"🔐SHA256: <code> {result} </code>",parse_mode="HTML", reply_markup=back_keyboard(msg.from_user.id))

@route.message(Userstate.sha512)
async def process_password_hashing_512(msg: Message):
    password = msg.text
    result = hash_generator_512(password)
    await msg.answer(f"SHA 512:  <code> {result} </code>", parse_mode="HTML", reply_markup=back_keyboard(msg.from_user.id))
