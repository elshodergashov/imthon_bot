from aiogram import Router, types

router = Router()

@router.message(lambda msg: msg.text == "💥 Space Shop")
async def space_shop(message: types.Message):
    await message.answer("🛍 Space Shop’ga o‘tish: https://t.me/marsitshop")