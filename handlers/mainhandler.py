from aiogram.types import Message, CallbackQuery
from buttons import main_menu, inline, shaharlar_keyboard, wikipedia_lang_keyboard, valyuta_keyboard, translation_keyboard
from bot import Bot
from functions import Check_subscription
from aiogram.fsm.context import FSMContext
from states import WeatherStates, ChatGPTStates, WikipediaStates, CurrencyStates, TranslationStates, MultikStates


async def orqaga_handler(msg: Message):
    await msg.answer("🔙 Ortga", reply_markup=main_menu)

async def start_handler(msg: Message, bot: Bot):
    is_subscribed = await Check_subscription(bot, msg.from_user.id)

    if not is_subscribed:
        await msg.answer("Botdan foydalanish uchun kanalga obuna bo'lishingiz kerak.", reply_markup=inline)
    else:
        await msg.answer(f"Assalomu alaykum {msg.from_user.full_name}, botga hush kelibsiz!", reply_markup=main_menu)


async def check_subscription_handler(callback: CallbackQuery, bot: Bot):
    is_subscribed = await Check_subscription(bot, callback.from_user.id)

    if not is_subscribed:
        await callback.answer("❗️ Hali obuna bo'lmagansiz!", show_alert=True)
    else:
        await callback.message.delete()
        await callback.message.answer(f"✅ Obuna tasdiqlandi, botdan foydalanishingiz mumkin!", reply_markup=main_menu)


async def choose_service_handler(msg: Message, state: FSMContext):
    text = msg.text

    if text == "🌦 Ob-havo":
        await state.set_state(WeatherStates.location)
        await msg.answer("📍 Kerakli shaharni tanlang:", reply_markup=shaharlar_keyboard)
    elif text == "📸 Multik rasm":
        await state.set_state(MultikStates.rasm)
        await msg.answer("📸 Istalgan rasm jo'nating")
    elif text == "🧠 ChatGPT":
        await state.set_state(ChatGPTStates.question)
        await msg.answer("🧠 ChatGPT bilan muloqot qiling!")
    elif text == "🔎 Wikipedia":
        await state.set_state(WikipediaStates.language)
        await msg.answer("🔎 Wikipedia uchun tilni tanlang:", reply_markup=wikipedia_lang_keyboard)
    elif text == "💸 Valyuta":
        await state.set_state(CurrencyStates.valyutadan)
        await msg.answer("Valyutani tanlang", reply_markup=valyuta_keyboard)
    elif text == "🌍 Tarjima":
        await state.set_state(TranslationStates.tildan_tilga)   
        await msg.answer("Tilni tanlang", reply_markup=translation_keyboard)

