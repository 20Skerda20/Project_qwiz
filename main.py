import asyncio
from aiogram import Bot, Dispatcher
from config import API_TOKEN
from database import create_tables
from handlers import cmd_start, right_answer, wrong_answer, cmd_quiz, cmd_stats, cmd_leaderboard, cmd_help
from aiogram.filters.command import Command
from aiogram import F

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Регистрация обработчиков
dp.message.register(cmd_start, Command("start"))
dp.message.register(cmd_quiz, F.text=="Начать игру")
dp.message.register(cmd_quiz, Command("quiz"))
dp.message.register(cmd_stats, F.text=="Моя статистика")
dp.message.register(cmd_stats, Command("stats"))
dp.message.register(cmd_leaderboard, F.text=="Таблица лидеров")
dp.message.register(cmd_leaderboard, Command("leaderboard"))
dp.message.register(cmd_help, Command("help"))

# Обработчики callback
dp.callback_query.register(right_answer, F.data == "right_answer")
dp.callback_query.register(wrong_answer, F.data == "wrong_answer")

async def main():
    await create_tables()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())