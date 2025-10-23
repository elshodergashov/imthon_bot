from aiogram import Router, types
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext

router = Router()

class FeedbackState(StatesGroup):
    waiting_for_feedback = State()

@router.message(lambda msg: msg.text == "✍️ Оставить отзыв")
async def leave_feedback(message: types.Message, state: FSMContext):
    await message.answer("✏️ Fikringizni yozing:")
    await state.set_state(FeedbackState.waiting_for_feedback)

@router.message(FeedbackState.waiting_for_feedback)
async def get_feedback(message: types.Message, state: FSMContext):
    text = message.text
    await message.answer("✅ Fikringiz qabul qilindi! Rahmat 💬")
    # Admin yoki log faylga yozish joyi shu yerda bo‘ladi
    await state.clear()