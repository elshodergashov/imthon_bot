from aiogram import Router, types
from aiogram.types import FSInputFile

router = Router()

@router.message(lambda msg: msg.text == "🏫 О школе")
async def about_school(message: types.Message):
    photo = FSInputFile("media/marsit.jpg")  # media papkaga rasm qo‘ying
    await message.answer_photo(photo, caption="📚 Mars IT School — zamonaviy dasturlash maktabi 🚀")