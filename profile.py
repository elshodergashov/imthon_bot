from aiogram import Router, types
from data import students

router = Router()

@router.message(lambda msg: msg.text == "🧑‍🎓 Профиль")
async def show_profile(message: types.Message):
    for uid, user in students.items():
        if message.from_user.full_name.startswith(user["name"]):
            return await message.answer(
                f"👤 <b>Ism:</b> {user['name']}\n"
                f"👥 <b>Familiya:</b> {user['surname']}\n"
                f"🏫 <b>Guruh:</b> {user['group']}",
                parse_mode="HTML"
            )
    await message.answer("❌ Siz tizimda ro‘yxatdan o‘tmagansiz.")