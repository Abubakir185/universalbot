from deep_translator import GoogleTranslator
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context  import FSMContext
from states import TranslationStates
from buttons import orqaga

async def translate_text(callback: CallbackQuery, state: FSMContext):
    await state.update_data(tildan_tilga=callback.data)
    await callback.message.answer("Tarjima qilinadigan matnni kiriting:")
    await state.set_state(TranslationStates.text)

async def translate_text_function(message: Message, state: FSMContext):
    user_text = message.text
    await state.update_data(user_text=user_text)

    data = await state.get_data()
    language = data.get('tildan_tilga')  

    tildan, tilga = language.split('_')
    
    try:
        tarjimasi = GoogleTranslator(source=tildan, target=tilga).translate(user_text)
        await message.answer(
            f"🔤 Siz so'ragan matn:\n{user_text}\n\n🔁 Tarjimasi:\n{tarjimasi}"
        )
    except Exception as e:
        await message.answer(f"❌ Tarjima qilishda xatolik yuz berdi:\n{e}")
    
    await state.clear()
    await message.answer("🔙 Ortga qaytish uchun ortga tugmasini bosing", reply_markup=orqaga)
