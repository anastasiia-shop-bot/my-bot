import asyncio
from aiogram import Bot, Dispatcher, types, filters


API_TOKEN = '8248363861:AAEHVcVK2LKD-VrFbQFCAwqTO9bTG3LvCDI'

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(filters.Command("start"))
async def start_handler(message: types.Message):
    kb = [
        [types.KeyboardButton(text="👗 Весь одяг")],
        [types.KeyboardButton(text="📞 Менеджер")]
    ]
    keyboard = types.ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)
    await message.answer(f"Вітаю! 👋\nМагазин готовий. Оберіть пункт меню:", reply_markup=keyboard)

async def main():
    print("Бот успішно запущений і чекає на повідомлення!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
