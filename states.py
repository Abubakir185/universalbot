from aiogram.fsm.state import State, StatesGroup

class ChatGPTStates(StatesGroup):
    question = State()

class WikipediaStates(StatesGroup):
    language = State()
    search = State()

class WeatherStates(StatesGroup):
    location = State()

class CurrencyStates(StatesGroup):
    valyutadan = State()
    amount = State()

class TranslationStates(StatesGroup):
    tildan_tilga = State()
    text = State()

class MultikStates(StatesGroup):
    rasm = State()
    