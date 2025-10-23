import asyncio
from loader import dp, bot
from handlers import start, profile, coins, shop, school, feedback

async def main():
    # Barcha routerlarni (ya’ni komandalarni) birlashtiramiz
    dp.include_router(start.router)
    dp.include_router(profile.router)
    dp.include_router(coins.router)
    dp.include_router(shop.router)
    dp.include_router(school.router)
    dp.include_router(feedback.router)

    print("🤖 Bot ishga tushdi...")
    # Eski xabarlarni tashlab, yangi pollni boshlaydi
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if NameError == "main":
    asyncio.run(main())