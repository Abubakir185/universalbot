import requests
from buttons import orqaga
from buttons import shaharlar_keyboard
from aiogram.types import CallbackQuery

RAPID_API_KEY = '52af5baff7msh7cc06223da05c4ap1e76d9jsn897ca8997413'
host = "visual-crossing-weather.p.rapidapi.com"
url = "https://visual-crossing-weather.p.rapidapi.com/forecast"

async def get_weather(callback: CallbackQuery):
    city = callback.data  
    savol = {"city_name": city}

    headers = {
        "x-rapidapi-key": RAPID_API_KEY,
        "x-rapidapi-host": host
    }

    response = requests.get(url, headers=headers, params=savol)
    
    try:
        temp_kelvin = response.json()['main']['temp']
        temp_celsius = round(temp_kelvin - 273.15)
        await callback.message.edit_text(text=f"🌤 {city.upper()} shahrida ob-havo: {temp_celsius}°C")
        await callback.message.answer("Yana shaharni tanlashingiz mumkin:", reply_markup=shaharlar_keyboard)
        await callback.message.answer("Yoki ortga qaytishingiz mumkin", reply_markup=orqaga)
    except Exception as e:
        await callback.message.edit_text("❌ Ma'lumot olishda xatolik yuz berdi.")
        await callback.message.answer("🔄 Boshqa shaharni tanlang:", reply_markup=shaharlar_keyboard)

    await callback.answer()

