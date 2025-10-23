from aiogram import Router, types
from aiogram.filters import Command
from data import students
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram.utils.keyboard import ReplyKeyboardBuilder

router = Router()

class LoginState(StatesGroup):
    waiting_for_id = State()
    waiting_for_password = State()

@router.message(Command("start"))
async def start_handler(message: types.Message, state: FSMContext):
    await message.answer("Salom! 👋\nIltimos, ID raqamingizni kiriting:")
    await state.set_state(LoginState.waiting_for_id)

@router.message(LoginState.waiting_for_id)
async def enter_id(message: types.Message, state: FSMContext):
    await state.update_data(user_id=message.text)
    await message.answer("Parolingizni kiriting 🔒:")
    await state.set_state(LoginState.waiting_for_password)

@router.message(LoginState.waiting_for_password)
async def enter_password(message: types.Message, state: FSMContext):
    data = await state.get_data()
    user_id = data["user_id"]
    password = message.text

    if user_id in students and students[user_id]["password"] == password:
        user = students[user_id]
        menu = ReplyKeyboardBuilder()
        menu.button(text="🧑‍🎓 Профиль")
        menu.button(text="🪙 Мои монеты")
        menu.button(text="💥 Space Shop")
        menu.button(text="🏫 О школе")
        menu.button(text="✍️ Оставить отзыв")
        menu.adjust(2, 2, 1)

        await message.answer(
            f"Xush kelibsiz, {user['name']} {user['surname']}!\nGuruh: {user['group']}",
            reply_markup=menu.as_markup(resize_keyboard=True)
        )
        await state.clear()
    else:
        await message.answer("❌ Bunday odam topilmadi. Iltimos, qayta urinib ko‘ring.")
        await state.clear()