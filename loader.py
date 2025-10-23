from aiogram import Bot, Dispatcher
from aiogram.types import BotCommand
from aiogram.fsm.storage.memory import MemoryStorage
import asyncio
import os

TOKEN = "8499059922:AAF1tO0dwujVjVYtz0b0QvCKYsKPG3AkTk4"  # shu yerga tokenni yozasiz

bot = Bot(token=TOKEN)
dp = Dispatcher(storage=MemoryStorage())