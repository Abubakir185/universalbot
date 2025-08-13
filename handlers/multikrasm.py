import cv2
import numpy as np
import os
from bot import bot
from buttons import orqaga
from aiogram.types import Message, FSInputFile

async def rasm_handler(message: Message):
    photo = message.photo[-1] 
    file_info = await bot.get_file(photo.file_id)
    file_path = file_info.file_path

    file = await bot.download_file(file_path)
    image_bytes = np.asarray(bytearray(file.read()), dtype=np.uint8)
    img = cv2.imdecode(image_bytes, cv2.IMREAD_COLOR)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.medianBlur(gray, 5)
    edges = cv2.adaptiveThreshold(
        gray, 255,
        cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY, 9, 9
    )

    color = cv2.bilateralFilter(img, 9, 300, 300)
    cartoon = cv2.bitwise_and(color, color, mask=edges)

    cartoon_path = f"cartoon_{photo.file_id}.jpg"
    cv2.imwrite(cartoon_path, cartoon)

    await message.answer_photo(photo=FSInputFile(cartoon_path), caption="🖼 Multfilm style rasm!")
    os.remove(cartoon_path)

    await message.answer("🔄 Boshqa rasm yuboring yoki bosh menyuga qayting", reply_markup=orqaga)