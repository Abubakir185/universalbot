from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup



main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🧠 ChatGPT")],
        [KeyboardButton(text="🔎 Wikipedia"), KeyboardButton(text="🌦 Ob-havo")],
        [KeyboardButton(text="💸 Valyuta"), KeyboardButton(text="🌍 Tarjima")],
        [KeyboardButton(text="📸 Multik rasm")],
    ], 
    resize_keyboard=True,
    one_time_keyboard=True 
)


orqaga = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔙 Ortga")],
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)



inline = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="📢 Kanalga obuna bo'lish", url="https://t.me/eeeeeeeeeeetttttu")
        ],
        [
            InlineKeyboardButton(text="✅ Obuna bo'ldim", callback_data="check_subscription")
        ]
    ]
)


shaharlar_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Toshkent", callback_data="tashkent"),
            InlineKeyboardButton(text="Andijon", callback_data="andijan")
        ],
        [
            InlineKeyboardButton(text="London", callback_data="london"),
            InlineKeyboardButton(text="New York", callback_data="new_york")
        ],
        [
            InlineKeyboardButton(text="Moskva", callback_data="moskva"),
            InlineKeyboardButton(text="Tokyo", callback_data="tokyo")
        ],
    ]
)


wikipedia_lang_keyboard = ReplyKeyboardMarkup(
    keyboard=[
    [KeyboardButton(text="🇺🇿 O'zbekcha"), KeyboardButton(text="🇷🇺 Русский"), KeyboardButton(text="🇺🇸 English")],
    [KeyboardButton(text="🔙 Ortga")],
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)

valyuta_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="USD")],
        [KeyboardButton(text="EUR")],
        [KeyboardButton(text="RUB")],
        [KeyboardButton(text="Boshqa")],
        [KeyboardButton(text="🔙 Ortga")],
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)

translation_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="🇺🇿 ▶️ 🇷🇺", callback_data='uz_ru'),
            InlineKeyboardButton(text="🇷🇺 ▶️ 🇺🇿", callback_data='ru_uz')
        ],
        [
            InlineKeyboardButton(text="🇺🇸 ▶️ 🇷🇺", callback_data='en_ru'),
            InlineKeyboardButton(text="🇷🇺 ▶️ 🇺🇸", callback_data='ru_en')
        ],
        [
            InlineKeyboardButton(text="🇺🇸 ▶️ 🇺🇿", callback_data='en_uz'),
            InlineKeyboardButton(text="🇺🇿 ▶️ 🇺🇸", callback_data='uz_en')
        ],
    ]
)