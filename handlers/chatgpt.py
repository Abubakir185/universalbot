from aiogram.types import Message
from aiogram.fsm.context import FSMContext
import requests
from buttons import orqaga

url = "https://free-chatgpt-api.p.rapidapi.com/chat-completion-one"


async def chatgpt_javob(message: Message, state: FSMContext):
    question = message.text

    await state.update_data(question=question)
    await message.answer("🤖 ChatGPT javobi tayyorlanmoqda...")


    querystring = {"prompt": question}

    headers = {
        "x-rapidapi-key": "52af5baff7msh7cc06223da05c4ap1e76d9jsn897ca8997413",
        "x-rapidapi-host": "free-chatgpt-api.p.rapidapi.com"
    }

    response = requests.get(url, headers=headers, params=querystring).json().get("response")

    if response:
        await message.answer(response)
    else:
        await message.answer("❌ Xatolik yuz berdi. Iltimos, qaytadan urinib ko'ring.")
    await state.clear()
    await message.answer("🔙 Ortga qaytish uchun ortga tugmasini bosing", reply_markup=orqaga)