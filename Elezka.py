import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters.command import Command
from g4f.client import AsyncClient
import os

# Берем токен из секретных настроек сервера
TOKEN = os.getenv('BOT_TOKEN')
bot = Bot(TOKEN)

dp = Dispatcher()
client = AsyncClient()

@dp.message(Command("start"))
async def start(message: types.Message):
    print(f"Пользователь {message.from_user.first_name} нажал старт!")
    await message.answer("🦾 Ележка в сети! Напиши мне что-нибудь.")

@dp.message()
async def chat_handler(message: types.Message):
    print(f"Пришло сообщение: {message.text}") # Это появится в терминале
    
    await bot.send_chat_action(chat_id=message.chat.id, action="typing")
    
    try:
        # Пробуем получить ответ от ИИ
        response = await client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": message.text}]
        )
        answer = response.choices.message.content
        await message.answer(answer)
        print("Ележка ответил успешно!")
        
    except Exception as e:
        print(f"Ошибка ИИ: {e}")
        await message.answer("Мозги барахлят, но я тебя слышу! Попробуй еще раз.")

async def main():
    print("🚀 Ележка запущен! Жду сообщений в Телеге...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
