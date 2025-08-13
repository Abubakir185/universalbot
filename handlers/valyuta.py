import requests
from aiogram import types
from aiogram.fsm.context import FSMContext
from states import CurrencyStates
from buttons import orqaga

def get_currency_data():
    url = 'https://cbu.uz/ru/arkhiv-kursov-valyut/json/'
    return requests.get(url).json()

async def get_currency(message: types.Message, state: FSMContext):
    text = message.text
    data = get_currency_data()

    if text == "Boshqa":
        xz = []
        for i in data:
            xz.append(f"{i['Ccy']} - {i['CcyNm_UZ']}")
        await message.answer("\n".join(xz))
        await message.answer("So'rovni masalan 'USD' yoki 'JPY' ko'rinishida yuboring")
        return

    for i in data:
        if i['Ccy'] == text:
            await state.update_data(valyutadan=text)
            await message.answer("Pul miqdorini kiriting (masalan: 1000):")
            await state.set_state(CurrencyStates.amount)
            return


    await message.answer("Bunday valyuta topilmadi. 'Boshqa' deb yozib, to'liq ro'yxatni ko'ring.")


async def get_currency_amount(message: types.Message, state: FSMContext):
    data = get_currency_data()
    amount = message.text

    user_data = await state.get_data()
    valyuta = user_data.get('valyutadan')

    for i in data:
        if i['Ccy'] == valyuta:
            try:
                rate = float(i['Rate'])
                amount = float(amount)
                converted_amount = round(amount * rate, 2)
                await message.answer(f"{amount} {valyuta} = {converted_amount} UZS")
            except ValueError:
                await message.answer("Iltimos, to'g'ri raqam kiriting.")
            break
    else:
        await message.answer("Valyuta topilmadi. Iltimos, qayta urinib ko'ring.")

    await state.clear()
    await message.answer("🔙 Ortga qaytish uchun ortga tugmasini bosing", reply_markup=orqaga)