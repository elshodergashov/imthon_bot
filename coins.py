from aiogram import Router, types
from data import students

router = Router()

@router.message(lambda msg: msg.text == "🪙 Мои монеты")
async def show_coins(message: types.Message):
    for user in students.values():
        if message.from_user.full_name.startswith(user["name"]):
            return await message.answer(f"💰 Sizda {user['coin']} ta coin bor.")
    await message.answer("❌ Ma'lumot topilmadi.")