import asyncio
from aiogram import Bot, Dispatcher, types

# Твой токен
TOKEN = "8621265697:AAHL3i7qkmII5LeW66xFqSj3EkVnvcoFcFA"

async def main():
    # Создаем бота без лишних настроек
    bot = Bot(token=TOKEN)
    dp = Dispatcher()

    @dp.message()
    async def fast_echo(message: types.Message):
        await message.reply(f"🚀 Ележка на связи через точку доступа!\nТвой текст: {message.text}")

    print("📡 Ележка слушает эфир через твой телефон...")
    try:
        await dp.start_polling(bot)
    except Exception as e:
        print(f"❌ Ошибка: {e}")

if __name__ == "__main__":
    asyncio.run(main())
