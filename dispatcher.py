from aiogram import Dispatcher, F
from aiogram.filters import Command, StateFilter
from states import WeatherStates, MultikStates, ChatGPTStates, WikipediaStates, CurrencyStates, TranslationStates
from handlers.chatgpt import chatgpt_javob
from handlers.obhavo import get_weather
from handlers.valyuta import get_currency, get_currency_amount
from handlers.multikrasm import rasm_handler
from handlers.mainhandler import orqaga_handler
from handlers.wikipedia import wikipediya_til, wikipediya_javob
from handlers.mainhandler import start_handler, check_subscription_handler, choose_service_handler
from handlers.tarjima import translate_text, translate_text_function

dp = Dispatcher()

dp.message.register(start_handler, Command("start"))

dp.message.register(orqaga_handler, F.text == "🔙 Ortga")
dp.callback_query.register(check_subscription_handler, F.data == "check_subscription")

dp.message.register(choose_service_handler, F.text.in_(["🧠 ChatGPT", "🔎 Wikipedia", "🌦 Ob-havo", "💸 Valyuta", "🌍 Tarjima", "📸 Multik rasm"]))

dp.callback_query.register(get_weather, StateFilter(WeatherStates.location))
dp.message.register(rasm_handler, StateFilter(MultikStates.rasm))
dp.message.register(chatgpt_javob, StateFilter(ChatGPTStates.question))
dp.message.register(wikipediya_til, StateFilter(WikipediaStates.language))
dp.message.register(wikipediya_javob, StateFilter(WikipediaStates.search))
dp.message.register(get_currency, StateFilter(CurrencyStates.valyutadan))
dp.message.register(get_currency_amount, StateFilter(CurrencyStates.amount))
dp.callback_query.register(translate_text, StateFilter(TranslationStates.tildan_tilga))
dp.message.register(translate_text_function, StateFilter(TranslationStates.text))