from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder
from aiogram import types

def generate_options_keyboard(answer_options, right_answer):
    builder = InlineKeyboardBuilder()
    
    for option in answer_options:
        builder.add(types.InlineKeyboardButton(
            text=option,
            callback_data="right_answer" if option == right_answer else "wrong_answer")
        )
    
    builder.adjust(1)
    return builder.as_markup()

def get_start_keyboard():
    builder = ReplyKeyboardBuilder()
    builder.add(types.KeyboardButton(text="Начать игру"))
    builder.add(types.KeyboardButton(text="Моя статистика"))
    builder.add(types.KeyboardButton(text="Таблица лидеров"))
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True)

def get_stats_keyboard():
    builder = InlineKeyboardBuilder()
    builder.add(types.InlineKeyboardButton(text="📊 Моя статистика", callback_data="my_stats"))
    builder.add(types.InlineKeyboardButton(text="🏆 Таблица лидеров", callback_data="leaderboard"))
    builder.add(types.InlineKeyboardButton(text="🎯 Начать заново", callback_data="restart_quiz"))
    builder.adjust(1)
    return builder.as_markup()