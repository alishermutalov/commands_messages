from aiogram.types import Message
from aiogram import Router

router = Router()

@router.message()
async def xabarni_ushlash(message:Message):
    await message.answer(text=f"siz yozgan xabar: {message.text}")
    